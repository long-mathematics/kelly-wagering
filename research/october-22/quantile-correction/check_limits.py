#!/usr/bin/env python3
"""Floating-point diagnostics for the quantile-Kelly optimizer correction.

Dependencies: Python 3.10+, NumPy, SciPy. This is not an interval certificate.
Run: python check_limits.py --output diagnostics.json
Use --large to add larger direct finite-horizon checks.

The probability computations use a binomial mixture, not Monte Carlo.
The scalar phase maximization uses a grid plus local refinement; uniqueness
and global numerical certification are not asserted by this implementation.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
from typing import NamedTuple
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ndtr, logsumexp
from scipy.stats import binom, norm


class Rows(NamedTuple):
    n2: np.ndarray
    weights: np.ndarray
    remaining: np.ndarray
    conditional_p1: float


def layer_sum(y: float, tau: float, span: float) -> float:
    """Paired normal-tail series for H_{span,tau}(y).

    Pairing j and -j avoids subtracting a long run of numbers close to one.
    Terms beyond the chosen cutoff are below normal-tail roundoff in the
    examples considered here; this truncation is not interval-certified.
    """
    if tau <= 0 or span <= 0:
        raise ValueError("tau and span must be positive")
    cutoff = max(12, math.ceil((abs(y) + 12 * tau) / span) + 3)
    j = np.arange(1, cutoff + 1, dtype=float)
    return float(ndtr(-y / tau) + np.sum(
        ndtr(-(y + span * j) / tau) - ndtr((y - span * j) / tau)))


def layer_response(theta: float, tau: float, span: float) -> float:
    if not 0 < theta < 1:
        raise ValueError("An interior phase 0 < theta < 1 is required")
    if tau < 0 or span <= 0:
        raise ValueError("tau must be nonnegative and span positive")
    if tau == 0:
        return 0.0
    return float(brentq(lambda y: layer_sum(y, tau, span) - theta,
                        -span / 2, span / 2, xtol=2e-14))


def phase_maximum(theta: float, span: float) -> dict[str, float]:
    """Numerical maximization of Y(theta,tau) - tau**2/2.

    The theorem supplies a compact search interval: positive maximizers
    must lie below sqrt(span). For theta >= 1/2 the answer is analytic.
    """
    if not 0 < theta < 1 or span <= 0:
        raise ValueError("Invalid phase or span")
    if theta >= 0.5:
        return {"theta": theta, "tau": 0.0, "gain": 0.0, "ratio": 1.0}
    upper = math.sqrt(span)
    grid = np.unique(np.concatenate((
        np.array([0.0]), np.linspace(1e-7, upper, 181),
        np.geomspace(1e-8, upper, 61))))
    def gain(t: float) -> float:
        return layer_response(theta, t, span) - t * t / 2
    values = np.array([gain(float(t)) for t in grid])
    best = int(np.argmax(values))
    tau, value = float(grid[best]), float(values[best])
    for i in range(1, len(grid) - 1):
        if values[i] >= values[i - 1] and values[i] >= values[i + 1]:
            fit = minimize_scalar(lambda t: -gain(float(t)),
                                  bounds=(float(grid[i - 1]), float(grid[i + 1])),
                                  method="bounded", options={"xatol": 2e-12})
            if -fit.fun > value:
                tau, value = float(fit.x), float(-fit.fun)
    return {"theta": theta, "tau": tau, "gain": value,
            "ratio": math.exp(value)}


def row_data(n: int, p: np.ndarray) -> Rows:
    if n < 1 or p.shape != (3,) or np.any(p <= 0) or not np.isclose(p.sum(), 1):
        raise ValueError("Need n>=1 and three positive probabilities summing to 1")
    n2 = np.arange(n + 1)
    return Rows(n2, binom.pmf(n2, n, p[1]), n - n2,
                float(p[0] / (p[0] + p[2])))


def score_tail(u: np.ndarray, target: float, rows: Rows) -> float:
    """P(sum_i N_i*u_i >= target) by conditioning on N2.

    For nearly integral row thresholds, a small tolerance counteracts floating
    division error. It is one reason this routine is diagnostic, not exact.
    """
    a = float(u[0] - u[2])
    base = rows.n2 * u[1] + rows.remaining * u[2]
    if abs(a) < 1e-15:
        return float(rows.weights @ (base >= target))
    boundary = (target - base) / a
    if a > 0:
        cutoff = np.ceil(boundary - 1e-12)
        probs = binom.sf(cutoff - 1, rows.remaining, rows.conditional_p1)
    else:
        cutoff = np.floor(boundary + 1e-12)
        probs = binom.cdf(cutoff, rows.remaining, rows.conditional_p1)
    return float(rows.weights @ probs)


def score_quantile(n: int, u: np.ndarray, alpha: float, rows: Rows) -> float:
    if not 0 < alpha < 1:
        raise ValueError("alpha must be in (0,1)")
    lo, hi = n * float(min(u)) - 1, n * float(max(u)) + 1
    for _ in range(58):
        mid = (lo + hi) / 2
        if score_tail(u, mid, rows) >= alpha:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def median_phase(n: int) -> tuple[int, float, Rows]:
    p = np.array([0.5, 0.25, 0.25])
    rows = row_data(n, p)
    kscore = np.array([1.0, 0.0, -1.0])
    # Integer bisection avoids assuming a finite-n median-location formula.
    lo, hi = -n, n + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if score_tail(kscore, float(mid), rows) >= 0.5:
            lo = mid
        else:
            hi = mid
    tail_above = score_tail(kscore, float(lo + 1), rows)
    mass = score_tail(kscore, float(lo), rows) - tail_above
    if mass <= 0:
        raise ArithmeticError("Numerically unresolved central atom")
    theta = (0.5 - tail_above) / mass
    return lo, theta, rows


def median_perturbation(n: int, tau: float) -> dict:
    p = np.array([0.5, 0.25, 0.25])
    q = np.array([0.25, 0.25, 0.5])
    c = np.log(p / q)
    direction = np.array([1.0, -4.0, 2.0]) / math.sqrt(11 / 2)
    k, theta, rows = median_phase(n)
    base = math.log(2) * k
    gains = []
    for sign in (1, -1):
        x = sign * tau * direction / math.sqrt(n)
        logw = c + x - logsumexp(np.log(p) + x)
        gains.append(score_quantile(n, logw, 0.5, rows) - base)
    return {"n": n, "median_count": k, "theta": theta,
            "gain_plus": gains[0], "gain_minus": gains[1]}


def nonlattice_check(n: int) -> dict:
    p = np.full(3, 1/3)
    q = np.array([1/6, 1/3, 1/2])
    c = np.log(p / q)
    ell = c - p @ c
    sigma = math.sqrt(p @ (ell * ell))
    z = float(norm.isf(0.2))
    h = z * ell / sigma
    v = np.cross(p, p * ell)
    v /= math.sqrt(p @ (v * v))
    rows = row_data(n, p)
    base = score_quantile(n, c, 0.2, rows)
    gains = []
    for param in (h, h + 0.3 * v):
        x = param / math.sqrt(n)
        logw = c + x - logsumexp(np.log(p) + x)
        gains.append(score_quantile(n, logw, 0.2, rows) - base)
    return {"n": n, "radial_gain": gains[0], "transverse_gain": gains[1],
            "predicted_radial": z*z/2, "predicted_transverse": z*z/2-0.3**2/2}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--large", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("diagnostics.json"))
    args = parser.parse_args()
    span = math.log(2)
    scalar = [phase_maximum(theta, span)
              for theta in (19/44, 2/11, 41/44, 15/22)]
    phases = [{"n": n, "median_count": median_phase(n)[0],
               "theta": median_phase(n)[1]} for n in range(1000, 1004)]
    horizons = [400, 1000, 4000]
    if args.large:
        horizons += [10000, 40000]
    direct = [median_perturbation(n, scalar[0]["tau"]) for n in horizons]
    direct += [median_perturbation(n, scalar[1]["tau"])
               for n in ([401, 1001, 10001] if args.large else [401, 1001])]
    nonlattice = [nonlattice_check(n) for n in ([100, 1000, 10000, 100000]
                                              if args.large else [100, 1000])]
    out = {"status": "Floating-point corroboration, not exact/interval certification",
           "scalar_phase_problem": scalar, "median_phases": phases,
           "direct_lattice_checks": direct, "nonlattice_checks": nonlattice}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
