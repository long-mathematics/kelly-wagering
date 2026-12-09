"""Reproducible checks for the Kelly convergence audit, 22 October 2026.

Exact-rational checks test identities, not the logarithmic convergence proof.
High-precision inequalities and SLSQP chains are numerical diagnostics only;
SLSQP is not an interval-certified restricted solver. No performance benchmark
or general production solver is claimed.

Run: python kelly_convergence_audit_checks.py
Requires numpy, scipy, mpmath; writes kelly_convergence_audit_results.json.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import math
import numpy as np
import scipy
from scipy.optimize import minimize
import mpmath as mp

mp.mp.dps = 70
SEED = 22102026


def dot(a, b):
    return sum((u * v for u, v in zip(a, b)), F(0))


def mpf(x):
    return mp.mpf(x.numerator) / x.denominator if isinstance(x, F) else mp.mpf(float(x))


def exact_checks():
    # Cash and one attractive outcome ticket, from the previous audit example.
    p = [F(4, 5), F(1, 5)]
    a = [F(5, 3), F(0)]
    W = [F(1), F(1)]
    r = [a[i] / W[i] for i in range(2)]
    g = dot(p, r) - 1
    V = dot(p, [(v - 1) ** 2 for v in r])
    gamma = g / (V + g)
    bound = g * g / (2 * (V + g))
    assert (g, V, gamma, bound) == (F(1, 3), F(5, 9), F(3, 8), F(1, 16))
    # Exact expected-score and shadow identities at the known optimum.
    Wstar = [F(4, 3), F(1, 2)]
    shadow = [p[i] / Wstar[i] for i in range(2)]
    columns = [[F(1), F(1)], a, [F(0), F(5, 3)], [F(4, 5), F(7, 10)]]
    beta = [dot(shadow, col) for col in columns]
    assert beta == [F(1), F(1), F(2, 3), F(19, 25)]
    assert sum(shadow) == 1
    # Artificially split one outcome into 100 identical payoff-profile states.
    pp = [p[0] / 100] * 100 + [p[1]]
    rr = [r[0]] * 100 + [r[1]]
    assert dot(pp, rr) - 1 == g
    assert dot(pp, [(v - 1) ** 2 for v in rr]) == V
    # Nonunique optimal allocations: duplicate attractive risky securities.
    pd = [F(3, 4), F(1, 4)]
    sd = [F(1, 2), F(1, 2)]
    ad = [[F(1), F(1)], [F(2), F(0)], [F(2), F(0)]]
    xd = [F(1, 2), F(1, 4), F(1, 4)]
    wd = [sum(xd[j] * ad[j][i] for j in range(3)) for i in range(2)]
    assert wd == [F(3, 2), F(1, 2)]
    assert [pd[i] / wd[i] for i in range(2)] == sd
    assert [dot(sd, c) for c in ad] == [F(1)] * 3
    # Probability-weighted negative log is not standard self-concordant.
    weight = F(1, 4)
    assert (2 * weight) ** 2 > 4 * weight ** 3
    old = None
    path = Path(__file__).with_name('kelly_cash_floor_reference.py')
    if path.exists():
        spec = importlib.util.spec_from_file_location('old_kelly_reference', path)
        mod = importlib.util.module_from_spec(spec)
        import sys
        sys.modules[spec.name] = mod
        spec.loader.exec_module(mod)
        old = mod._self_test()
    return {'relative_step': {'g': str(g), 'V': str(V), 'step': str(gamma),
                              'guaranteed_gain': str(bound)},
            'optimal_shadow_scores': [str(v) for v in beta],
            'state_splitting_invariance': True,
            'duplicate_security_optimum': True,
            'weighted_log_not_standard_self_concordant': True,
            'earlier_reference_tests': old}


def scalar_diagnostics(rng, count=2000):
    smallest_slack = mp.inf
    for _ in range(count):
        t = mp.mpf(str(float(rng.uniform(.00001, .99999))))
        r = mp.mpf(str(float(10 ** rng.uniform(-7, 7))))
        q = r - 1
        slack = mp.log1p(t * q) - (t * q - t * t * q * q / (2 * (1 - t)))
        if slack < -mp.mpf('1e-60'):
            raise AssertionError('Scalar relative-curvature inequality failed')
        smallest_slack = min(smallest_slack, slack)
    return {'cases': count, 'minimum_slack': str(smallest_slack)}


def make_market(rng, n, k, m, zero_cash=False, duplicate=False):
    # Construct an exact known optimal shadow and allocation in rational data.
    raw_s = [F(int(v)) for v in rng.integers(1, 15, size=n)]
    total = sum(raw_s)
    mass = F(4, 5) if zero_cash else F(1)
    s = [mass * u / total for u in raw_s]
    cols = [[F(1)] * n]
    support = [] if zero_cash else [0]
    while len(support) < k:
        raw = [F(int(v)) for v in rng.integers(0, 16, size=n)]
        if not any(raw):
            continue
        norm = dot(s, raw)
        cols.append([v / norm for v in raw])
        support.append(len(cols) - 1)
    while len(cols) < m:
        raw = [F(int(v)) for v in rng.integers(0, 16, size=n)]
        if not any(raw):
            continue
        beta = F(int(rng.integers(2, 10)), 10)
        norm = dot(s, raw)
        cols.append([beta * v / norm for v in raw])
    if duplicate:
        cols.append(list(cols[support[-1]]))
    weights = [F(int(v)) for v in rng.integers(1, 10, size=k)]
    weights = [v / sum(weights) for v in weights]
    Wstar = [sum(weights[t] * cols[j][i] for t, j in enumerate(support)) for i in range(n)]
    if min(Wstar) == 0:
        return make_market(rng, n, k, m, zero_cash, duplicate)
    p = [s[i] * Wstar[i] for i in range(n)]
    assert sum(p) == 1
    beta = [dot(s, c) for c in cols]
    assert all(v <= 1 for v in beta)
    return np.array([float(v) for v in p]), np.array([[float(v) for v in c] for c in cols]).T, np.array([float(v) for v in Wstar]), support, np.array([float(v) for v in weights]), np.array([float(v) for v in beta])


def correction(p, A, T, start):
    AT = A[:, T]
    def fun(z):
        W = AT @ z
        if np.any(W <= 0):
            return 1e100
        return -p @ np.log(W)
    def jac(z):
        W = AT @ z
        return -(AT.T @ (p / np.maximum(W, 1e-100)))
    result = minimize(fun, start, jac=jac, method='SLSQP',
        bounds=[(0., 1.)] * len(T),
        constraints={'type': 'eq', 'fun': lambda z: np.sum(z) - 1,
                     'jac': lambda z: np.ones_like(z)},
        options={'ftol': 2e-13, 'maxiter': 1000})
    z = np.maximum(result.x, 0.)
    z /= np.sum(z)
    W = AT @ z
    scores = A.T @ (p / W)
    if max(scores[T]) > 1 + 3e-6:
        raise ArithmeticError('Numerical restricted correction not accurate enough')
    return z, W, scores


def chain_diagnostics(rng, count=60):
    checked = 0
    corrections = 0
    skipped = 0
    max_increase_residual = 0.
    max_gap2_residual = 0.
    degenerate = 0
    zero_cash = 0
    for case in range(count):
        dup = (case % 5 == 0)
        zcash = (case % 3 == 0)
        p, A, Wstar, S, alpha, beta = make_market(rng, 6, 3, 9, zcash, dup)
        B = max(1., np.max(A))
        K = B * B / np.min(p)
        Gstar = p @ np.log(Wstar)
        kappa = None
        if not dup:
            # Orthonormal basis for zero-sum active allocation directions.
            _, _, VT = np.linalg.svd(np.ones((1, len(S))), full_matrices=True)
            U = VT[1:].T
            sigma = np.linalg.svd(np.sqrt(p)[:, None] * (A[:, S] @ U), compute_uv=False)[-1]
            Delta = min(1 - beta[j] for j in range(A.shape[1]) if j not in S)
            J = np.sqrt(np.sum(p / (Wstar * Wstar)))
            D = max(np.linalg.norm(np.sqrt(p) * (A[:, j] - Wstar)) for j in range(A.shape[1]) if j not in S)
            kappa = np.sqrt(len(S)) / sigma + (np.sqrt(len(S)) * D / sigma + 2) * J / Delta
        T = [0]
        z = np.array([1.])
        try:
            for iteration in range(A.shape[1]):
                z, W, scores = correction(p, A, T, z)
                corrections += 1
                if np.min(W - p) < -3e-6:
                    raise AssertionError('Restricted cash wealth bound failed')
                h = max(0., Gstar - p @ np.log(W))
                g = np.max(scores) - 1
                if g <= 5e-6:
                    break
                j = int(np.argmax(scores))
                if j in T:
                    raise ArithmeticError('Numerical KKT residual prevents new column')
                r = A[:, j] / W
                V = p @ (r - 1) ** 2
                Q = V + g
                step = g / Q
                gain_bound = g * g / (2 * Q)
                gain = p @ np.log1p(step * (r - 1))
                if gain + 2e-10 < gain_bound:
                    raise AssertionError('Relative step lower bound failed')
                if Q > K * (1 + 1e-5):
                    raise AssertionError('Polynomial uniform moment bound failed')
                if g * g > 2 * K * h + 1e-8:
                    raise AssertionError('Certificate from regret bound failed')
                if kappa is not None and h > 1e-9:
                    gap2_resid = 8 * h / (kappa * kappa * B * B) - g * g
                    max_gap2_residual = max(max_gap2_residual, gap2_resid)
                    if gap2_resid > 1e-8:
                        raise AssertionError('Hoffman-derived squared-gap bound failed')
                old_h = h
                T.append(j)
                z = np.r_[(1 - step) * z, step]
                z, Wnew, _ = correction(p, A, T, z)
                new_h = max(0., Gstar - p @ np.log(Wnew))
                residual = new_h - (old_h - gain_bound)
                max_increase_residual = max(max_increase_residual, residual)
                if residual > 2e-7:
                    raise AssertionError('Full-correction improvement diagnostic failed')
                checked += 1
            degenerate += int(dup)
            zero_cash += int(zcash)
        except ArithmeticError:
            skipped += 1
    return {'constructed_markets': count, 'completed_chains': count - skipped,
            'numerically_unresolved_chains': skipped,
            'checked_column_additions': checked, 'restricted_corrections': corrections,
            'duplicate_security_chains': degenerate, 'zero_optimal_cash_chains': zero_cash,
            'max_positive_progress_residual': max_increase_residual,
            'max_positive_squared_gap_residual': max_gap2_residual,
            'status': 'Floating-point diagnostics, not interval certificates.'}


def main():
    rng = np.random.default_rng(SEED)
    result = {'seed': SEED, 'numpy': np.__version__, 'scipy': scipy.__version__,
              'mpmath_decimal_digits': mp.mp.dps, 'exact_checks': exact_checks(),
              'scalar_inequality_diagnostics': scalar_diagnostics(rng),
              'fully_corrective_diagnostics': chain_diagnostics(rng)}
    out = Path(__file__).with_name('kelly_convergence_audit_results.json')
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
