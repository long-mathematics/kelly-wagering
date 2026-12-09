"""Exact-rational reference for finite fixed-dividend Kelly markets.

This implements the cash-floored conditional-gradient theorem in
kelly_information_projection_oracles.md. It proves a rational upper bound
on growth regret, without evaluating logarithms. This is deliberately a
reference implementation, not a fast production solver: Fraction bit sizes
may become very large, and no bit-complexity guarantee is claimed.

Input columns are unit-cost security payoff vectors, with column zero cash.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from typing import Sequence


def frac(x) -> F:
    return x if isinstance(x, F) else F(x)


@dataclass(frozen=True)
class Certificate:
    scores: tuple[F, ...]
    maximum_score: F
    growth_regret_upper_rational: F  # L - 1 >= log L


class FiniteKelly:
    def __init__(self, probabilities: Sequence[F], payoffs: Sequence[Sequence[F]]):
        self.p = tuple(frac(p) for p in probabilities)
        self.a = tuple(tuple(frac(v) for v in row) for row in payoffs)
        if not self.p or not self.a or any(p <= 0 for p in self.p):
            raise ValueError('Positive physical probabilities and nonempty menu needed')
        if sum(self.p) != 1:
            raise ValueError('Probabilities must sum exactly to 1')
        if any(len(row) != len(self.p) for row in self.a):
            raise ValueError('Each payoff column must have one entry per state')
        if any(v < 0 for row in self.a for v in row):
            raise ValueError('Negative payoff')
        if any(v != 1 for v in self.a[0]):
            raise ValueError('First security must be cash (unit payoff)')
        self.B = max(F(1), *(v for row in self.a for v in row))
        self.M = len(self.a)

    def scores(self, x: Sequence[F]) -> Certificate:
        x = tuple(frac(v) for v in x)
        if len(x) != self.M or any(v < 0 for v in x) or sum(x) != 1:
            raise ValueError('Portfolio must be on the exact simplex')
        W = tuple(sum((x[j] * self.a[j][i] for j in range(self.M)), F(0))
                  for i in range(len(self.p)))
        if any(w <= 0 for w in W):
            raise ValueError('Every positive-probability state needs positive wealth')
        v = tuple(sum((self.p[i] * self.a[j][i] / W[i]
                       for i in range(len(self.p))), F(0))
                  for j in range(self.M))
        L = max(v)
        assert sum((x[j] * v[j] for j in range(self.M)), F(0)) == 1
        assert L >= 1
        return Certificate(v, L, L - 1)

    def solve(self, eps: F, max_iterations: int | None = None):
        """Return certified portfolio or raise if optional practical cap reached.

        Work/bit growth can be enormous; this reference deliberately uses only
        rational operations so the final certificate is rigorous.
        """
        eps = frac(eps)
        if not (0 < eps <= 1):
            raise ValueError('Use 0 < eps <= 1')
        delta, eta = eps / 4, eps / 2
        C = ((1 - delta) * self.B / delta) ** 2
        z = [F(1)] + [F(0)] * (self.M - 1)
        steps = 0
        while True:
            x = [delta * (j == 0) + (1 - delta) * z[j] for j in range(self.M)]
            cert = self.scores(x)
            jbest = max(range(self.M), key=lambda j: cert.scores[j])
            zv = sum((z[j] * cert.scores[j] for j in range(self.M)), F(0))
            gap = (1 - delta) * (cert.scores[jbest] - zv)
            assert gap == (1 - delta) * cert.maximum_score - 1 + delta * cert.scores[0]
            certified_upper = min(cert.growth_regret_upper_rational,
                                  gap + delta / (1 - delta))
            if certified_upper <= eps or gap <= eta:
                assert certified_upper <= eps
                return {'portfolio': tuple(x), 'iterations': steps,
                        'scores': cert.scores,
                        'regret_upper': certified_upper}
            if max_iterations is not None and steps >= max_iterations:
                raise RuntimeError('Optional practical iteration cap reached')
            gamma = min(F(1), gap / C)
            z = [(1 - gamma) * v + gamma * (j == jbest)
                 for j, v in enumerate(z)]
            steps += 1


def _self_test():
    # Multinomial with one risky indicator at unit payoff cost 1/2.
    market = FiniteKelly([F(3, 4), F(1, 4)],
                         [[F(1), F(1)], [F(2), F(0)]])
    assert market.scores([F(1), F(0)]).maximum_score == F(3, 2)
    assert market.scores([F(1, 2), F(1, 2)]).growth_regret_upper_rational == 0
    # Exact strict-overround zero-cash place-market counterexample.
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    p = [F(k, 33) for k in [10, 10, 1, 10, 1, 1]]
    q = [F(11, 20)] * 3 + [F(1, 2)]
    a = [[F(1)] * 6] + [
        [F(1, 1) / q[j] if j in pair else F(0) for pair in pairs]
        for j in range(4)]
    place = FiniteKelly(p, a)
    cert = place.scores([F(0), F(1, 3), F(1, 3), F(1, 3), F(0)])
    assert cert.scores == (F(9, 10), F(1), F(1), F(1), F(3, 10))
    assert cert.maximum_score == 1
    # A cash-optimal market terminates immediately with an exact bound.
    no_edge = FiniteKelly([F(1, 2), F(1, 2)],
                          [[1, 1], [F(1, 2), F(1, 2)]])
    result = no_edge.solve(F(1, 100))
    assert result['iterations'] == 0 and result['regret_upper'] == 0
    return '3 exact-rational regression fixtures passed'


if __name__ == '__main__':
    print(_self_test())
