"""Exact arithmetic checks for independent-singles.md and quantile-targets.md."""

from fractions import Fraction
from itertools import product
from math import comb


def check_singles():
    p = (Fraction(2, 3), Fraction(1, 3))
    quotes = (Fraction(1, 2), Fraction(2, 3))
    stake = Fraction(3, 10)
    cash = 1 - 2 * stake
    shadow = {}
    for i, j in product(range(2), repeat=2):
        wealth = cash + stake * ((i == 0) + (j == 0)) / quotes[0]
        shadow[i, j] = p[i] * p[j] / wealth
    assert sum(shadow.values()) == 1
    for axis in (0, 1):
        marginal = [sum(v for ij, v in shadow.items() if ij[axis] == k) for k in (0, 1)]
        assert marginal == [Fraction(1, 2), Fraction(1, 2)]
        assert marginal[0] == quotes[0] and marginal[1] < quotes[1]


def check_curved_stratum():
    # Wealth plane q=(1,1,1), horizon two: every point has the same monomial ordering.
    points = []
    orderings = []
    for t in (2, 3, 4):
        denom = t*t + t + 1
        x, y, z = (Fraction(a, denom) for a in (t*t, t, 1))
        assert x + y + z == 1 and x*z == y*y
        points.append((x, y, z))
        monomials = (x*x, x*y, x*z, y*y, y*z, z*z)
        orderings.append(tuple((a > b) - (a < b) for a, b in product(monomials, repeat=2)))
    assert orderings[0] == orderings[1] == orderings[2]
    (a, b, c), (d, e, f), (g, h, i) = points
    determinant = a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
    assert determinant == Fraction(-2, 7*13*21)


def check_ternary_quantile():
    n = 60
    above = tied = success = 0
    for wins in range(n + 1):
        for losses in range(n - wins + 1):
            ways = comb(n, wins) * comb(n - wins, losses)
            if wins > losses:
                above += ways
                success += ways
            elif wins == losses:
                tied += ways
                if wins >= 21:
                    success += ways
    total = 3**n
    assert 2 * above + tied == total
    alpha = Fraction(49, 100)
    assert Fraction(above, total) < alpha <= Fraction(above + tied, total)
    assert Fraction(success, total) > alpha
    t = Fraction(1001, 1000)
    assert 2 >= t**126
    ratio = (3 * t**2 / (2 * t**3 + 1))**n * t**6
    assert ratio > Fraction(10059, 10000)
    print(f"Ternary success probability {success}/{total}")
    print(f"Certified quantile improvement factor at least {float(ratio):.8f}")


if __name__ == "__main__":
    check_singles()
    check_curved_stratum()
    check_ternary_quantile()
    print("Exact checks passed.")
