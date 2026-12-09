"""Exact finite fixtures for the second racing pass; standard Python only."""

from fractions import Fraction as F
from itertools import combinations


def least_squares(design, response, masses):
    """Solve the rational positive-definite weighted normal equations."""
    columns = list(zip(*design))
    def inner(left, right):
        return sum(w * x * y for w, x, y in zip(masses, left, right))
    rows = [[inner(left, right) for right in columns] + [inner(left, response)]
            for left in columns]
    for j in range(len(rows)):
        pivot = rows[j][j]
        assert pivot > 0
        rows[j] = [value / pivot for value in rows[j]]
        for k, row in enumerate(rows):
            if k != j:
                rows[k] = [v - row[j] * p for v, p in zip(row, rows[j])]
    return [row[-1] for row in rows]


def check_rank_one_regressions():
    weights = [1, 2, 3, 4, 5, 6]
    horses = range(len(weights))
    pairs = list(combinations(horses, 2))
    count = 0
    for size in range(1, len(weights)):
        for active in combinations(horses, size):
            patterns = [[int(i in pair) for i in active] for pair in pairs]
            wealth = [1 + sum((i + 3) * x for i, x in zip(active, row))
                      for row in patterns]
            masses = [F(weights[i] * weights[j], w * w)
                      for (i, j), w in zip(pairs, wealth)]
            design = [[1] + row for row in patterns]
            mask = [int(not any(row)) for row in patterns]
            mask_slopes = least_squares(design, mask, masses)[1:]
            assert all(-1 <= v <= 0 for v in mask_slopes)
            for i in set(horses) - set(active):
                slopes = least_squares(design, [int(i in s) for s in pairs], masses)[1:]
                assert max(slopes) <= 0
                count += len(slopes)
            if size == len(weights) - 1:
                nocash_wealth = [w - 1 for w in wealth]
                nocash_mass = [F(weights[i] * weights[j], w * w)
                               for (i, j), w in zip(pairs, nocash_wealth)]
                slopes = least_squares(patterns, [1] * len(pairs), nocash_mass)
                assert all(0 < v <= 1 for v in slopes)
    return count


def check_late_entrants():
    weights = (7, 7, 3, 1, 7)
    q = (F(145, 713), F(791, 1426), F(411, 1426), F(1), F(1))
    pairs = list(combinations(range(5), 2))
    masses = [weights[i] * weights[j] for i, j in pairs]
    p = [F(v, sum(masses)) for v in masses]
    def degrees(shadow):
        return [sum(v for v, s in zip(shadow, pairs) if i in s) for i in range(5)]
    d = degrees(p)
    assert d[0] > q[0] and all(d[i] < q[i] for i in range(1, 5))
    c = (1 - d[0]) / (1 - q[0])
    g = d[0] / q[0] - c
    d = degrees([v / (c + g * (0 in s)) for v, s in zip(p, pairs)])
    assert d[0] == q[0] and d[1] - q[1] > d[2] - q[2] > 0
    assert d[2] / q[2] > d[1] / q[1] > 1 and max(d[3:]) < 1
    increments = (11, 2, 2, 0, 0)
    raw_shadow = [v / (1 + increments[i] + increments[j])
                  for v, (i, j) in zip(p, pairs)]
    scale = sum(raw_shadow)
    shadow = [v / scale for v in raw_shadow]
    final = degrees(shadow)
    assert (1 + sum(a * b for a, b in zip(increments, q))) * scale == 1
    assert tuple(final[:3]) == q[:3] and max(final[3:]) < 1 and sum(q) > 2


def check_random_pool():
    scenarios = [
        ((F(1), F(2), F(3)), (F(1, 2), F(1, 2), 0), F(4, 5)),
        ((F(1, 4), F(1, 2), F(1, 2)), (F(1, 3), 0, F(2, 3)), F(9, 10)),
    ]
    x = (F(1, 4), F(1, 6), F(1, 12))
    total = sum(x)
    alpha = F(4, 5)
    for public, split, dividend in scenarios:
        def wealth(stakes):
            t = sum(stakes)
            return 1 - t + dividend * (sum(public) + t) * sum(
                lam * v / (h + v) for lam, h, v in zip(split, public, stakes))
        assert wealth([alpha * v for v in x]) >= alpha ** 2 * wealth(x)
        gradient = [dividend * (sum(public) + total) * lam * h / (h + v) ** 2
                    for lam, h, v in zip(split, public, x)]
        for a in range(9):
            for b in range(9 - a):
                y = [total * F(k, 8) for k in (a, b, 8 - a - b)]
                tangent = sum(g * (yj - xj) for g, yj, xj in zip(gradient, y, x))
                assert wealth(y) - wealth(x) <= tangent


if __name__ == '__main__':
    print(f"Rank-one weighted regression signs: {check_rank_one_regressions()} exact comparisons")
    check_late_entrants()
    print("Five-horse fixture: both raw and relative second entrants start below their quotes")
    check_random_pool()
    print("Late-money scenarios: reserve and fixed-total tangent inequalities verified")
