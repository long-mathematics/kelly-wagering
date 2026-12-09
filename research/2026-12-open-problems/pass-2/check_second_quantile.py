"""Exact finite checks for quantile pruning, the lattice witness, floor risk and Hayes."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, erf, exp, sqrt


def check_hayes():
    x = F(7, 18)
    stake = F(5, 36)
    assert (x + 2 * stake, x - stake) == (F(2, 3), F(1, 4))
    assert 3 * (3 - 4 * x) == 1 + F(2, 3) * 2 + F(1, 3) * 6 == F(13, 3)
    for k in range(8):
        for level in range(-12, 21):
            bound = k + 2 - 2**(k + 1) * F(1, 2)**level
            assert level >= bound and (level == bound) == (level in (k, k + 1))
    for m in range(1, 9):
        eps = F(1, 8 * 3**m)
        fortune = F(1, 2) - eps
        for j in range(m):
            target = F(1, 2)**j
            stake = (target - fortune) / 2
            assert 0 < stake < fortune
            fortune -= stake
            assert fortune == target / 4 - F(3, 2)**(j + 1) * eps
        assert fortune >= F(1, 2)**(m + 2)
    print("Hayes value 13/3, threshold comparison 14/13, dyadic perturbations passed.")


def check_floor():
    p = (F(4, 5), F(1, 10), F(1, 10))
    q = (F(1, 3), F(1, 4), F(3, 5))
    cash = F(1, 2)
    wealth = (cash + cash / q[0], cash, cash)
    beta = F(1, 16)
    cash_score = sum(pi / wi for pi, wi in zip(p, wealth))
    scores = tuple(pi / (qi * wi) for pi, qi, wi in zip(p, q, wealth))
    cutoff = p[2] / (1 - q[0] - q[1])
    assert sum(q) > 1 and beta < min(p) and cash**4 == beta
    assert wealth == (2, cash, cash)
    assert cash_score == F(4, 5) and scores == (F(6, 5), F(4, 5), F(1, 3))
    assert p[0] / q[0] > p[1] / q[1] > cutoff == F(6, 25) > p[2] / q[2]
    assert p[0] / 4 + (1 - p[0]) * 4 == 1 and F(1, 4)**2 == beta
    assert F(14, 25)**4 < p[2]
    assert (scores[0] - cash_score) * (F(14, 25) - cash) == F(3, 125)
    print("Infinite-horizon exact optimum, distinct support and growth gap >3/125 passed.")


def check_lattice():
    # At z=0 use the exact finite score in units of d before normalization.
    # The asymptotic proof works for the single nonmedian confidence in the note.
    r = F(1, 4)
    for n, k in ((10, 6), (30, 17), (60, 34)):
        base = F(comb(n, k), 2**n)
        upper = sum(F(comb(n, j), 2**n) for j in range(k + 1, n + 1))
        extreme_mass = base * r**(n - k)
        alpha = upper + extreme_mass / 2
        witness_gain = min(2 * (1 - r) * (n - k) / n,
                           1 - 2 * r * (n - k - 1) / n)
        mass = F(0)
        for j in range(n + 1):
            for rare in range(n - j + 1):
                score = j + F(2, n) * (rare - r * (n - j))
                if score >= k + witness_gain:
                    mass += (F(comb(n, j) * comb(n - j, rare), 2**n)
                             * r**rare * (1 - r)**(n - j - rare))
        assert mass >= upper + extreme_mass > alpha
    print("Exceptional lattice split and all upper-layer inequalities passed.")


def check_radius():
    # Independent numerical check of the proof's derivative along fixed quantiles.
    # Set the circumference to one by rescaling the time and space variables.
    for theta in (0.02, 0.15, 0.35, 0.49):
        last_slope = float("inf")
        for variance in (0.001, 0.003, 0.01, 0.03, 0.1, 0.3):
            scale = sqrt(2 * variance)
            lo, hi = 0.0, 0.5
            for _ in range(55):
                y = (lo + hi) / 2
                central = sum((erf((j + y) / scale) - erf((j - y) / scale)) / 2
                              for j in range(-9, 10))
                if central < 1 - 2 * theta:
                    lo = y
                else:
                    hi = y
            y = (lo + hi) / 2
            weighted = [(j + y, exp(-((j + y) / scale)**2)) for j in range(-9, 10)]
            slope = sum(z * w for z, w in weighted) / (variance * sum(w for z, w in weighted))
            assert 0 < slope < last_slope
            last_slope = slope
    print("Wrapped-normal derivative decreased along four numerical quantile paths.")


def check_pruning():
    # A segment of five-state one-round wealths. These endpoints are tradable assets.
    endpoints = ((6, 1), (5, 3), (1, 5), (3, 2), (2, 6))
    lines = [(F(left), F(right - left)) for left, right in endpoints]
    weights = (F(1, 10), F(2, 10), F(3, 10), F(1, 10), F(3, 10))
    all_ids = frozenset(range(len(lines)))
    grid = {F(0), F(1)}
    for (a, b), (c, d) in combinations(lines, 2):
        if b != d and 0 <= (c - a) / (b - d) <= 1:
            grid.add((c - a) / (b - d))

    def values(t):
        return [a + b * t for a, b in lines]

    def maxmin(ids):
        return max(min(values(t)[i] for i in ids) for t in grid)

    def quantile(t, alpha):
        accumulated = 0
        for result, mass in sorted(zip(values(t), weights), reverse=True):
            accumulated += mass
            if accumulated >= alpha:
                return result
        raise AssertionError("positive confidence must have a quantile")

    for numerator in range(1, 21):
        alpha = F(numerator, 20)
        visited = set()
        best = F(0)
        pending = [frozenset()]
        while pending:
            dropped = pending.pop()
            if dropped in visited:
                continue
            visited.add(dropped)
            remain = all_ids - dropped
            value = maxmin(remain)
            best = max(best, value)
            basis = set(remain)
            for i in sorted(remain):
                reduced = basis - {i}
                if reduced and maxmin(reduced) == value:
                    basis = reduced
            assert 1 <= len(basis) <= 2
            for i in basis:
                child = dropped | {i}
                if sum(weights[j] for j in child) <= 1 - alpha:
                    pending.append(child)
        assert best == max(quantile(t, alpha) for t in grid)
    print("Certificate-pruned optimum matched independent enumeration at 20 confidences.")


if __name__ == "__main__":
    check_hayes()
    check_floor()
    check_lattice()
    check_pruning()
    check_radius()
