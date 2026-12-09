"""Exact rational floor-risk check and one-sided Bellman certificate for Hayes's coin."""
import argparse
from fractions import Fraction as F


def floor_example():
    p = (F(1, 2), F(3, 10), F(1, 5))
    q = (F(3, 10), F(1, 4), F(3, 5))
    cash = F(9, 10)
    wealth = (cash + F(1, 10) / q[0], cash, cash)
    scores = tuple(pi / (qi * wi) for pi, qi, wi in zip(p, q, wealth))
    cash_score = sum(pi / wi for pi, wi in zip(p, wealth))
    prefix = p[2] / (1 - q[0] - q[1])
    assert sum(q) > 1 and cash**16 < min(p)
    assert scores == (F(50, 37), F(4, 3), F(10, 27))
    assert cash_score == F(15, 37) + F(5, 9)
    assert scores[0] > max(scores[1], scores[2], cash_score)
    assert p[0] / q[0] > p[1] / q[1] > prefix > p[2] / q[2]
    assert F(113, 125)**16 < p[2]
    gap = (scores[0] - cash_score) * (F(113, 125) - cash)
    assert gap == F(13, 8325)
    print(f"True-risk support {{1}}, moment support {{1,2}}, per-round log gap > {gap}.")


def infinite_floor_example():
    p = (F(1, 3), F(2, 7), F(8, 21))
    q = (F(1, 6), F(1, 14), F(1))
    shares = (F(1, 4), F(1, 4), F(0))
    wealth = tuple(1 - sum(shares) + stake / price for stake, price in zip(shares, q))
    assert wealth == (F(2), F(4), F(1, 2))
    shadow = tuple(pi / wi for pi, wi in zip(p, wealth))
    assert sum(shadow) == 1 and all(h <= qi for h, qi in zip(shadow, q))
    assert sum(pi / wi**2 for pi, wi in zip(p, wealth)) > 1
    assert p[0] + 2 * p[1] - p[2] == F(11, 21)
    assert F(3, 5)**2 < p[2]
    assert 2 * (F(3, 5) * shadow[2] - p[2])**2 == F(128, 11025)
    print("Infinite-horizon skip-free floor example and growth-gap constants passed.")


def hayes_certificate(grid=18000, rounds=110):
    import numpy as np
    if grid % 18 or grid < 18:
        raise ValueError("grid must be a positive multiple of 18")
    scale = 10**7
    if 3 * scale * rounds >= 2**63:
        raise ValueError("integer overflow")
    values = np.zeros(grid + 1, dtype=np.int64)
    winning_indices = np.minimum(np.arange(2 * grid + 2), grid)
    for turn in range(1, rounds + 1):
        winning_values = 2 * values[winning_indices]
        updated = np.zeros_like(values)
        updated[0] = turn * scale
        for i in range(1, grid):
            # After the first saturated win, each additional stake worsens the loss.
            choices = min(i, (grid - i + 1) // 2)
            wins = winning_values[i + 2:i + 2 * choices + 1:2]
            losses = values[i:i - choices:-1]
            updated[i] = scale + (wins + losses).min() // 3
        assert np.all(updated[:-1] >= updated[1:])
        values = updated
    result = F(int(values[7 * grid // 18]), scale)
    if (grid, rounds) == (18000, 110):
        assert result == F(43275848, 10**7)
    print(f"Optimal expected time at 7/18 >= {result}. Threshold price <= {F(14,3)/result}.")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--hayes', action='store_true',
                        help='run the integer grid certificate (requires NumPy)')
    args = parser.parse_args()
    floor_example()
    infinite_floor_example()
    if args.hayes:
        hayes_certificate()
