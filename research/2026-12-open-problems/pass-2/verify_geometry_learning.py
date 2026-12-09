"""Exact finite examples for coverage prices, algebraic degree and universal portfolios."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


def subsets(items):
    items = tuple(items)
    return [
        frozenset(s)
        for k in range(len(items) + 1)
        for s in combinations(items, k)
    ]


def coverage():
    states = frozenset(range(4))
    resources = [
        (frozenset({0, 1}), F(1, 4)),
        (frozenset({1, 2}), F(1, 5)),
        (frozenset({2, 3}), F(3, 10)),
        (frozenset({3}), F(1, 4)),
    ]
    belief = [F(3, 10), F(2, 5), F(1, 5), F(1, 10)]

    def price(ticket):
        return sum(weight for incident, weight in resources if incident & ticket)

    prefix = frozenset()
    blocks = []
    shadow = {}
    while prefix != states:
        candidates = subsets(states - prefix)[1:]
        density = {
            s: sum(belief[i] for i in s) / (price(prefix | s) - price(prefix))
            for s in candidates
        }
        top = max(density.values())
        block = frozenset.union(*(s for s in candidates if density[s] == top))
        assert density[block] == top
        prefix = prefix | block
        blocks.append((prefix, top))
        shadow.update({i: belief[i] / top for i in block})
        assert sum(shadow[i] for i in prefix) == price(prefix)

    assert len(blocks) == 3 and sum(shadow.values()) == 1
    assert all(sum(shadow[i] for i in s) <= price(s) for s in subsets(states))
    levels = [value for _, value in blocks] + [F(0)]
    wealth = [F(0)] * len(states)
    cost = F(0)
    for k, (ticket, _) in enumerate(blocks):
        units = levels[k] - levels[k + 1]
        assert units > 0
        cost += units * price(ticket)
        for i in ticket:
            wealth[i] += units
    assert cost == 1 and wealth == [belief[i] / shadow[i] for i in sorted(states)]


def binary_shadow():
    u, v = F(1, 2), F(3, 5)
    masses = [F(21, 50), F(3, 25), F(9, 50), F(7, 25)]
    for z in range(4):
        factors = [z, 1 - u - v + z, u - z, v - z]
        cleared = sum(
            sign * mass * prod(factors[:i] + factors[i + 1 :])
            for i, (sign, mass) in enumerate(zip((1, 1, -1, -1), masses))
        )
        assert 5000 * cleared == 5000 * z**3 - 4650 * z**2 + 1165 * z - 63
    assert 5000 % 17 and all(
        (5000 * z**3 - 4650 * z**2 + 1165 * z - 63) % 17 for z in range(17)
    )


def hedging():
    # Cash, a left ticket and a right ticket cover three positive-probability shells.
    probabilities = (F(3, 10), F(1, 2), F(1, 5))
    prices = (F(1), F(2, 5), F(1, 4))
    initial = F(1, 2)
    root = (probabilities[0] + probabilities[2]) / (prices[0] - prices[1]) - initial
    left = probabilities[1] / prices[1] - initial
    right = max(root, probabilities[2] / prices[2] - initial)
    assert (root, left, right) == (F(1, 3), F(3, 4), F(1, 3))
    cost = prices[0] * root + prices[1] * (left - root) + prices[2] * (right - root)
    assert cost == F(1, 2)
    marginal = [p / (initial + y) for p, y in zip(probabilities, (root, left, right))]
    assert sum(marginal) == prices[0]
    assert marginal[1] == prices[1] and marginal[2] < prices[2]

    # A binding first-state floor supports holding against the order (-1, 2).
    terminal = (F(1, 2), F(1, 2))
    multiplier = (F(1, 2), F(0))
    supported = tuple(s + m for s, m in zip(terminal, multiplier))
    assert -terminal[0] + 2 * terminal[1] > 0
    assert -supported[0] + 2 * supported[1] == 0


def mixtures():
    # Overlapping positive asset returns exercise the block-mixture bound.
    returns = [(2, 1), (3, 2), (1, 4), (1, 2), (3, 1)]
    length = len(returns)
    integral = F(0)
    for picks in product(range(2), repeat=length):
        k = sum(picks)
        coefficient = prod(r[i] for r, i in zip(returns, picks))
        integral += F(coefficient, (length + 1) * comb(length, k))
    for k in range(21):
        f = F(k, 20)
        rival = prod(f * a + (1 - f) * b for a, b in returns)
        assert (length + 1) * integral >= rival
        reserve = F(1, 3)
        assert reserve + (1 - reserve) * integral >= (1 - reserve) * rival / (length + 1)

    # Root children are (a,b) and c. A partial observation updates only root counts.
    observations = ["ab", "a", "c", "ab", "b", "a", "c"]
    root, left = [0, 0], [0, 0]
    wealth = F(1)
    for event in observations:
        j = int(event == "c")
        wealth *= F(1 + root[j], 2 + sum(root))
        root[j] += 1
        if event in ("a", "b"):
            j = int(event == "b")
            wealth *= F(1 + left[j], 2 + sum(left))
            left[j] += 1
    def integrated(counts):
        return F(prod(factorial(n) for n in counts), factorial(1 + sum(counts)))
    assert wealth == integrated(root) * integrated(left)
    best = prod(F(n, sum(counts)) ** n for counts in (root, left) for n in counts)
    assert best <= wealth * (1 + sum(root)) * (1 + sum(left))


if __name__ == "__main__":
    coverage()
    binary_shadow()
    mixtures()
    hedging()
    print("Verified coverage replication, binary degree, portfolio mixtures and hedging.")
