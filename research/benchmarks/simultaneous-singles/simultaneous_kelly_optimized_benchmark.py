#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import math
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, minimize

try:
    import cvxpy as cp  # type: ignore
    HAVE_CVXPY = True
except Exception:
    HAVE_CVXPY = False

Array = np.ndarray


# ---------------------------------------------------------------------------
# Data structures
# ---------------------------------------------------------------------------

@dataclass
class Problem:
    probs: List[Array]   # sorted by decreasing score s_i = p_i d_i
    odds: List[Array]
    scores: List[Array]
    perms: List[Array]

    @property
    def k(self) -> int:
        return len(self.probs)

    @property
    def n_list(self) -> List[int]:
        return [len(p) for p in self.probs]

    @property
    def n_total(self) -> int:
        return sum(self.n_list)


@dataclass
class PrefixData:
    prefixes: Tuple[int, ...]
    C: Array            # shape (m, S)
    coord_meta: List[Tuple[int, int]]  # (-1,-1) reserve, then (market, outcome)


@dataclass
class EvalResult:
    objective: float
    gradient: Array
    hessian: Optional[Array]
    W: Array
    weighted_inv: Array


@dataclass
class SolveResult:
    method: str
    objective: float
    reserve: float
    stakes: List[Array]
    prefixes: List[int]
    elapsed_sec: float
    success: bool
    nit: int
    message: str
    history_len: Optional[int] = None
    fw_gap: Optional[float] = None


@dataclass
class TrialRecord:
    case: str
    trial: int
    seed: int
    states: int
    total_outcomes: int
    method: str
    elapsed_sec: float
    objective: float
    reserve: float
    prefixes: List[int]
    success: bool
    nit: int
    history_len: Optional[int]
    fw_gap: Optional[float]
    objective_gap_vs_best: float
    max_solution_diff_vs_best: float


# ---------------------------------------------------------------------------
# Random problem generation
# ---------------------------------------------------------------------------

def random_problem(n_list: Sequence[int], overround: float, noise: float, rng: np.random.Generator) -> Problem:
    probs: List[Array] = []
    odds: List[Array] = []
    scores: List[Array] = []
    perms: List[Array] = []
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
        perms.append(perm)
    return Problem(probs=probs, odds=odds, scores=scores, perms=perms)


# ---------------------------------------------------------------------------
# Exact joint-state model
# ---------------------------------------------------------------------------

class ExactJointModel:
    """
    Exact enumeration model for moderate-sized simultaneous independent
    multinomial Kelly problems.
    """

    def __init__(self, problem: Problem, max_states: int = 200_000) -> None:
        self.problem = problem
        self.n_list = problem.n_list
        nstates = 1
        for n in self.n_list:
            nstates *= n
        if nstates > max_states:
            raise ValueError(
                f"Exact enumeration would require {nstates} joint states; "
                f"raise --max-states or switch to the large-scale SAA script."
            )
        self.nstates = int(nstates)
        grids = np.meshgrid(*[np.arange(n, dtype=np.int32) for n in self.n_list], indexing='ij')
        self.state_indices = [g.ravel() for g in grids]
        state_probs = np.ones(self.nstates, dtype=float)
        for p, idx in zip(problem.probs, self.state_indices):
            state_probs *= p[idx]
        self.state_probs = state_probs
        self._prefix_cache: Dict[Tuple[int, ...], PrefixData] = {}

    def build_prefix_data(self, prefixes: Sequence[int]) -> PrefixData:
        key = tuple(int(a) for a in prefixes)
        cached = self._prefix_cache.get(key)
        if cached is not None:
            return cached
        coord_meta: List[Tuple[int, int]] = [(-1, -1)]
        rows = [np.ones(self.nstates, dtype=float)]
        for ell, a in enumerate(key):
            idx = self.state_indices[ell]
            odds = self.problem.odds[ell]
            for i in range(a):
                rows.append(odds[i] * (idx == i).astype(float))
                coord_meta.append((ell, i))
        C = np.vstack(rows)
        out = PrefixData(prefixes=key, C=C, coord_meta=coord_meta)
        self._prefix_cache[key] = out
        return out

    def evaluate(self, y: Array, prefixes: Sequence[int], hessian: bool = False) -> EvalResult:
        pdata = self.build_prefix_data(prefixes)
        C = pdata.C
        W = C.T @ y
        if np.any(W <= 0.0):
            # Should not occur for feasible simplex y with positive reserve / odds,
            # but return a barrier-like value if it does.
            m = len(y)
            grad = np.zeros(m, dtype=float)
            H = np.zeros((m, m), dtype=float) if hessian else None
            return EvalResult(objective=-math.inf, gradient=grad, hessian=H, W=W, weighted_inv=np.full_like(W, math.nan))
        weighted_inv = self.state_probs / W
        obj = float(np.dot(self.state_probs, np.log(W)))
        grad = C @ weighted_inv
        H = None
        if hessian:
            weight2 = self.state_probs / (W * W)
            H = -(C * weight2[None, :]) @ C.T
        return EvalResult(objective=obj, gradient=grad, hessian=H, W=W, weighted_inv=weighted_inv)

    def excluded_frontier_derivatives(self, weighted_inv: Array, prefixes: Sequence[int]) -> List[float]:
        out: List[float] = []
        for ell, a in enumerate(prefixes):
            if a >= len(self.problem.probs[ell]):
                out.append(float('-inf'))
                continue
            bc = np.bincount(self.state_indices[ell], weights=weighted_inv, minlength=len(self.problem.probs[ell]))
            out.append(float(self.problem.odds[ell][a] * bc[a]))
        return out


# ---------------------------------------------------------------------------
# Simplex packing helpers
# ---------------------------------------------------------------------------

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
    stakes: List[Array] = []
    for p, xa in zip(problem.probs, xs):
        x = np.zeros(len(p), dtype=float)
        x[:len(xa)] = xa
        stakes.append(x)
    return z, stakes


def simplex_warm_start(problem: Problem, prefixes: Sequence[int], eps: float = 1e-12) -> Array:
    active_markets = sum(1 for a in prefixes if a > 0)
    if active_markets == 0:
        return np.array([1.0], dtype=float)
    xs: List[Array] = []
    reserve = 0.9
    remaining = 0.1
    for ell, a in enumerate(prefixes):
        if a == 0:
            xs.append(np.zeros(0, dtype=float))
            continue
        w = np.maximum(problem.scores[ell][:a] - 1.0, 0.0)
        if w.sum() <= 0:
            w = np.ones(a, dtype=float)
        w = w / w.sum()
        xs.append(remaining * w / active_markets)
    y = pack_simplex(reserve, xs)
    y = np.maximum(y, eps)
    y /= y.sum()
    return y


def extend_warm_start(y_old: Array, prefixes_old: Sequence[int], expand_markets: Sequence[int], tol_mass: float = 1e-6) -> Array:
    z, xs = unpack_simplex(y_old, prefixes_old)
    expand_set = set(expand_markets)
    xs_new: List[Array] = []
    donate = min(z * 0.05, tol_mass * max(1, len(expand_set)))
    per_new = donate / max(1, len(expand_set))
    z_new = max(1e-12, z - donate)
    for ell, xa in enumerate(xs):
        if ell in expand_set:
            xs_new.append(np.concatenate([xa, [per_new]]))
        else:
            xs_new.append(xa.copy())
    y = pack_simplex(z_new, xs_new)
    y = np.maximum(y, 1e-12)
    y /= y.sum()
    return y


def compress_prefixes(problem: Problem, prefixes: Sequence[int], y: Array, tol: float) -> Tuple[List[int], Array]:
    z, xs = unpack_simplex(y, prefixes)
    new_prefixes: List[int] = []
    new_xs: List[Array] = []
    for p, a, xa in zip(problem.probs, prefixes, xs):
        b = a
        while b > 0 and xa[b - 1] <= tol:
            b -= 1
        new_prefixes.append(b)
        new_xs.append(xa[:b].copy())
    y_new = pack_simplex(z, new_xs)
    y_new = np.maximum(y_new, 1e-15)
    y_new /= y_new.sum()
    return new_prefixes, y_new


# ---------------------------------------------------------------------------
# Solver backends for a fixed support
# ---------------------------------------------------------------------------

def solve_restricted_slsqp(model: ExactJointModel, prefixes: Sequence[int], y0: Optional[Array], maxiter: int, ftol: float) -> Tuple[Array, int, bool, str, Optional[float]]:
    pdata = model.build_prefix_data(prefixes)
    m = pdata.C.shape[0]
    if y0 is None:
        y0 = simplex_warm_start(model.problem, prefixes)
    bounds = Bounds(np.zeros(m), np.ones(m))
    lc = LinearConstraint(np.ones((1, m)), [1.0], [1.0])

    def fun(y: Array) -> float:
        return -model.evaluate(y, prefixes, hessian=False).objective

    def jac(y: Array) -> Array:
        return -model.evaluate(y, prefixes, hessian=False).gradient

    res = minimize(fun, y0, method='SLSQP', jac=jac, bounds=bounds, constraints=[lc], options={'ftol': ftol, 'maxiter': maxiter, 'disp': False})
    return np.asarray(res.x, dtype=float), int(getattr(res, 'nit', 0)), bool(res.success), str(res.message), None


def solve_restricted_trust(model: ExactJointModel, prefixes: Sequence[int], y0: Optional[Array], maxiter: int, gtol: float) -> Tuple[Array, int, bool, str, Optional[float]]:
    pdata = model.build_prefix_data(prefixes)
    m = pdata.C.shape[0]
    if y0 is None:
        y0 = simplex_warm_start(model.problem, prefixes)
    bounds = Bounds(np.zeros(m), np.ones(m))
    lc = LinearConstraint(np.ones((1, m)), [1.0], [1.0])

    def fun(y: Array) -> float:
        return -model.evaluate(y, prefixes, hessian=False).objective

    def jac(y: Array) -> Array:
        return -model.evaluate(y, prefixes, hessian=False).gradient

    def hess(y: Array) -> Array:
        H = model.evaluate(y, prefixes, hessian=True).hessian
        assert H is not None
        return -H

    res = minimize(fun, y0, method='trust-constr', jac=jac, hess=hess, bounds=bounds, constraints=[lc], options={'verbose': 0, 'maxiter': maxiter, 'gtol': gtol, 'xtol': 1e-12, 'barrier_tol': 1e-12})
    return np.asarray(res.x, dtype=float), int(getattr(res, 'nit', 0)), bool(res.success), str(res.message), None


def solve_restricted_mirror(model: ExactJointModel, prefixes: Sequence[int], y0: Optional[Array], maxiter: int, tol: float, step0: float = 1.0) -> Tuple[Array, int, bool, str, Optional[float]]:
    pdata = model.build_prefix_data(prefixes)
    m = pdata.C.shape[0]
    if y0 is None:
        y = simplex_warm_start(model.problem, prefixes)
    else:
        y = np.asarray(y0, dtype=float).copy()
        y = np.maximum(y, 1e-15)
        y /= y.sum()
    eval0 = model.evaluate(y, prefixes, hessian=False)
    obj = eval0.objective
    fw_gap = float(np.max(eval0.gradient) - np.dot(y, eval0.gradient))
    nit = 0
    for nit in range(1, maxiter + 1):
        grad = model.evaluate(y, prefixes, hessian=False).gradient
        fw_gap = float(np.max(grad) - np.dot(y, grad))
        if fw_gap <= tol:
            return y, nit, True, 'FW gap below tolerance', fw_gap
        step = step0
        improved = False
        while step >= 1e-12:
            gshift = grad - np.max(grad)
            y_new = y * np.exp(step * gshift)
            y_new = np.maximum(y_new, 1e-300)
            y_new /= y_new.sum()
            obj_new = model.evaluate(y_new, prefixes, hessian=False).objective
            if obj_new >= obj + 1e-12:
                y = y_new
                obj = obj_new
                improved = True
                break
            step *= 0.5
        if not improved:
            return y, nit, False, 'Mirror ascent stalled', fw_gap
    return y, nit, False, 'Mirror ascent hit maxiter', fw_gap


def solve_restricted_clarabel(model: ExactJointModel, prefixes: Sequence[int], y0: Optional[Array] = None) -> Tuple[Array, int, bool, str, Optional[float]]:
    if not HAVE_CVXPY:
        raise RuntimeError('CVXPY/Clarabel not available in this environment.')
    pdata = model.build_prefix_data(prefixes)
    C = pdata.C
    m = C.shape[0]
    y = cp.Variable(m, nonneg=True)
    W = C.T @ y
    obj = cp.Maximize(model.state_probs @ cp.log(W))
    constraints = [cp.sum(y) == 1]
    prob = cp.Problem(obj, constraints)
    prob.solve(solver='CLARABEL', verbose=False)
    success = prob.status in ('optimal', 'optimal_inaccurate') and y.value is not None
    if not success:
        return np.full(m, np.nan), 0, False, f'Clarabel status={prob.status}', None
    yv = np.asarray(y.value, dtype=float).ravel()
    yv = np.maximum(yv, 0.0)
    yv /= yv.sum()
    return yv, 0, True, f'Clarabel status={prob.status}', None


# ---------------------------------------------------------------------------
# Structured monotone algorithm and full-space baselines
# ---------------------------------------------------------------------------

def common_lambda(eval_res: EvalResult, y: Array, tol: float) -> float:
    pos = y > tol
    if not np.any(pos):
        return float(eval_res.gradient[0])
    return float(np.mean(eval_res.gradient[pos]))


def solver_dispatch(name: str):
    name = name.lower()
    if name == 'slsqp':
        return solve_restricted_slsqp
    if name in ('trust', 'trust-constr', 'trust_constr'):
        return solve_restricted_trust
    if name in ('mirror', 'eg', 'projgrad'):
        return solve_restricted_mirror
    if name == 'clarabel':
        return solve_restricted_clarabel
    raise ValueError(f'Unknown solver: {name}')


def solve_structured(
    model: ExactJointModel,
    inner_solver: str = 'slsqp',
    tol: float = 1e-9,
    maxiter: int = 500,
    aggressive: bool = True,
) -> SolveResult:
    prefixes = [0] * model.problem.k
    y = np.array([1.0], dtype=float)
    history_len = 0
    t0 = time.perf_counter()
    nit_total = 0
    last_message = ''
    last_fw_gap: Optional[float] = None
    solver_fn = solver_dispatch(inner_solver)

    while True:
        history_len += 1
        if inner_solver == 'slsqp':
            y, nit, success, message, fw_gap = solver_fn(model, prefixes, y, maxiter, 1e-12)
        elif inner_solver in ('trust', 'trust-constr', 'trust_constr'):
            y, nit, success, message, fw_gap = solver_fn(model, prefixes, y, maxiter, 1e-9)
        elif inner_solver in ('mirror', 'eg', 'projgrad'):
            y, nit, success, message, fw_gap = solver_fn(model, prefixes, y, maxiter, tol * 0.1)
        else:
            y, nit, success, message, fw_gap = solver_fn(model, prefixes, y)
        nit_total += nit
        last_message = message
        last_fw_gap = fw_gap
        prefixes, y = compress_prefixes(model.problem, prefixes, y, tol)
        eval_res = model.evaluate(y, prefixes, hessian=False)
        lam = common_lambda(eval_res, y, tol)
        frontier = model.excluded_frontier_derivatives(eval_res.weighted_inv, prefixes)
        violations = [f - lam for f in frontier]
        expand_markets = [ell for ell, v in enumerate(violations) if v > tol]
        if not expand_markets:
            elapsed = time.perf_counter() - t0
            reserve, stakes = full_stakes_from_simplex(y, model.problem, prefixes)
            return SolveResult(
                method=f'structured-{inner_solver}',
                objective=eval_res.objective,
                reserve=reserve,
                stakes=stakes,
                prefixes=list(prefixes),
                elapsed_sec=elapsed,
                success=success,
                nit=nit_total,
                message=last_message,
                history_len=history_len,
                fw_gap=last_fw_gap,
            )
        if not aggressive:
            expand_markets = [max(expand_markets, key=lambda ell: violations[ell])]
        y = extend_warm_start(y, prefixes, expand_markets)
        for ell in expand_markets:
            prefixes[ell] += 1


def solve_full(model: ExactJointModel, inner_solver: str = 'slsqp', maxiter: int = 1000) -> SolveResult:
    prefixes = model.problem.n_list
    y0 = simplex_warm_start(model.problem, prefixes)
    solver_fn = solver_dispatch(inner_solver)
    t0 = time.perf_counter()
    if inner_solver == 'slsqp':
        y, nit, success, message, fw_gap = solver_fn(model, prefixes, y0, maxiter, 1e-12)
    elif inner_solver in ('trust', 'trust-constr', 'trust_constr'):
        y, nit, success, message, fw_gap = solver_fn(model, prefixes, y0, maxiter, 1e-9)
    elif inner_solver in ('mirror', 'eg', 'projgrad'):
        y, nit, success, message, fw_gap = solver_fn(model, prefixes, y0, maxiter, 1e-10)
    else:
        y, nit, success, message, fw_gap = solver_fn(model, prefixes, y0)
    elapsed = time.perf_counter() - t0
    eval_res = model.evaluate(y, prefixes, hessian=False)
    reserve, stakes = full_stakes_from_simplex(y, model.problem, prefixes)
    return SolveResult(
        method=f'full-{inner_solver}',
        objective=eval_res.objective,
        reserve=reserve,
        stakes=stakes,
        prefixes=list(prefixes),
        elapsed_sec=elapsed,
        success=success,
        nit=nit,
        message=message,
        fw_gap=fw_gap,
    )


# ---------------------------------------------------------------------------
# Benchmark helpers
# ---------------------------------------------------------------------------

def max_abs_solution_difference(a: SolveResult, b: SolveResult) -> float:
    errs = [abs(a.reserve - b.reserve)]
    for xa, xb in zip(a.stakes, b.stakes):
        errs.append(float(np.max(np.abs(xa - xb))))
    return max(errs)


def run_trial(
    n_list: Sequence[int],
    seed: int,
    overround: float,
    noise: float,
    solvers: Sequence[str],
    max_states: int,
    maxiter: int,
    aggressive: bool,
) -> Tuple[Problem, List[SolveResult], List[TrialRecord]]:
    rng = np.random.default_rng(seed)
    problem = random_problem(n_list, overround=overround, noise=noise, rng=rng)
    model = ExactJointModel(problem, max_states=max_states)
    results: List[SolveResult] = []

    for name in solvers:
        name = name.lower()
        try:
            if name.startswith('structured-'):
                inner = name.split('-', 1)[1]
                res = solve_structured(model, inner_solver=inner, maxiter=maxiter, aggressive=aggressive)
            elif name.startswith('full-'):
                inner = name.split('-', 1)[1]
                res = solve_full(model, inner_solver=inner, maxiter=maxiter)
            else:
                raise ValueError(f'Unknown method name: {name}')
        except Exception as exc:
            res = SolveResult(
                method=name,
                objective=float('-inf'),
                reserve=float('nan'),
                stakes=[np.full(len(p), np.nan) for p in problem.probs],
                prefixes=[0] * problem.k,
                elapsed_sec=float('nan'),
                success=False,
                nit=0,
                message=f'Exception: {exc}',
            )
        results.append(res)

    # Choose best successful finite result by objective.
    good = [r for r in results if r.success and np.isfinite(r.objective)]
    best = max(good, key=lambda r: r.objective) if good else results[0]

    records: List[TrialRecord] = []
    for r in results:
        records.append(
            TrialRecord(
                case='x'.join(str(n) for n in n_list),
                trial=-1,
                seed=seed,
                states=model.nstates,
                total_outcomes=sum(n_list),
                method=r.method,
                elapsed_sec=r.elapsed_sec,
                objective=r.objective,
                reserve=r.reserve,
                prefixes=r.prefixes,
                success=r.success,
                nit=r.nit,
                history_len=r.history_len,
                fw_gap=r.fw_gap,
                objective_gap_vs_best=abs(r.objective - best.objective) if np.isfinite(r.objective) and np.isfinite(best.objective) else float('nan'),
                max_solution_diff_vs_best=max_abs_solution_difference(r, best) if r.success and best.success else float('nan'),
            )
        )
    return problem, results, records


def to_jsonable(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.floating,)):
        return float(obj)
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, dict):
        return {str(k): to_jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [to_jsonable(v) for v in obj]
    return obj


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_cases(case_strings: Sequence[str]) -> List[List[int]]:
    out: List[List[int]] = []
    for s in case_strings:
        out.append([int(x) for x in s.lower().replace('x', ',').split(',') if x.strip()])
    return out


def summarize(records: List[TrialRecord]) -> Dict[str, object]:
    methods = sorted(set(r.method for r in records))
    summary: Dict[str, object] = {'methods': methods, 'count': len(records), 'by_method': {}}
    for m in methods:
        rows = [r for r in records if r.method == m]
        finite_times = [r.elapsed_sec for r in rows if np.isfinite(r.elapsed_sec)]
        finite_gaps = [r.objective_gap_vs_best for r in rows if np.isfinite(r.objective_gap_vs_best)]
        finite_diffs = [r.max_solution_diff_vs_best for r in rows if np.isfinite(r.max_solution_diff_vs_best)]
        summary['by_method'][m] = {
            'mean_time_sec': float(np.mean(finite_times)) if finite_times else None,
            'median_time_sec': float(np.median(finite_times)) if finite_times else None,
            'mean_objective_gap': float(np.mean(finite_gaps)) if finite_gaps else None,
            'max_objective_gap': float(np.max(finite_gaps)) if finite_gaps else None,
            'mean_max_solution_diff': float(np.mean(finite_diffs)) if finite_diffs else None,
            'max_max_solution_diff': float(np.max(finite_diffs)) if finite_diffs else None,
            'successes': int(sum(1 for r in rows if r.success)),
            'total': len(rows),
        }
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description='Optimized exact benchmark for simultaneous independent multinomial Kelly betting.')
    ap.add_argument('--cases', nargs='*', default=['6x6', '10x10', '5x5x5'], help='Cases like 6x6 or 5x5x5')
    ap.add_argument('--trials', type=int, default=3)
    ap.add_argument('--seed', type=int, default=12345)
    ap.add_argument('--overround', type=float, default=1.08)
    ap.add_argument('--noise', type=float, default=0.20)
    ap.add_argument('--solvers', nargs='*', default=['structured-slsqp', 'structured-trust', 'structured-mirror', 'full-slsqp', 'full-trust', 'full-mirror', 'full-clarabel'])
    ap.add_argument('--max-states', type=int, default=200000)
    ap.add_argument('--maxiter', type=int, default=500)
    ap.add_argument('--aggressive', action='store_true', help='Expand all positive frontier markets at once')
    ap.add_argument('--json-out', type=Path, default=Path('simultaneous_kelly_optimized_benchmark.json'))
    ap.add_argument('--csv-out', type=Path, default=Path('simultaneous_kelly_optimized_benchmark.csv'))
    args = ap.parse_args()

    cases = parse_cases(args.cases)
    all_records: List[TrialRecord] = []
    details: List[Dict[str, object]] = []

    trial_id = 0
    for case in cases:
        for t in range(args.trials):
            seed = args.seed + trial_id
            _, results, records = run_trial(
                case,
                seed=seed,
                overround=args.overround,
                noise=args.noise,
                solvers=args.solvers,
                max_states=args.max_states,
                maxiter=args.maxiter,
                aggressive=args.aggressive,
            )
            for r in records:
                r.trial = t
            all_records.extend(records)
            details.append({
                'case': 'x'.join(str(n) for n in case),
                'trial': t,
                'seed': seed,
                'results': [asdict(res) for res in results],
            })
            trial_id += 1

    summary = summarize(all_records)
    payload = {
        'settings': {
            'cases': cases,
            'trials': args.trials,
            'seed0': args.seed,
            'overround': args.overround,
            'noise': args.noise,
            'solvers': args.solvers,
            'max_states': args.max_states,
            'maxiter': args.maxiter,
            'aggressive': args.aggressive,
            'have_cvxpy': HAVE_CVXPY,
        },
        'summary': summary,
        'records': [asdict(r) for r in all_records],
        'details': details,
    }

    args.json_out.write_text(json.dumps(to_jsonable(payload), indent=2))
    with args.csv_out.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(asdict(all_records[0]).keys()) if all_records else [])
        if all_records:
            writer.writeheader()
            for r in all_records:
                writer.writerow(asdict(r))

    print(json.dumps(summary, indent=2))
    print(f'JSON written to {args.json_out}')
    print(f'CSV written to {args.csv_out}')
    if not HAVE_CVXPY:
        print('Note: CVXPY/Clarabel not available in this environment; Clarabel runs were skipped.')


if __name__ == '__main__':
    main()
