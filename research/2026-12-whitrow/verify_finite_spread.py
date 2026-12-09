#!/usr/bin/env python3
"""Exact rational certificates for the six-state Whitrow counterexample families.

Only standard-library rational arithmetic enters the assertions. Decimal output is
for human readability. No numerical optimizer is used to certify optimality.
"""

from fractions import Fraction as F
from itertools import product


def certify(pa, pb, cash, za, zb):
    states = list(product(range(3), range(2)))
    p = {s: pa[s[0]] * pb[s[1]] for s in states}
    raw = {s: cash + za[s[0]] + zb[s[1]] for s in states}
    h = sum(p[s] / raw[s] for s in states)
    wealth = {s: h * raw[s] for s in states}
    assert all(v > 0 for v in wealth.values())
    assert sum(p[s] / wealth[s] for s in states) == 1
    shadow = []
    for j, count in [(0, 3), (1, 2)]:
        shadow.append([
            sum(p[s] / wealth[s] for s in states if s[j] == i)
            for i in range(count)
        ])
    quotes = [list(shadow[0]), list(shadow[1])]
    for j in range(2):
        quotes[j][0] = (1 + shadow[j][0]) / 2
        assert sum(quotes[j]) > 1
        assert quotes[j][0] > shadow[j][0]
        assert all(0 < q < 1 for q in quotes[j])
    holdings = [[h * z for z in za], [h * z for z in zb]]
    c = h * cash
    stakes = [[q * u for q, u in zip(qj, uj)] for qj, uj in zip(quotes, holdings)]
    assert c + sum(sum(sj) for sj in stakes) == 1
    for j in range(2):
        for i in range(1, len(quotes[j])):
            assert holdings[j][i] > 0
            assert quotes[j][i] == shadow[j][i]
    # Check isolated support and stakes independently through the cash threshold.
    ratios = []
    isolated_cashes = []
    for j, pj in enumerate([pa, pb]):
        theta = pj[0] / (1 - sum(quotes[j][1:]))
        isolated_cashes.append(theta)
        isolated = [max(F(0), pj[i] - theta * quotes[j][i]) for i in range(len(pj))]
        assert isolated[0] == 0
        assert theta + sum(isolated) == 1
        rj = [stakes[j][i] / isolated[i] for i in range(1, len(pj))]
        assert all(c / theta <= r <= 1 for r in rj)
        ratios.append(rj)
    flat = sum(ratios, [])
    assert max(flat) - min(flat) <= 1 - c
    return c, ratios, quotes, isolated_cashes


def maximum_spread_family(eps):
    c, ratios, quotes, theta = certify(
        [F(1, 3)] * 3,
        [eps, 1 - eps],
        eps**2,
        [F(0), eps**3, 1 / eps],
        [F(0), 1 - eps**2],
    )
    t = eps / (1 + eps - eps**2)
    curve = lambda z: (eps + eps**2 - eps**3 + z) / (1 + eps**2 - t + z)
    assert ratios[0] == [curve(eps**3), curve(1 / eps)]
    assert ratios[0][0] <= 2 * eps
    assert ratios[0][1] >= 1 - eps
    assert ratios[0][1] - ratios[0][0] >= 1 - 3 * eps
    return c, ratios[0]


def exposure_family(gamma, t, exact_cash=False):
    pa = [(1 - t) / 2, (1 - t) / 2, t]
    za = [F(0), t, t**-4]
    beta = gamma
    if exact_cash:
        c0 = sum(pi / (1 + zi) for pi, zi in zip(pa, za))
        c1 = sum(pi / (t**-2 + zi) for pi, zi in zip(pa, za))
        assert c1 < gamma < c0
        beta = (gamma - c1) / (c0 - c1)
        assert 0 < beta < 1
    c, ratios, quotes, theta = certify(
        pa,
        [beta, 1 - beta],
        F(1),
        za,
        [F(0), t**-2 - 1],
    )
    hmean = 1 / (beta + (1 - beta) * t**2)
    curve = lambda z: (beta * t**-2 + 1 - beta + z) / (1 + t**-2 - hmean + z)
    assert ratios[0] == [curve(t), curve(t**-4)]
    if exact_cash:
        assert c == gamma
    return c, ratios[0]


if __name__ == "__main__":
    print("Family with within-event spread approaching one:")
    for n in [4, 8, 16, 32, 64, 128]:
        c, r = maximum_spread_family(F(1, n))
        print(f"epsilon=1/{n:3d} cash={float(c):.9f} ratios=({float(r[0]):.9f}, {float(r[1]):.9f}) spread={float(r[1]-r[0]):.9f}")
    print("Sharpness at fixed limiting exposure 1/4:")
    for n in [4, 8, 16, 32, 64]:
        c, r = exposure_family(F(3, 4), F(1, n))
        print(f"t=1/{n:3d} exposure={float(1-c):.9f} spread={float(r[1]-r[0]):.9f} quotient={float((r[1]-r[0])/(1-c)):.9f}")
    print("Sharpness as exposure tends to zero:")
    for n in [4, 8, 16, 32, 64, 128]:
        eps = F(1, n)
        c, r = exposure_family(1-eps, eps**2)
        print(f"epsilon=1/{n:3d} exposure={float(1-c):.9f} spread={float(r[1]-r[0]):.9f} quotient={float((r[1]-r[0])/(1-c)):.9f}")
    print("Sharpness at exactly prescribed exposure 1/4:")
    for n in [8, 16, 32, 64, 128, 256]:
        c, r = exposure_family(F(3, 4), F(1, n), exact_cash=True)
        print(f"t=1/{n:3d} exposure={float(1-c):.9f} spread={float(r[1]-r[0]):.9f} quotient={float((r[1]-r[0])/(1-c)):.9f}")
    print("Sharpness at exactly prescribed exposure tending to zero:")
    for n in [4, 8, 16, 32, 64, 128]:
        eps = F(1, n)
        c, r = exposure_family(1-eps, eps**2, exact_cash=True)
        print(f"epsilon=1/{n:3d} exposure={float(1-c):.9f} spread={float(r[1]-r[0]):.9f} quotient={float((r[1]-r[0])/(1-c)):.9f}")
    print("All exact rational feasibility, support, KKT, ratio, and bound checks passed.")
