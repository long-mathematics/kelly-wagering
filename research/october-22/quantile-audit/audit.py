"""Numerical cross-checks for the quantile-Kelly audit.

These are floating-point checks, not interval-arithmetic certificates.  Small
ternary instances are checked against every probability-cover subset, using
independent convex minimizations and their primal-dual gaps.
Run: python audit.py
Requires: numpy, scipy.
"""
from __future__ import annotations
import json
from fractions import Fraction
from itertools import combinations
from math import factorial
from pathlib import Path
import numpy as np
from scipy.optimize import minimize, brentq
from scipy.special import xlogy, logsumexp
from scipy.stats import binom


def counts(n: int, m: int) -> np.ndarray:
    def rec(t: int, d: int):
        if d == 1:
            yield (t,)
        else:
            for i in range(t + 1):
                for suffix in rec(t - i, d - 1):
                    yield (i,) + suffix
    return np.asarray(list(rec(n, m)), dtype=int)


def masses(K: np.ndarray, p: list[Fraction]) -> list[Fraction]:
    n = int(K[0].sum())
    result = []
    for k in K:
        w = Fraction(factorial(n), 1)
        for ki, pi in zip(k, p):
            w *= pi ** int(ki) / factorial(int(ki))
        result.append(w)
    assert sum(result) == 1
    return result


def divergence(r: np.ndarray, q: np.ndarray) -> float:
    return float(np.sum(xlogy(r, r / q)))


def type_scores(K: np.ndarray, r: np.ndarray, q: np.ndarray) -> np.ndarray:
    positive = r > 0
    result = np.full(len(K), -np.inf)
    allowed = np.all(K[:, ~positive] == 0, axis=1)
    result[allowed] = K[allowed][:, positive] @ np.log(r[positive] / q[positive])
    return result


def log_quantile(K, probs, r, q, alpha: Fraction) -> float:
    scores = type_scores(K, r, q)
    running = Fraction(0)
    for idx in np.argsort(-scores):
        running += probs[int(idx)]
        if running >= alpha:
            return float(scores[idx])
    raise AssertionError('Probability mass did not reach alpha.')


def segment_projection(a: np.ndarray, b: np.ndarray, q: np.ndarray) -> np.ndarray:
    d = b - a
    if np.all(d == 0):
        return a.copy()
    idx = d != 0
    def derivative(t: float) -> float:
        r = a + t*d
        if np.any((r == 0) & (d > 0)):
            return -np.inf
        if np.any((r == 0) & (d < 0)):
            return np.inf
        return float(np.dot(d[idx], np.log(r[idx] / q[idx])))
    if derivative(0.0) >= 0:
        return a.copy()
    if derivative(1.0) <= 0:
        return b.copy()
    t = brentq(derivative, 0.0, 1.0, xtol=1e-14, rtol=1e-14)
    return a + t*d


def ternary_candidates(K: np.ndarray, q: np.ndarray) -> list[np.ndarray]:
    A = K / K[0].sum()
    cand = [a.copy() for a in A]
    cand += [segment_projection(a, b, q) for a, b in combinations(A, 2)]
    for mask in range(1, 8):
        r = np.zeros(3)
        I = [i for i in range(3) if mask & (1 << i)]
        r[I] = q[I] / q[I].sum()
        cand.append(r)
    return cand


def cover_projection(A: np.ndarray, q: np.ndarray) -> tuple[float, float]:
    """Returns a feasible robust lower bound and a KL upper bound.

    For r in conv(A), upper=D(r||q), lower=min_a a.log(r/q).
    Their difference is a valid mathematical gap; here it is evaluated in floats.
    """
    I = np.any(A > 0, axis=0)
    B, qq = A[:, I], q[I]
    if len(A) == 1:
        v = divergence(B[0], qq)
        return v, v
    def obj(lam):
        return divergence(lam @ B, qq)
    def jac(lam):
        r = np.maximum(lam @ B, 1e-300)
        return B @ (np.log(r / qq) + 1)
    best = None
    for attempt in range(3):
        x0 = np.full(len(A), 1.0 / len(A)) if attempt == 0 else best.x
        sol = minimize(obj, x0, jac=jac, method='SLSQP',
                       bounds=[(0., 1.)]*len(A),
                       constraints={'type': 'eq', 'fun': lambda x: x.sum()-1,
                                    'jac': lambda x: np.ones_like(x)},
                       options={'ftol': 1e-14, 'maxiter': 1500})
        lam = np.maximum(sol.x, 0); lam /= lam.sum()
        r = lam @ B
        upper = divergence(r, qq)
        if np.all(r > 0):
            lower = float(np.min(B @ np.log(r / qq)))
            if upper-lower < 2e-6:
                return lower, upper
        best = sol
    raise RuntimeError(f'Failed to get a small projection gap for {A.tolist()}: {sol.message}')


def check_instance(p, q, alpha, n=2):
    K = counts(n, 3)
    probs = masses(K, p)
    cand = ternary_candidates(K, q)
    values = [log_quantile(K, probs, r, q, alpha)/n for r in cand]
    idx = int(np.argmax(values))
    # Universal frontier formula: each candidate is tested only at its own
    # entropy threshold. The tolerance is solely for floating-point tie handling.
    entropy_feasible = []
    for r in cand:
        d = divergence(r, q)
        scores = type_scores(K, r, q)
        cover_mass = sum((probs[j] for j in range(len(K))
                          if scores[j] >= n*d - 1e-11), Fraction(0))
        if cover_mass >= alpha:
            entropy_feasible.append(d)
    frontier_value = max(entropy_feasible)
    assert abs(frontier_value-values[idx]) < 2e-9
    exhaustive_lo, exhaustive_hi = -np.inf, -np.inf
    worst_gap, eligible = 0., 0
    for mask in range(1, 1 << len(K)):
        J = [j for j in range(len(K)) if mask & (1 << j)]
        if sum((probs[j] for j in J), Fraction(0)) < alpha:
            continue
        eligible += 1
        lo, hi = cover_projection(K[J]/n, q)
        exhaustive_lo, exhaustive_hi = max(exhaustive_lo, lo), max(exhaustive_hi, hi)
        worst_gap = max(worst_gap, hi-lo)
    result = {'p': [str(x) for x in p], 'q': q.tolist(), 'alpha': str(alpha),
              'candidate_value': values[idx], 'frontier_value': frontier_value, 'cover_lower': exhaustive_lo,
              'cover_upper': exhaustive_hi, 'max_projection_gap': worst_gap,
              'r': cand[idx].tolist(), 'W': (cand[idx]/q).tolist(),
              'quantile': float(np.exp(n*values[idx])), 'eligible_covers': eligible,
              'candidate_count_before_deduplication': len(cand)}
    assert exhaustive_lo - 2e-7 <= values[idx] <= exhaustive_hi + 2e-7
    assert abs(values[idx]-exhaustive_hi) < 2e-7
    return result


def main():
    rng = np.random.default_rng(20261022)
    cases = [([Fraction(1,5), Fraction(1,5), Fraction(3,5)],
              np.array([.4,.4,.2]), Fraction(7,10))]
    for _ in range(11):
        a = rng.integers(1,10,3)
        b = rng.integers(1,10,3)
        cases.append(([Fraction(int(x),int(a.sum())) for x in a],
                      b/b.sum(), Fraction(int(rng.integers(1,10)),10)))
    results = [check_instance(*case) for case in cases]
    # Exact parity formula in the nondegenerate binary example p=(1/2,1/2), q=(1/3,2/3).
    parity = []
    p = [Fraction(1,2), Fraction(1,2)]; q = np.array([1/3,2/3])
    L = divergence(np.array([.5,.5]),q)
    for n in (20,21,100,101,500,501):
        r = np.array([.5,.5]) if n % 2 == 0 else np.array([(n+1)/(2*n),(n-1)/(2*n)])
        K = counts(n,2); probs = masses(K,p)
        G = log_quantile(K,probs,r,q,Fraction(1,2))/n
        if n % 2:
            log_cost = binom.logsf(n//2, n, 1/3)
        else:
            log_cost = logsumexp([binom.logsf(n//2,n,1/3),
                                   np.log(.5)+binom.logpmf(n//2,n,1/3)])
        parity.append({'n':n,'n_times_value_correction':float(n*(G-L)),
                       'r':r.tolist(),
                       'adaptive_static_ratio_over_sqrt_n':float(np.exp(-log_cost-n*G)/np.sqrt(n))})
    report = {'description':'Floating-point cross-checks; not interval-certified.',
              'instances':results,'binary_parity':parity,
              'max_candidate_upper_difference':max(abs(r['candidate_value']-r['cover_upper']) for r in results),
              'max_projection_gap':max(r['max_projection_gap'] for r in results)}
    Path(__file__).with_name('results.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
