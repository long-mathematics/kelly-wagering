"""Exact small fixtures for the signed characterization, subset quotes and hedge tests."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def test_signed_core():
    # The positive and reflected-negative blocks have totals two and one.
    core = [
        (a, 2 - a, -b, -(1 - b))
        for a, b in product((F(1, 2), F(3, 2)), (F(1, 4), F(3, 4)))
    ]
    extra = (3, 1, -2, -1)
    assert all(sum(row) == 1 for row in core + [extra])
    assert all(sum(map(abs, row)) == 3 for row in core)
    assert sum(map(abs, extra)) == 7
    witness = (1, 1, -F(1, 2), -F(1, 2))
    assert all(abs(x) <= abs(y) for x, y in zip(witness, extra))
    # Necessity of box domination. In this segment the unique norm minimizer
    # loses a positive-hinge comparison at scales (1/4, 3, 3).
    x, y = (F(1, 2), F(1, 2), 0), (0, 2, -1)
    scales = (F(1, 4), 3, 3)
    hinge = lambda row: sum(max(value - a, 0) for value, a in zip(row, scales))
    assert sum(x) == sum(y) == 1
    assert hinge(x) == F(1, 4) and hinge(y) == 0


def test_cardinality_prices():
    probs = (F(9, 20), F(1, 5), F(1, 5), F(3, 20))
    prices = (0, F(7, 20), F(3, 5), F(4, 5), 1)
    ends = [0]
    wealth = []
    shadow = []
    while ends[-1] < len(probs):
        left = ends[-1]
        candidates = ((sum(probs[left:k]) / (prices[k] - prices[left]), k)
                      for k in range(left + 1, len(prices)) if prices[k] > prices[left])
        slope, right = max(candidates)
        wealth.extend([slope] * (right - left))
        shadow.extend(p / slope for p in probs[left:right])
        ends.append(right)
    assert ends == [0, 1, 3, 4]
    assert wealth == [F(9, 7), F(8, 9), F(8, 9), F(3, 4)]
    for size in range(1, len(probs) + 1):
        for subset in combinations(shadow, size):
            assert sum(subset) <= prices[size]
    for k in ends[1:]:
        assert sum(shadow[:k]) == prices[k]
    cost = wealth[-1] + sum((wealth[i] - wealth[i + 1]) * prices[i + 1]
                            for i in range(len(wealth) - 1))
    assert cost == sum(p for p in probs) == sum(shadow) == 1


def test_hedges_and_streaming():
    assert (F(2, 7) - F(1, 4)) / 2 == F(1, 56)
    assert (F(2, 4) - 1 + F(2, 10) - F(1, 7)) / 4 < 0
    for horizon in range(1, 11):
        d = 3
        for first in range(horizon + 1):
            for second in range(horizon - first + 1):
                counts = (first, second, horizon - first - second)
                likelihood, mixture = F(1), F(factorial(d - 1), factorial(horizon + d - 1))
                for count in counts:
                    likelihood *= F(count, horizon) ** count
                    mixture *= factorial(count)
                assert likelihood <= mixture * comb(horizon + d - 1, d - 1)


if __name__ == "__main__":
    test_signed_core()
    test_cardinality_prices()
    test_hedges_and_streaming()
    print("Exact signed-core, subset-price, independent-hedge and horse-race checks passed.")
