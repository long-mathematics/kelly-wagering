#!/usr/bin/env python3
"""
Optimized large-scale SAA benchmark for simultaneous independent multinomial Kelly betting.

This script mirrors the fast exact code more closely than the earlier SAA prototype:
- structured monotone prefix expansion
- restricted-variable inner solves only
- exact sampled objective and gradient
- warm starts
- simultaneous aggressive frontier expansion
- full-space SLSQP baseline on the same SAA objective

For large k, exact enumeration of the joint state space is impossible, so both methods
optimize a shared sample-average approximation (SAA) built from Monte Carlo samples.
Agreement is checked both on the training sample and an independent holdout sample.
"""
from __future__ import annotations

import argparse
import csv
import json
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Sequence, Tuple

import numpy as np
from scipy.optimize import minimize

Array = np.ndarray
EPS_Z = 1e-12
BIG_PENALTY = 1e9


@dataclass
class Problem:
    probs: List[Array]   # sorted by decreasing s_i = p_i d_i
    odds: List[Array]    # aligned with probs
    scores: List[Array]  # p_i d_i, sorted decreasing

    @property
    def k(self) -> int:
        return len(self.probs)

    @property
    def n_total(self) -> int:
        return int(sum(len(p) for p in self.probs))


@dataclass
class SampleBatch:
    outcomes: List[Array]

    @property
    def nsamples(self) -> int:
        return int(self.outcomes[0].shape[0]) if self.outcomes else 0


@dataclass
class SolveResult:
    method: str
    objective_train: float
    objective_eval: float
    reserve: float
    stakes: List[Array]
    prefixes: List[int]
    elapsed_sec: float
    nit: int
    success: bool
    status: str


@dataclass
class TrialRecord:
    case: str
    trial: int
    seed: int
    method: str
    markets: int
    total_outcomes: int
    train_samples: int
    eval_samples: int
    avg_outcomes: float
    overround: float
    noise: float
    elapsed_sec: float
    objective_train: float
    objective_eval: float
    objective_gap_train: float
    objective_gap_eval: float
    max_solution_diff_to_best: float
    l1_solution_diff_to_best: float
    reserve: float
    prefix_total: int
    nit: int
    success: bool
    status: str


# ---------------------------- problem generation --------------------------- #

def _random_outcome_count(spec: str, rng: np.random.Generator) -> int:
    if "-" in spec:
        lo, hi = spec.split("-", 1)
        return int(rng.integers(int(lo), int(hi) + 1))
    return int(spec)


def parse_case(case: str, rng: np.random.Generator) -> List[int]:
    case = case.strip().lower()
    if "," in case:
        return [int(x) for x in case.split(",") if x.strip()]
    if "x" in case:
        left, right = case.split("x", 1)
        k = int(left)
        return [_random_outcome_count(right, rng) for _ in range(k)]
    raise ValueError(f"Could not parse case string: {case}")


def random_problem(n_list: Sequence[int], overround: float, noise: float,
                   rng: np.random.Generator) -> Problem:
    probs: List[Array] = []
    odds: List[Array] = []
    scores: List[Array] = []
    for n in n_list:
        p = rng.dirichlet(np.ones(n))
        expo = 1.0 + rng.normal(0.0, noise, size=n)
        base = np.power(np.maximum(p, 1e-15), expo)
        base = np.maximum(base, 1e-15)
        q = base / base.sum() * overround
        d = 1.0 / q
        s = p * d
        perm = np.argsort(-s)
        probs.append(p[perm].astype(float))
        odds.append(d[perm].astype(float))
        scores.append(s[perm].astype(float))
    return Problem(probs=probs, odds=odds, scores=scores)


def sample_batch(problem: Problem, nsamples: int, rng: np.random.Generator) -> SampleBatch:
    outcomes = [rng.choice(len(p), size=nsamples, p=p).astype(np.int32) for p in problem.probs]
    return SampleBatch(outcomes=outcomes)


# ------------------------- packing / unpacking utils ---------------------- #

def prefixes_full_stakes(problem: Problem, prefixes: Sequence[int], y: Array) -> Tuple[float, List[Array]]:
    z = float(y[0])
    xs: List[Array] = []
    idx = 1
    for ell, a in enumerate(prefixes):
        n = len(problem.probs[ell])
        x = np.zeros(n, dtype=float)
        if a > 0:
            x[:a] = y[idx:idx + a]
        xs.append(x)
        idx += a
    return z, xs


def full_stakes_from_y(problem: Problem, y: Array) -> Tuple[float, List[Array]]:
    z = float(y[0])
    xs: List[Array] = []
    idx = 1
    for ell in range(problem.k):
        n = len(problem.probs[ell])
        xs.append(np.asarray(y[idx:idx + n], dtype=float))
        idx += n
    return z, xs


def simplex_identity_constraints(dim: int):
    cons = ({"type": "eq", "fun": lambda y: float(np.sum(y) - 1.0),
             "jac": lambda y: np.ones(dim, dtype=float)})
    bounds = [(EPS_Z, 1.0)] + [(0.0, 1.0)] * (dim - 1)
    return cons, bounds


def initial_y_from_prefixes(problem: Problem, prefixes: Sequence[int]) -> Array:
    dim = 1 + sum(prefixes)
    y = np.zeros(dim, dtype=float)
    y[0] = 1.0
    return y


def pad_warm_start(problem: Problem, old_prefixes: Sequence[int], old_y: Array,
                   new_prefixes: Sequence[int]) -> Array:
    old_z, old_xs = prefixes_full_stakes(problem, old_prefixes, old_y)
    new_dim = 1 + sum(new_prefixes)
    y = np.zeros(new_dim, dtype=float)
    y[0] = max(old_z, EPS_Z)
    idx = 1
    for ell, a_new in enumerate(new_prefixes):
        a_old = old_prefixes[ell]
        keep = min(a_old, a_new)
        if keep > 0:
            y[idx:idx + keep] = old_xs[ell][:keep]
        idx += a_new
    s = y.sum()
    if s <= 0:
        y[0] = 1.0
    else:
        y /= s
        y[0] = max(y[0], EPS_Z)
        y /= y.sum()
    return y


# ------------------------ sampled objective / gradient -------------------- #

def wealth_from_stakes(problem: Problem, batch: SampleBatch, stakes: List[Array], z: float) -> Array:
    S = batch.nsamples
    W = np.full(S, z, dtype=float)
    for ell in range(problem.k):
        W += problem.odds[ell][batch.outcomes[ell]] * stakes[ell][batch.outcomes[ell]]
    return W


def objective_from_stakes(problem: Problem, batch: SampleBatch, stakes: List[Array], z: float) -> float:
    W = wealth_from_stakes(problem, batch, stakes, z)
    if np.any(W <= 0):
        return -BIG_PENALTY
    return float(np.mean(np.log(W)))


def sampled_grad_full(problem: Problem, batch: SampleBatch, stakes: List[Array], z: float) -> Tuple[float, List[Array], Array]:
    W = wealth_from_stakes(problem, batch, stakes, z)
    if np.any(W <= 0):
        invW = 1.0 / np.maximum(W, EPS_Z)
    else:
        invW = 1.0 / W
    invW_mean = invW / batch.nsamples
    grad_z = float(np.sum(invW_mean))
    grad_xs: List[Array] = []
    for ell in range(problem.k):
        counts = np.bincount(batch.outcomes[ell], weights=invW_mean, minlength=len(problem.probs[ell]))
        grad_xs.append(problem.odds[ell] * counts)
    return grad_z, grad_xs, W


def objective_and_grad_prefix(problem: Problem, batch: SampleBatch, prefixes: Sequence[int], y: Array):
    z, xs = prefixes_full_stakes(problem, prefixes, y)
    W = wealth_from_stakes(problem, batch, xs, z)
    if np.any(W <= 0):
        # keep optimizer away from infeasible region in sampled space
        val = BIG_PENALTY + float(np.sum(np.maximum(EPS_Z - W, 0.0))) * BIG_PENALTY
        grad = np.zeros_like(y)
        grad[0] = -BIG_PENALTY
        return val, grad
    invW_mean = (1.0 / W) / batch.nsamples
    obj = -float(np.mean(np.log(W)))
    grad = np.empty_like(y)
    grad[0] = -float(np.sum(invW_mean))
    idx = 1
    for ell, a in enumerate(prefixes):
        counts = np.bincount(batch.outcomes[ell], weights=invW_mean, minlength=len(problem.probs[ell]))
        if a > 0:
            grad[idx:idx + a] = -(problem.odds[ell][:a] * counts[:a])
        idx += a
    return obj, grad


def objective_and_grad_full(problem: Problem, batch: SampleBatch, y: Array):
    z, xs = full_stakes_from_y(problem, y)
    W = wealth_from_stakes(problem, batch, xs, z)
    if np.any(W <= 0):
        val = BIG_PENALTY + float(np.sum(np.maximum(EPS_Z - W, 0.0))) * BIG_PENALTY
        grad = np.zeros_like(y)
        grad[0] = -BIG_PENALTY
        return val, grad
    invW_mean = (1.0 / W) / batch.nsamples
    obj = -float(np.mean(np.log(W)))
    grad = np.empty_like(y)
    grad[0] = -float(np.sum(invW_mean))
    idx = 1
    for ell in range(problem.k):
        counts = np.bincount(batch.outcomes[ell], weights=invW_mean, minlength=len(problem.probs[ell]))
        n = len(problem.probs[ell])
        grad[idx:idx + n] = -(problem.odds[ell] * counts)
        idx += n
    return obj, grad


# ------------------------------ solvers ----------------------------------- #

def solve_prefix_slsqp(problem: Problem, batch: SampleBatch, prefixes: Sequence[int],
                       y0: Array, maxiter: int, ftol: float) -> Tuple[Array, int, bool, str]:
    dim = 1 + sum(prefixes)
    cons, bounds = simplex_identity_constraints(dim)

    def fun(y):
        return objective_and_grad_prefix(problem, batch, prefixes, y)[0]

    def jac(y):
        return objective_and_grad_prefix(problem, batch, prefixes, y)[1]

    res = minimize(fun, y0, jac=jac, method="SLSQP", bounds=bounds,
                   constraints=cons,
                   options={"maxiter": maxiter, "ftol": ftol, "disp": False})
    y = np.asarray(res.x, dtype=float)
    y = np.maximum(y, 0.0)
    s = y.sum()
    if s <= 0:
        y[0] = 1.0
        s = 1.0
    y /= s
    y[0] = max(y[0], EPS_Z)
    y /= y.sum()
    return y, int(getattr(res, "nit", 0)), bool(res.success), str(getattr(res, "message", ""))


def solve_full_slsqp(problem: Problem, batch: SampleBatch, y0: Array, maxiter: int, ftol: float):
    dim = 1 + problem.n_total
    cons, bounds = simplex_identity_constraints(dim)

    def fun(y):
        return objective_and_grad_full(problem, batch, y)[0]

    def jac(y):
        return objective_and_grad_full(problem, batch, y)[1]

    res = minimize(fun, y0, jac=jac, method="SLSQP", bounds=bounds,
                   constraints=cons,
                   options={"maxiter": maxiter, "ftol": ftol, "disp": False})
    y = np.asarray(res.x, dtype=float)
    y = np.maximum(y, 0.0)
    s = y.sum()
    if s <= 0:
        y[0] = 1.0
        s = 1.0
    y /= s
    y[0] = max(y[0], EPS_Z)
    y /= y.sum()
    return y, int(getattr(res, "nit", 0)), bool(res.success), str(getattr(res, "message", ""))


def solve_full_mirror(problem: Problem, batch: SampleBatch, maxiter: int, step0: float):
    dim = 1 + problem.n_total
    y = np.full(dim, 1.0 / dim, dtype=float)
    y[0] = max(y[0], EPS_Z)
    y /= y.sum()
    best_y = y.copy()
    best_obj = objective_and_grad_full(problem, batch, y)[0]
    for t in range(maxiter):
        obj, grad = objective_and_grad_full(problem, batch, y)
        if obj < best_obj:
            best_obj = obj
            best_y = y.copy()
        step = step0 / np.sqrt(t + 1.0)
        shifted = -step * grad
        shifted -= shifted.max()
        y *= np.exp(shifted)
        y = np.maximum(y, 1e-300)
        y /= y.sum()
        y[0] = max(y[0], EPS_Z)
        y /= y.sum()
    return best_y, maxiter, True, "mirror"


# ----------------------- structured monotone SAA solve -------------------- #

def compress_prefixes(problem: Problem, prefixes: Sequence[int], y: Array, tol: float):
    z, xs = prefixes_full_stakes(problem, prefixes, y)
    new_prefixes = list(prefixes)
    changed = False
    for ell in range(problem.k):
        a = new_prefixes[ell]
        while a > 0 and xs[ell][a - 1] <= tol:
            a -= 1
            changed = True
        new_prefixes[ell] = a
    if not changed:
        return list(prefixes), y
    new_dim = 1 + sum(new_prefixes)
    new_y = np.zeros(new_dim, dtype=float)
    new_y[0] = max(z, EPS_Z)
    idx = 1
    for ell, a in enumerate(new_prefixes):
        if a > 0:
            new_y[idx:idx + a] = xs[ell][:a]
        idx += a
    new_y /= new_y.sum()
    new_y[0] = max(new_y[0], EPS_Z)
    new_y /= new_y.sum()
    return new_prefixes, new_y


def compute_lambda_and_frontier(problem: Problem, batch: SampleBatch,
                                prefixes: Sequence[int], y: Array,
                                pos_tol: float = 1e-10) -> Tuple[float, List[float]]:
    z, xs = prefixes_full_stakes(problem, prefixes, y)
    grad_z, grad_xs, _ = sampled_grad_full(problem, batch, xs, z)
    active_grad_vals: List[float] = []
    if z > pos_tol:
        active_grad_vals.append(grad_z)
    for ell, a in enumerate(prefixes):
        if a > 0:
            vals = grad_xs[ell][:a][xs[ell][:a] > pos_tol]
            if vals.size:
                active_grad_vals.extend(vals.tolist())
    lam = float(np.mean(active_grad_vals)) if active_grad_vals else grad_z
    deltas: List[float] = []
    for ell, a in enumerate(prefixes):
        if a < len(problem.probs[ell]):
            frontier_grad = float(grad_xs[ell][a])
            deltas.append(frontier_grad - lam)
        else:
            deltas.append(-np.inf)
    return lam, deltas


def structured_saa_slsqp(problem: Problem, train: SampleBatch, eval_batch: SampleBatch,
                         aggressive: bool, max_outer: int, maxiter_inner: int,
                         ftol: float, compress_tol: float, frontier_tol: float) -> SolveResult:
    t0 = time.perf_counter()
    prefixes = [0] * problem.k
    y = initial_y_from_prefixes(problem, prefixes)
    total_nit = 0
    status = "ok"
    success = True

    for _ in range(max_outer):
        y, nit, ok, msg = solve_prefix_slsqp(problem, train, prefixes, y, maxiter_inner, ftol)
        total_nit += nit
        success = success and ok
        if not ok:
            status = f"inner_slsqp: {msg}"
        prefixes, y = compress_prefixes(problem, prefixes, y, compress_tol)
        lam, deltas = compute_lambda_and_frontier(problem, train, prefixes, y)
        positive = [ell for ell, d in enumerate(deltas) if d > frontier_tol]
        if not positive:
            break
        new_prefixes = list(prefixes)
        if aggressive:
            for ell in positive:
                new_prefixes[ell] += 1
        else:
            ell = int(np.argmax(deltas))
            new_prefixes[ell] += 1
        y = pad_warm_start(problem, prefixes, y, new_prefixes)
        prefixes = new_prefixes
    else:
        status = "max_outer_reached"
        success = False

    z, xs = prefixes_full_stakes(problem, prefixes, y)
    obj_train = objective_from_stakes(problem, train, xs, z)
    obj_eval = objective_from_stakes(problem, eval_batch, xs, z)
    elapsed = time.perf_counter() - t0
    return SolveResult(
        method="structured-slsqp",
        objective_train=obj_train,
        objective_eval=obj_eval,
        reserve=z,
        stakes=xs,
        prefixes=prefixes,
        elapsed_sec=elapsed,
        nit=total_nit,
        success=success,
        status=status,
    )


def full_saa_slsqp(problem: Problem, train: SampleBatch, eval_batch: SampleBatch,
                   maxiter: int, ftol: float) -> SolveResult:
    t0 = time.perf_counter()
    dim = 1 + problem.n_total
    y0 = np.zeros(dim, dtype=float)
    y0[0] = 1.0
    y, nit, success, status = solve_full_slsqp(problem, train, y0, maxiter, ftol)
    z, xs = full_stakes_from_y(problem, y)
    obj_train = objective_from_stakes(problem, train, xs, z)
    obj_eval = objective_from_stakes(problem, eval_batch, xs, z)
    elapsed = time.perf_counter() - t0
    return SolveResult(
        method="full-slsqp",
        objective_train=obj_train,
        objective_eval=obj_eval,
        reserve=z,
        stakes=xs,
        prefixes=[len(p) for p in problem.probs],
        elapsed_sec=elapsed,
        nit=nit,
        success=success,
        status=status,
    )


def full_saa_mirror(problem: Problem, train: SampleBatch, eval_batch: SampleBatch,
                    maxiter: int, step0: float) -> SolveResult:
    t0 = time.perf_counter()
    y, nit, success, status = solve_full_mirror(problem, train, maxiter=maxiter, step0=step0)
    z, xs = full_stakes_from_y(problem, y)
    obj_train = objective_from_stakes(problem, train, xs, z)
    obj_eval = objective_from_stakes(problem, eval_batch, xs, z)
    elapsed = time.perf_counter() - t0
    return SolveResult(
        method="full-mirror",
        objective_train=obj_train,
        objective_eval=obj_eval,
        reserve=z,
        stakes=xs,
        prefixes=[len(p) for p in problem.probs],
        elapsed_sec=elapsed,
        nit=nit,
        success=success,
        status=status,
    )


# ------------------------------ benchmarking ------------------------------ #

def flatten_stakes(stakes: Sequence[Array]) -> Array:
    return np.concatenate([np.asarray(x, dtype=float) for x in stakes])


def aggregate(records: Sequence[TrialRecord]) -> dict:
    methods = sorted({r.method for r in records})
    out = {"methods": methods, "count": len(records), "by_method": {}}
    for m in methods:
        sub = [r for r in records if r.method == m]
        out["by_method"][m] = {
            "mean_time_sec": float(np.mean([r.elapsed_sec for r in sub])),
            "median_time_sec": float(np.median([r.elapsed_sec for r in sub])),
            "mean_objective_gap_train": float(np.mean([r.objective_gap_train for r in sub])),
            "max_objective_gap_train": float(np.max([r.objective_gap_train for r in sub])),
            "mean_objective_gap_eval": float(np.mean([r.objective_gap_eval for r in sub])),
            "max_objective_gap_eval": float(np.max([r.objective_gap_eval for r in sub])),
            "mean_max_solution_diff_to_best": float(np.mean([r.max_solution_diff_to_best for r in sub])),
            "max_max_solution_diff_to_best": float(np.max([r.max_solution_diff_to_best for r in sub])),
            "successes": int(sum(1 for r in sub if r.success)),
            "total": len(sub),
        }
    return out


def run_trial(case: str, trial: int, seed: int, n_list: Sequence[int],
              train_samples: int, eval_samples: int, overround: float, noise: float,
              aggressive: bool, max_outer: int, maxiter_inner: int, full_maxiter: int,
              ftol: float, compress_tol: float, frontier_tol: float,
              methods: Sequence[str]) -> List[TrialRecord]:
    rng = np.random.default_rng(seed)
    problem = random_problem(n_list, overround=overround, noise=noise, rng=rng)
    train = sample_batch(problem, nsamples=train_samples, rng=rng)
    eval_batch = sample_batch(problem, nsamples=eval_samples, rng=rng)

    results: List[SolveResult] = []
    for method in methods:
        if method == "structured-slsqp":
            results.append(structured_saa_slsqp(problem, train, eval_batch,
                                                aggressive=aggressive,
                                                max_outer=max_outer,
                                                maxiter_inner=maxiter_inner,
                                                ftol=ftol,
                                                compress_tol=compress_tol,
                                                frontier_tol=frontier_tol))
        elif method == "full-slsqp":
            results.append(full_saa_slsqp(problem, train, eval_batch,
                                          maxiter=full_maxiter, ftol=ftol))
        elif method == "full-mirror":
            results.append(full_saa_mirror(problem, train, eval_batch,
                                           maxiter=full_maxiter, step0=0.5))
        else:
            raise ValueError(f"Unknown method: {method}")

    best_train = max(r.objective_train for r in results)
    best_eval = max(r.objective_eval for r in results)
    best_by_eval = max(results, key=lambda r: r.objective_eval)
    best_vec = flatten_stakes(best_by_eval.stakes)

    out: List[TrialRecord] = []
    for r in results:
        vec = flatten_stakes(r.stakes)
        out.append(TrialRecord(
            case=case,
            trial=trial,
            seed=seed,
            method=r.method,
            markets=problem.k,
            total_outcomes=problem.n_total,
            train_samples=train_samples,
            eval_samples=eval_samples,
            avg_outcomes=float(np.mean(n_list)),
            overround=overround,
            noise=noise,
            elapsed_sec=r.elapsed_sec,
            objective_train=r.objective_train,
            objective_eval=r.objective_eval,
            objective_gap_train=float(best_train - r.objective_train),
            objective_gap_eval=float(best_eval - r.objective_eval),
            max_solution_diff_to_best=float(np.max(np.abs(vec - best_vec))),
            l1_solution_diff_to_best=float(np.sum(np.abs(vec - best_vec))),
            reserve=r.reserve,
            prefix_total=int(sum(r.prefixes)),
            nit=r.nit,
            success=r.success,
            status=r.status,
        ))
    return out


def write_outputs(records: Sequence[TrialRecord], json_out: Path, csv_out: Path):
    summary = aggregate(records)
    json_payload = {
        "summary": summary,
        "records": [asdict(r) for r in records],
    }
    json_out.write_text(json.dumps(json_payload, indent=2), encoding="utf-8")
    with csv_out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(asdict(records[0]).keys()))
        writer.writeheader()
        for r in records:
            writer.writerow(asdict(r))
    print(json.dumps(summary, indent=2))


# ---------------------------------- CLI ----------------------------------- #

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cases", nargs="+", default=["100x3", "250x3", "500x3"],
                   help="Case specs such as 100x3, 250x2-5, or 3,4,5,6")
    p.add_argument("--trials", type=int, default=3)
    p.add_argument("--seed", type=int, default=12345)
    p.add_argument("--train-samples", type=int, default=4000)
    p.add_argument("--eval-samples", type=int, default=12000)
    p.add_argument("--overround", type=float, default=1.05)
    p.add_argument("--noise", type=float, default=0.15)
    p.add_argument("--aggressive", action="store_true",
                   help="Expand all positive frontier markets at once")
    p.add_argument("--max-outer", type=int, default=10_000)
    p.add_argument("--maxiter-inner", type=int, default=250)
    p.add_argument("--full-maxiter", type=int, default=500)
    p.add_argument("--ftol", type=float, default=1e-9)
    p.add_argument("--compress-tol", type=float, default=1e-10)
    p.add_argument("--frontier-tol", type=float, default=1e-8)
    p.add_argument("--methods", nargs="+",
                   default=["structured-slsqp", "full-slsqp"],
                   choices=["structured-slsqp", "full-slsqp", "full-mirror"],
                   help="Methods to benchmark")
    p.add_argument("--json-out", type=Path,
                   default=Path("simultaneous_kelly_large_scale_optimized.json"))
    p.add_argument("--csv-out", type=Path,
                   default=Path("simultaneous_kelly_large_scale_optimized.csv"))
    return p


def main():
    args = build_parser().parse_args()
    master_rng = np.random.default_rng(args.seed)
    records: List[TrialRecord] = []
    for case in args.cases:
        for trial in range(args.trials):
            seed = int(master_rng.integers(0, 2**31 - 1))
            n_list = parse_case(case, np.random.default_rng(seed + 17))
            records.extend(run_trial(
                case=case,
                trial=trial,
                seed=seed,
                n_list=n_list,
                train_samples=args.train_samples,
                eval_samples=args.eval_samples,
                overround=args.overround,
                noise=args.noise,
                aggressive=args.aggressive,
                max_outer=args.max_outer,
                maxiter_inner=args.maxiter_inner,
                full_maxiter=args.full_maxiter,
                ftol=args.ftol,
                compress_tol=args.compress_tol,
                frontier_tol=args.frontier_tol,
                methods=args.methods,
            ))
    if not records:
        raise SystemExit("No records generated.")
    write_outputs(records, args.json_out, args.csv_out)


if __name__ == "__main__":
    main()
