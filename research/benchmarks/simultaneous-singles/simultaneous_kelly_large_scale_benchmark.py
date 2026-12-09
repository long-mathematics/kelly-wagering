#!/usr/bin/env python3
"""
Large-scale benchmark for simultaneous independent multinomial Kelly betting.

This script is intended for *large* instances, including hundreds or thousands
of simultaneous markets. Exact enumeration of the joint state space is
impossible in that regime, so the benchmark switches to a deterministic
sample-average approximation (SAA): both methods optimize the same Monte Carlo
training objective and are compared on both the training sample and a separate
holdout sample.

Methods compared
----------------
1. Structured prefix-expansion solver:
   - Sort each market by edge s_i = p_i * d_i.
   - Start from reserve only.
   - On each current prefix support, solve the restricted SAA problem over the
     simplex using exponentiated-gradient / mirror ascent.
   - Compute next-excluded marginal violations and expand the single most
     violated market.

2. Full-space baseline solver:
   - Solve the same SAA problem on the full stake simplex using the same mirror
     ascent engine.

Outputs
-------
- JSON summary with per-trial metrics and aggregated means.
- CSV with one row per trial.

Caveat
------
For thousands of markets, exact objective values are unavailable in general.
Agreement is therefore checked on the common SAA training objective and an
independent holdout sample. A close match on both is strong evidence that the
methods agree up to tolerance on the sampled approximation.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable, List, Sequence, Tuple

import numpy as np

Array = np.ndarray


# ----------------------------- Data structures ----------------------------- #

@dataclass
class Problem:
    probs: List[Array]          # sorted by decreasing s_i = p_i d_i
    odds: List[Array]           # aligned with probs
    scores: List[Array]         # p_i d_i, sorted decreasing

    @property
    def k(self) -> int:
        return len(self.probs)

    @property
    def n_total(self) -> int:
        return sum(len(p) for p in self.probs)


@dataclass
class SampleBatch:
    # For each market ell, outcomes[ell] is an int array of shape (S,) with
    # sampled category labels in {0, ..., n_ell-1}.
    outcomes: List[Array]

    @property
    def nsamples(self) -> int:
        return int(self.outcomes[0].shape[0]) if self.outcomes else 0


@dataclass
class MirrorSolveResult:
    objective_train: float
    objective_eval: float
    reserve: float
    stakes: List[Array]
    prefixes: List[int]
    elapsed_sec: float
    nit: int
    history_len: int | None = None
    method: str = ""


@dataclass
class TrialRecord:
    case: str
    trial: int
    seed: int
    markets: int
    total_outcomes: int
    avg_outcomes: float
    train_samples: int
    eval_samples: int
    overround: float
    noise: float
    structured_time: float
    full_time: float
    speedup_full_over_structured: float
    structured_train_obj: float
    full_train_obj: float
    structured_eval_obj: float
    full_eval_obj: float
    train_gap_abs: float
    eval_gap_abs: float
    max_solution_diff: float
    l1_solution_diff: float
    structured_prefix_total: int
    structured_history_len: int
    structured_nit: int
    full_nit: int


# ----------------------------- Problem generation -------------------------- #

def _random_outcome_count(spec: str, rng: np.random.Generator) -> int:
    if "-" in spec:
        lo, hi = spec.split("-", 1)
        lo_i, hi_i = int(lo), int(hi)
        if lo_i > hi_i:
            raise ValueError(f"Bad outcome range: {spec}")
        return int(rng.integers(lo_i, hi_i + 1))
    return int(spec)


def parse_case(case: str, rng: np.random.Generator) -> List[int]:
    """
    Parse case strings such as
      1000x3     -> 1000 markets, each with 3 outcomes
      250x2-5    -> 250 markets, each with a random outcome count in [2, 5]
      4,5,6,7    -> explicit list of market sizes
    """
    case = case.strip().lower()
    if "," in case:
        return [int(x) for x in case.split(",") if x.strip()]
    if "x" in case:
        left, right = case.split("x", 1)
        k = int(left)
        return [_random_outcome_count(right, rng) for _ in range(k)]
    raise ValueError(f"Could not parse case string: {case}")


def random_problem(
    n_list: Sequence[int],
    overround: float,
    noise: float,
    rng: np.random.Generator,
) -> Problem:
    probs: List[Array] = []
    odds: List[Array] = []
    scores: List[Array] = []
    for n in n_list:
        # Subjective probabilities.
        p = rng.dirichlet(np.ones(n))

        # Generate a bookmaker-implied distribution with overround and noise.
        # q_i are implied probabilities; odds = 1/q_i.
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


# ---------------------------- Packing / unpacking -------------------------- #

def pack_simplex(z: float, xs: Sequence[Array]) -> Array:
    return np.concatenate([[float(z)]] + [np.asarray(x, dtype=float) for x in xs])


def unpack_simplex(y: Array, prefixes: Sequence[int]) -> Tuple[float, List[Array]]:
    z = float(y[0])
    xs: List[Array] = []
    idx = 1
    for a in prefixes:
        xs.append(np.asarray(y[idx:idx + a], dtype=float))
        idx += a
    return z, xs


def full_stakes_from_simplex(y: Array, problem: Problem, prefixes: Sequence[int]) -> Tuple[float, List[Array]]:
    z, xs = unpack_simplex(y, prefixes)
    full_x: List[Array] = []
    for p, xa in zip(problem.probs, xs):
        out = np.zeros(len(p), dtype=float)
        out[:len(xa)] = xa
        full_x.append(out)
    return z, full_x


def simplex_initialization(problem: Problem, prefixes: Sequence[int], eps: float = 1e-12) -> Array:
    xs: List[Array] = []
    total_coords = 1 + sum(prefixes)
    if total_coords == 1:
        return np.array([1.0], dtype=float)
    reserve = 0.9
    remaining = 0.1
    for ell, a in enumerate(prefixes):
        if a == 0:
            xs.append(np.zeros(0, dtype=float))
            continue
        weights = np.maximum(problem.scores[ell][:a] - 1.0, 0.0)
        if weights.sum() <= 0:
            weights = np.ones(a, dtype=float)
        weights = weights / weights.sum()
        xs.append(remaining * weights / len([b for b in prefixes if b > 0]))
    y = pack_simplex(reserve, xs)
    # Add a tiny epsilon and renormalize so mirror updates can activate all allowed coords.
    y = np.maximum(y, eps)
    y /= y.sum()
    return y


def extend_warm_start(y_old: Array, prefixes_old: Sequence[int], market_to_expand: int, problem: Problem) -> Array:
    z, xs = unpack_simplex(y_old, prefixes_old)
    xs_new: List[Array] = []
    for ell, xa in enumerate(xs):
        if ell == market_to_expand:
            new_coord = np.array([max(1e-10, 1e-4 * z)], dtype=float)
            xa2 = np.concatenate([xa, new_coord])
            xs_new.append(xa2)
        else:
            xs_new.append(xa.copy())
    y = pack_simplex(max(1e-12, z - 1e-4 * z), xs_new)
    y = np.maximum(y, 1e-12)
    y /= y.sum()
    return y


# --------------------------- SAA objective / gradient ---------------------- #

def objective_and_gradient_saa(
    y: Array,
    problem: Problem,
    batch: SampleBatch,
    prefixes: Sequence[int],
) -> Tuple[float, Array]:
    """
    Deterministic SAA objective and gradient on the current restricted support.

    Coordinates of y are [reserve z, allowed stakes...], summing to 1.
    """
    z, xs = unpack_simplex(y, prefixes)
    S = batch.nsamples
    wealth = np.full(S, z, dtype=float)

    # Add market contributions to sample wealth.
    for ell, (a, odd, idx) in enumerate(zip(prefixes, problem.odds, batch.outcomes)):
        if a == 0:
            continue
        x = xs[ell]
        # Stakes beyond the current prefix are zero.
        active_idx = idx < a
        if np.any(active_idx):
            chosen = idx[active_idx]
            wealth[active_idx] += odd[chosen] * x[chosen]

    wealth = np.maximum(wealth, 1e-300)
    inv_wealth = 1.0 / wealth
    obj = float(np.mean(np.log(wealth)))

    grad_parts: List[Array] = []
    grad_reserve = float(np.mean(inv_wealth))
    grad_parts.append(np.array([grad_reserve], dtype=float))

    for ell, (a, odd, idx) in enumerate(zip(prefixes, problem.odds, batch.outcomes)):
        if a == 0:
            grad_parts.append(np.zeros(0, dtype=float))
            continue
        # Gradient wrt active stake i is d_i * mean(1[idx=i] / wealth).
        weighted_counts = np.bincount(idx, weights=inv_wealth, minlength=a)
        grad_x = odd[:a] * (weighted_counts[:a] / S)
        grad_parts.append(grad_x.astype(float))

    grad = np.concatenate(grad_parts)
    return obj, grad


def evaluate_solution(y: Array, problem: Problem, batch: SampleBatch, prefixes: Sequence[int]) -> float:
    return objective_and_gradient_saa(y, problem, batch, prefixes)[0]


# -------------------------- Mirror ascent on simplex ----------------------- #

def mirror_ascent_simplex(
    y0: Array,
    problem: Problem,
    batch_train: SampleBatch,
    batch_eval: SampleBatch,
    prefixes: Sequence[int],
    max_iter: int = 400,
    step0: float = 1.0,
    tol: float = 1e-9,
) -> Tuple[Array, float, float, int]:
    """
    Exponentiated-gradient / mirror ascent on the simplex for the SAA objective.
    Uses backtracking and returns the best training objective iterate.
    """
    y = np.maximum(y0.astype(float), 1e-16)
    y /= y.sum()
    best_y = y.copy()
    best_obj, grad = objective_and_gradient_saa(y, problem, batch_train, prefixes)
    best_eval = evaluate_solution(y, problem, batch_eval, prefixes)

    no_improve = 0
    for it in range(1, max_iter + 1):
        obj, grad = objective_and_gradient_saa(y, problem, batch_train, prefixes)
        if obj > best_obj + 1e-15:
            best_obj = obj
            best_y = y.copy()
            best_eval = evaluate_solution(y, problem, batch_eval, prefixes)
            no_improve = 0
        else:
            no_improve += 1

        if no_improve >= 20:
            break

        # Backtracking exponentiated-gradient step.
        step = step0 / math.sqrt(it)
        improved = False
        grad_centered = grad - np.max(grad)
        for _ in range(20):
            log_update = np.log(np.maximum(y, 1e-300)) + step * grad_centered
            log_update -= np.max(log_update)
            y_new = np.exp(log_update)
            y_new /= y_new.sum()
            obj_new, _ = objective_and_gradient_saa(y_new, problem, batch_train, prefixes)
            if obj_new >= obj - 1e-12:
                y = y_new
                improved = True
                break
            step *= 0.5
        if not improved:
            break

        if abs(obj_new - obj) <= tol * max(1.0, abs(obj)):
            y = y_new
            break

    final_train = evaluate_solution(best_y, problem, batch_train, prefixes)
    final_eval = evaluate_solution(best_y, problem, batch_eval, prefixes)
    return best_y, final_train, final_eval, it


# ---------------------- Structured and full-space solvers ------------------ #

def lambda_and_next_violations(
    y: Array,
    problem: Problem,
    batch_train: SampleBatch,
    prefixes: Sequence[int],
    active_tol: float,
) -> Tuple[float, List[float], float, List[Array]]:
    obj, grad = objective_and_gradient_saa(y, problem, batch_train, prefixes)
    z, xs = unpack_simplex(y, prefixes)

    # Estimate common marginal value lambda from currently positive allowed coords.
    positive_gradients: List[float] = []
    idx = 0
    if z > active_tol:
        positive_gradients.append(float(grad[idx]))
    idx += 1
    for ell, a in enumerate(prefixes):
        for i in range(a):
            if xs[ell][i] > active_tol:
                positive_gradients.append(float(grad[idx + i]))
        idx += a
    lam = float(np.mean(positive_gradients)) if positive_gradients else float(grad[0])

    violations: List[float] = []
    for ell, a in enumerate(prefixes):
        if a >= len(problem.probs[ell]):
            violations.append(float("-inf"))
            continue
        # Excluded derivative for the next outcome in market ell.
        next_prefixes = list(prefixes)
        next_prefixes[ell] = a + 1
        # Instead of building a bigger vector, use the gradient formula directly from the batch.
        idxs = batch_train.outcomes[ell]
        wealth_obj, _ = objective_and_gradient_saa(y, problem, batch_train, prefixes)
        # Recompute inv wealth efficiently.
        z0, xs0 = unpack_simplex(y, prefixes)
        S = batch_train.nsamples
        wealth = np.full(S, z0, dtype=float)
        for m, (am, odd, sample_idx) in enumerate(zip(prefixes, problem.odds, batch_train.outcomes)):
            if am == 0:
                continue
            x = xs0[m]
            active_idx = sample_idx < am
            if np.any(active_idx):
                chosen = sample_idx[active_idx]
                wealth[active_idx] += odd[chosen] * x[chosen]
        inv_wealth = 1.0 / np.maximum(wealth, 1e-300)
        i = a
        weights = inv_wealth[idxs == i]
        derivative = float(problem.odds[ell][i] * (weights.sum() / batch_train.nsamples))
        violations.append(derivative - lam)
    full_stakes = []
    for ell, p in enumerate(problem.probs):
        stake = np.zeros(len(p), dtype=float)
        a = prefixes[ell]
        if a > 0:
            stake[:a] = xs[ell]
        full_stakes.append(stake)
    return lam, violations, obj, full_stakes


def solve_structured(
    problem: Problem,
    batch_train: SampleBatch,
    batch_eval: SampleBatch,
    choose: str = "largest",
    max_outer: int | None = None,
    max_inner_iter: int = 400,
    active_tol: float = 1e-7,
    violation_tol: float = 5e-5,
) -> MirrorSolveResult:
    prefixes = [0] * problem.k
    y = np.array([1.0], dtype=float)
    history_len = 0
    t0 = time.perf_counter()
    nit_total = 0

    if max_outer is None:
        max_outer = problem.n_total

    while True:
        history_len += 1
        y, train_obj, eval_obj, nit = mirror_ascent_simplex(
            y,
            problem,
            batch_train,
            batch_eval,
            prefixes,
            max_iter=max_inner_iter,
        )
        nit_total += nit
        lam, violations, _, full_stakes = lambda_and_next_violations(
            y, problem, batch_train, prefixes, active_tol
        )
        positive = [(ell, v) for ell, v in enumerate(violations) if v > violation_tol]
        if not positive or history_len >= max_outer:
            elapsed = time.perf_counter() - t0
            z, stakes = full_stakes_from_simplex(y, problem, prefixes)
            return MirrorSolveResult(
                method="structured-prefix-mirror",
                objective_train=train_obj,
                objective_eval=eval_obj,
                reserve=z,
                stakes=stakes,
                prefixes=prefixes.copy(),
                elapsed_sec=elapsed,
                nit=nit_total,
                history_len=history_len,
            )
        market = max(positive, key=lambda t: t[1])[0] if choose == "largest" else positive[0][0]
        y = extend_warm_start(y, prefixes, market, problem)
        prefixes[market] += 1


def solve_full_space(
    problem: Problem,
    batch_train: SampleBatch,
    batch_eval: SampleBatch,
    max_inner_iter: int = 400,
) -> MirrorSolveResult:
    prefixes = [len(p) for p in problem.probs]
    y0 = simplex_initialization(problem, prefixes)
    t0 = time.perf_counter()
    y, train_obj, eval_obj, nit = mirror_ascent_simplex(
        y0,
        problem,
        batch_train,
        batch_eval,
        prefixes,
        max_iter=max_inner_iter,
    )
    elapsed = time.perf_counter() - t0
    z, stakes = full_stakes_from_simplex(y, problem, prefixes)
    return MirrorSolveResult(
        method="full-space-mirror",
        objective_train=train_obj,
        objective_eval=eval_obj,
        reserve=z,
        stakes=stakes,
        prefixes=prefixes,
        elapsed_sec=elapsed,
        nit=nit,
    )


# ----------------------------- Trial orchestration ------------------------- #

def max_abs_solution_difference(a: MirrorSolveResult, b: MirrorSolveResult) -> float:
    errs = [abs(a.reserve - b.reserve)]
    for xa, xb in zip(a.stakes, b.stakes):
        errs.append(float(np.max(np.abs(xa - xb))))
    return max(errs) if errs else 0.0


def l1_solution_difference(a: MirrorSolveResult, b: MirrorSolveResult) -> float:
    diff = abs(a.reserve - b.reserve)
    for xa, xb in zip(a.stakes, b.stakes):
        diff += float(np.sum(np.abs(xa - xb)))
    return diff


def run_trial(
    case_str: str,
    seed: int,
    overround: float,
    noise: float,
    train_samples: int,
    eval_samples: int,
    structured_inner_iter: int,
    full_inner_iter: int,
    choose: str,
) -> TrialRecord:
    rng = np.random.default_rng(seed)
    n_list = parse_case(case_str, rng)
    problem = random_problem(n_list, overround=overround, noise=noise, rng=rng)
    batch_train = sample_batch(problem, train_samples, rng)
    batch_eval = sample_batch(problem, eval_samples, rng)

    structured = solve_structured(
        problem,
        batch_train,
        batch_eval,
        choose=choose,
        max_inner_iter=structured_inner_iter,
    )
    full = solve_full_space(
        problem,
        batch_train,
        batch_eval,
        max_inner_iter=full_inner_iter,
    )

    return TrialRecord(
        case=case_str,
        trial=-1,
        seed=seed,
        markets=len(n_list),
        total_outcomes=sum(n_list),
        avg_outcomes=float(np.mean(n_list)),
        train_samples=train_samples,
        eval_samples=eval_samples,
        overround=overround,
        noise=noise,
        structured_time=structured.elapsed_sec,
        full_time=full.elapsed_sec,
        speedup_full_over_structured=(full.elapsed_sec / structured.elapsed_sec) if structured.elapsed_sec > 0 else math.inf,
        structured_train_obj=structured.objective_train,
        full_train_obj=full.objective_train,
        structured_eval_obj=structured.objective_eval,
        full_eval_obj=full.objective_eval,
        train_gap_abs=abs(full.objective_train - structured.objective_train),
        eval_gap_abs=abs(full.objective_eval - structured.objective_eval),
        max_solution_diff=max_abs_solution_difference(structured, full),
        l1_solution_diff=l1_solution_difference(structured, full),
        structured_prefix_total=sum(structured.prefixes),
        structured_history_len=structured.history_len or 0,
        structured_nit=structured.nit,
        full_nit=full.nit,
    )


# --------------------------------- I/O ------------------------------------ #

def aggregate_records(records: Sequence[TrialRecord]) -> dict:
    def mean(attr: str) -> float:
        vals = [float(getattr(r, attr)) for r in records]
        return float(np.mean(vals)) if vals else float("nan")
    return {
        "n_trials": len(records),
        "mean_structured_time": mean("structured_time"),
        "mean_full_time": mean("full_time"),
        "mean_speedup_full_over_structured": mean("speedup_full_over_structured"),
        "mean_train_gap_abs": mean("train_gap_abs"),
        "mean_eval_gap_abs": mean("eval_gap_abs"),
        "mean_max_solution_diff": mean("max_solution_diff"),
        "mean_l1_solution_diff": mean("l1_solution_diff"),
        "mean_structured_prefix_total": mean("structured_prefix_total"),
        "mean_structured_history_len": mean("structured_history_len"),
    }


def write_csv(records: Sequence[TrialRecord], path: Path) -> None:
    if not records:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(asdict(records[0]).keys()))
        writer.writeheader()
        for r in records:
            writer.writerow(asdict(r))


def main() -> None:
    parser = argparse.ArgumentParser(description="Large-scale simultaneous Kelly benchmark via sample-average approximation.")
    parser.add_argument("--cases", nargs="+", default=["100x3", "250x3", "500x3", "1000x3"],
                        help="Case strings such as 1000x3, 250x2-5, or explicit 4,5,6,7")
    parser.add_argument("--trials", type=int, default=3)
    parser.add_argument("--seed", type=int, default=12345)
    parser.add_argument("--overround", type=float, default=1.08)
    parser.add_argument("--noise", type=float, default=0.35)
    parser.add_argument("--train-samples", type=int, default=4000)
    parser.add_argument("--eval-samples", type=int, default=12000)
    parser.add_argument("--structured-inner-iter", type=int, default=250)
    parser.add_argument("--full-inner-iter", type=int, default=400)
    parser.add_argument("--choose", choices=["largest", "first"], default="largest")
    parser.add_argument("--json-out", type=Path, default=Path("large_scale_simultaneous_kelly_benchmark.json"))
    parser.add_argument("--csv-out", type=Path, default=Path("large_scale_simultaneous_kelly_benchmark.csv"))
    args = parser.parse_args()

    all_records: List[TrialRecord] = []
    base_rng = np.random.default_rng(args.seed)

    for case in args.cases:
        case_records: List[TrialRecord] = []
        for trial in range(args.trials):
            seed = int(base_rng.integers(0, 2**31 - 1))
            rec = run_trial(
                case_str=case,
                seed=seed,
                overround=args.overround,
                noise=args.noise,
                train_samples=args.train_samples,
                eval_samples=args.eval_samples,
                structured_inner_iter=args.structured_inner_iter,
                full_inner_iter=args.full_inner_iter,
                choose=args.choose,
            )
            rec.trial = trial
            case_records.append(rec)
            all_records.append(rec)
            print(
                f"[{case} trial {trial}] structured={rec.structured_time:.3f}s, "
                f"full={rec.full_time:.3f}s, eval_gap={rec.eval_gap_abs:.3e}, "
                f"prefix_total={rec.structured_prefix_total}"
            )

    by_case: dict[str, dict] = {}
    for case in args.cases:
        records = [r for r in all_records if r.case == case]
        by_case[case] = aggregate_records(records)

    payload = {
        "settings": {
            "cases": args.cases,
            "trials": args.trials,
            "seed": args.seed,
            "overround": args.overround,
            "noise": args.noise,
            "train_samples": args.train_samples,
            "eval_samples": args.eval_samples,
            "structured_inner_iter": args.structured_inner_iter,
            "full_inner_iter": args.full_inner_iter,
            "choose": args.choose,
            "note": "All objective values are Monte Carlo sample-average approximations. Exact evaluation is not feasible at this scale in general.",
        },
        "overall": aggregate_records(all_records),
        "by_case": by_case,
        "records": [asdict(r) for r in all_records],
    }

    args.json_out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    write_csv(all_records, args.csv_out)
    print(f"Wrote {args.json_out}")
    print(f"Wrote {args.csv_out}")


if __name__ == "__main__":
    main()
