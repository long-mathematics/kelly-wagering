"""Exact rational KKT certificates for dependence and nonproduct-price fixtures."""

from fractions import Fraction as F
from itertools import product
from math import log, prod


def matches(state, ticket):
    return all(leg == 0 or leg == outcome for outcome, leg in zip(state, ticket))


def parity_fixture(m, theta, delta):
    states = list(product((-1, 1), repeat=m))
    tickets = list(product((-1, 0, 1), repeat=m))
    pi = (1 + delta) / 2
    positive_count = 2 ** (m - 1)
    p = (1 + theta) / 2
    a = positive_count * pi**m
    assert F(1, 2) < a < p < 1
    probabilities = {s: (1 + theta * prod(s)) / 2**m for s in states}
    assert sum(probabilities.values()) == 1
    cash = (1 - p) / (1 - a)
    stake = (1 - cash) / positive_count
    assert cash > 0 and stake > 0
    assert cash + positive_count * stake == 1
    wealth = {s: cash + (stake / pi**m if prod(s) == 1 else 0) for s in states}
    assert all(wealth[s] == (p / a if prod(s) == 1 else cash) for s in states)
    shadow = {s: probabilities[s] / wealth[s] for s in states}
    assert sum(shadow.values()) == 1
    for ticket in tickets:
        k = sum(leg != 0 for leg in ticket)
        price = pi**k
        physical_mass = sum(probabilities[s] for s in states if matches(s, ticket))
        shadow_mass = sum(shadow[s] for s in states if matches(s, ticket))
        score = shadow_mass / price
        if k == 0:
            assert score == 1
        elif k < m:
            assert physical_mass == F(1, 2**k)
            assert physical_mass / price == (1 + delta) ** (-k) < 1
            assert score == (1 + delta) ** (-k) < 1
        elif prod(ticket) == 1:
            assert score == 1
        else:
            assert score == (1 - a) / a < 1
    gap = float(p) * log(float(p / a)) + float(1 - p) * log(float((1 - p) / (1 - a)))
    correlation = float(p) * log(float(2 * p)) + float(1 - p) * log(float(2 * (1 - p)))
    print(f"Parity m={m}: exact KKT passed; gap≈{gap:.12g}, I(P)≈{correlation:.12g}")


def nonproduct_fixture():
    states = list(product((-1, 1), repeat=2))
    tickets = list(product((-1, 0, 1), repeat=2))
    cash = F(6, 7)
    stake = F(1, 7)
    wealth = {s: cash + (8 * stake if s == (1, 1) else 0) for s in states}
    assert cash + stake == 1
    assert wealth[(1, 1)] == 2
    assert all(wealth[s] == cash for s in states if s != (1, 1))
    shadow = {s: F(1, 4) / wealth[s] for s in states}
    assert sum(shadow.values()) == 1
    for ticket in tickets:
        k = sum(leg != 0 for leg in ticket)
        price = F(1, 8) if ticket == (1, 1) else F(3, 5) ** k
        mass = sum(shadow[s] for s in states if matches(s, ticket))
        score = mass / price
        if k == 0 or ticket == (1, 1):
            assert score == 1
        elif k == 1:
            sign = next(leg for leg in ticket if leg)
            assert score == (F(25, 36) if sign == 1 else F(35, 36)) < 1
            assert F(1, 2) / price == F(5, 6) < 1
        else:
            assert score == F(175, 216) < 1
    gap = log(2) / 4 + 3 * log(F(6, 7)) / 4
    print(f"Nonproduct prices: exact KKT passed; gap≈{gap:.12g}")


if __name__ == "__main__":
    parity_fixture(2, F(1, 2), F(1, 10))
    parity_fixture(3, F(1, 2), F(1, 10))
    parity_fixture(4, F(1, 2), F(1, 100))
    nonproduct_fixture()
