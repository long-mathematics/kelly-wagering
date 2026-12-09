"""Exact fixtures for the independent-singles research note. Requires Python 3."""
from fractions import Fraction
from itertools import combinations, product


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    value = 0
    for j, entry in enumerate(matrix[0]):
        minor = [row[:j] + row[j + 1:] for row in matrix[1:]]
        value += (-1) ** j * entry * determinant(minor)
    return value


def price_response_fixture():
    weights = ((1, 1, 45), (1, 40), (1, 1))
    holdings = (1, 1, 8, 16, 48)
    states = []
    for i, j, k in product(range(3), range(2), range(2)):
        features = (1, int(i == 1), int(i == 2), j, k)
        probability = Fraction(weights[0][i] * weights[1][j] * weights[2][k], 47 * 41 * 2)
        wealth = sum(a * b for a, b in zip(holdings, features))
        states.append((features, probability, wealth))
    assert sum(p for _, p, _ in states) == 1
    cash = sum(p / w for _, p, w in states)
    prices = [sum(p * d[j] / (cash * w) for d, p, w in states) for j in range(5)]
    assert prices[0] == 1
    assert sum(cash * a * b for a, b in zip(holdings, prices)) == 1
    for block in ((1, 2), (3,), (4,)):
        inactive = 1 - sum(prices[j] for j in block)
        inactive_quote = (1 + inactive) / 2
        assert 0 < inactive < inactive_quote < 1
        assert inactive_quote + 1 - inactive > 1

    gram = [[sum(p * d[i] * d[j] / (w * w) for d, p, w in states)
             for j in range(5)] for i in range(5)]
    full_det = determinant(gram)
    minor = [[x for j, x in enumerate(row) if j != 1]
             for i, row in enumerate(gram) if i != 4]
    inverse_entry = -determinant(minor) / full_det
    answer = -prices[1] * prices[4] * cash**2 * inverse_entry
    assert full_det > 0
    assert inverse_entry == Fraction(677983628433890280180416, 605057184840152151960509)
    assert answer == Fraction(-14190577006254640410079860051266824,
                               2103406357753254217474198211293494399375)
    print("Q9 cross-event dollar derivative", answer)
    return states, cash, prices, holdings


def ratio_fixture(states, cash, prices, holdings):
    blocks = ((1, 2), (3,), (4,))
    sources = []
    for block in blocks:
        active_probabilities = {j: sum(p * d[j] for d, p, _ in states) for j in block}
        p0 = 1 - sum(active_probabilities.values())
        theta = p0 / (1 - sum(prices[j] for j in block))
        edges = {j: p / prices[j] - theta for j, p in active_probabilities.items()}
        sources.append((p0, theta, edges))
    floors = [theta * prod(sources[k][0] for k in range(3) if k != ell)
              for ell, (_, theta, _) in enumerate(sources)]
    floor = max(*floors, 1 - sum(1 - theta for _, theta, _ in sources))
    assert 0 < floor <= cash
    for ell, (_, _, edges) in enumerate(sources):
        spread = sum(max(other.values()) for k, (_, _, other) in enumerate(sources) if k != ell)
        lower = 1 - (spread / (2 * floor + spread))**2
        ratios = [cash * holdings[j] / edge for j, edge in edges.items()]
        assert all(lower <= ratio <= 1 for ratio in ratios)
        assert max(ratios) - min(ratios) <= 1 - lower
    print("Finite-edge ratio enclosure verified for every funded ticket")
    return sources


def prod(xs):
    result = 1
    for x in xs:
        result *= x
    return result


def bernoulli_tail(probs, cap):
    total = 0
    for selections in product((False, True), repeat=len(probs)):
        if sum(selections) > cap:
            total += prod(p if selected else 1-p for p, selected in zip(probs, selections))
    return total


def restricted_parlay_fixture(states, sources):
    floors = [s[1] for s in sources]
    max_rates = [max(e.values()) / (c + max(e.values())) for _, c, e in sources]
    for cap in range(4):
        eta = bernoulli_tail(max_rates, cap)
        refund = bernoulli_tail([1-c for c in floors], cap)
        max_error = max(eta, refund / prod(floors))
        moment = 0
        for d, p, _ in states:
            payoffs = [sum(d[j] * value for j, value in e.items()) for _, _, e in sources]
            full = prod(c + g for c, g in zip(floors, payoffs))
            eligible = 0
            for n in range(cap + 1):
                for selection in combinations(range(len(sources)), n):
                    eligible += prod(g if k in selection else c
                                     for k, (c, g) in enumerate(zip(floors, payoffs)))
            relative = (eligible + refund) / full
            assert relative >= 1 - eta and abs(relative - 1) <= max_error
            moment += p * relative
        assert moment == 1
    print("Degree caps 0–3 satisfy the pointwise bounds and exact pricing identity")


if __name__ == "__main__":
    market, cash, prices, holdings = price_response_fixture()
    isolated = ratio_fixture(market, cash, prices, holdings)
    restricted_parlay_fixture(market, isolated)
