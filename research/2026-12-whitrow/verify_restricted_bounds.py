#!/usr/bin/env python3
"""Exact-rational identities for the restricted-parlay proof note.

All prices, probabilities, state wealths, orthogonality, budgets and moments
are verified with Fraction. Decimal logarithms are used only to display and
cross-check the proved transcendental bounds. No numerical optimizer is
treated as a proof of an optimum.
"""

from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
import json
from math import prod


def dec(x):
    return Decimal(x.numerator) / Decimal(x.denominator)


def subsets(m):
    return [frozenset(j for j in range(m) if mask & (1 << j))
            for mask in range(1 << m)]


def bernoulli_mass(parameters, selected):
    return prod((p if j in selected else 1-p)
                for j, p in enumerate(parameters))


def cap_family(m, r):
    return set(s for s in subsets(m) if len(s) <= r)


def facet_family(m, facets):
    return set(s for s in subsets(m) if any(s <= t for t in facets))


def event(q, stakes):
    assert sum(q) == 1 and all(x > 0 for x in q)
    b = sum(stakes)
    assert 0 <= b < 1 and min(stakes) == 0
    c = 1-b
    g = tuple(s/x for s, x in zip(stakes, q))
    wealth = tuple(c+x for x in g)
    p = tuple(x*y for x, y in zip(q, wealth))
    quotes = tuple(x if s else x+F(1, 10)
                   for x, s in zip(q, stakes))
    assert sum(p) == 1 and sum(quotes) > 1
    return dict(q=q, p=p, quotes=quotes, c=c, b=b, g=g, wealth=wealth,
                u=tuple(x-1 for x in wealth),
                a=max(abs(x-1) for x in wealth),
                t=max(x/y for x, y in zip(g, wealth)),
                v=sum(x*(y-1)**2 for x, y in zip(q, wealth)))


def check(name, events, family):
    m = len(events)
    all_sets = subsets(m)
    assert frozenset() in family
    assert all(t in family for s in family for t in all_sets if t <= s)
    missing = [s for s in all_sets if s not in family]
    states = list(product(*(range(len(e['q'])) for e in events)))
    q = [prod(e['q'][i] for e, i in zip(events, state)) for state in states]
    p = [prod(e['p'][i] for e, i in zip(events, state)) for state in states]
    wealth = [prod(e['wealth'][i] for e, i in zip(events, state))
              for state in states]
    assert sum(q) == sum(p) == 1
    assert all(x*y == z for x, y, z in zip(q, wealth, p))
    b = [e['b'] for e in events]
    t = [e['t'] for e in events]
    a = [e['a'] for e in events]
    v = [e['v'] for e in events]
    omitted_cost = sum(bernoulli_mass(b, s) for s in missing)
    eta = sum(bernoulli_mass(t, s) for s in missing)
    tail = []
    projection = []
    residual = []
    for state, f in zip(states, wealth):
        posterior = [e['g'][i]/e['wealth'][i]
                     for e, i in zip(events, state)]
        tail.append(sum(bernoulli_mass(posterior, s) for s in missing))
        projected = sum(prod(events[j]['u'][state[j]] for j in s)
                        for s in family)
        projection.append(projected)
        residual.append(f-projected)
    assert 0 <= omitted_cost <= eta < 1
    assert all(0 <= x <= eta for x in tail)
    assert sum(x*y for x, y in zip(p, tail)) == omitted_cost
    retained = [f*(1-x)/(1-omitted_cost) for f, x in zip(wealth, tail)]
    assert min(retained) > 0
    assert sum(x*y for x, y in zip(q, retained)) == 1
    energy = sum(prod(v[j] for j in s) for s in missing)
    rbar = sum(prod(a[j] for j in s) for s in missing)
    maximum = max(wealth)
    assert sum(x*y*y for x, y in zip(q, residual)) == energy
    assert sum(x*y for x, y in zip(p, residual)) == energy
    assert sum(x*y for x, y in zip(q, residual)) == 0
    assert max(abs(x) for x in residual) <= rbar
    assert sum(x*y*y for x, y in zip(p, residual)) <= maximum*energy
    lam = 1/(maximum+rbar)
    shadow = [x*(1+lam*h) for x, h in zip(q, residual)]
    assert min(shadow) > 0 and sum(shadow) == 1

    # Orthogonality and shadow feasibility for every quoted outcome ticket,
    # including tickets whose isolated legs were unfunded.
    ticket_count = 0
    for support in family:
        js = sorted(support)
        for outcomes in product(*(range(len(events[j]['q'])) for j in js)):
            selected = dict(zip(js, outcomes))
            compatible = [k for k, state in enumerate(states)
                          if all(state[j] == i for j, i in selected.items())]
            assert sum(q[k]*residual[k] for k in compatible) == 0
            mass = sum(shadow[k] for k in compatible)
            quote = prod(events[j]['quotes'][i] for j, i in selected.items())
            assert mass <= quote
            ticket_count += 1

    tiny = Decimal('1e-65')
    lower = dec(energy / (2*(maximum+rbar)))
    lower_dual = sum(dec(x)*(1+dec(lam*h)).ln()
                     for x, h in zip(p, residual))
    retained_loss = sum(dec(x)*(dec(f)/dec(w)).ln()
                        for x, f, w in zip(p, wealth, retained))
    if eta:
        chord = (1-dec(omitted_cost)).ln() - dec(omitted_cost/eta)*(1-dec(eta)).ln()
        quadratic = dec(omitted_cost*(eta-omitted_cost)/(2*(1-eta)**2))
    else:
        chord = quadratic = Decimal(0)
    assert lower >= -tiny
    assert lower <= lower_dual + tiny
    assert lower_dual <= retained_loss + tiny
    assert retained_loss <= chord + tiny
    assert chord <= quadratic + tiny

    sharp = None
    z = prod(1+x for x in a)
    if z < 2:
        coefficients = {}
        for support in family:
            coefficients[support] = sum(
                (-1)**len(extra)*prod(b[j] for j in extra)
                for extra in all_sets
                if not (extra & support) and support | extra in family)
        assert min(coefficients.values()) >= 2-z > 0
        assert sum(coefficients[s]*prod(b[j] for j in s)
                   for s in family) == 1
        for state, value in zip(states, projection):
            raw = sum(coefficients[s]*prod(events[j]['g'][state[j]] for j in s)
                      for s in family)
            assert raw == value and value >= 2-z
        assert min(wealth) >= 2-z
        projection_loss = sum(dec(x)*(dec(f)/dec(w)).ln()
                             for x, f, w in zip(p, wealth, projection))
        sharp = dec(energy/(2*(2-z)))
        assert lower_dual <= projection_loss + tiny
        assert projection_loss <= sharp + tiny

    nonconstant = frozenset(j for j, x in enumerate(v) if x > 0)
    assert (energy == 0) == (nonconstant in family)
    return dict(name=name, states=len(states), quoted_tickets=ticket_count,
                omitted_cost=str(omitted_cost), eta=str(eta),
                missing_interaction_energy=str(energy),
                lower=float(lower), scalar_dual_at_safe_lambda=float(lower_dual),
                retained_portfolio_loss=float(retained_loss),
                tail_upper=float(chord), quadratic_tail_upper=float(quadratic),
                sharp_projection_upper=None if sharp is None else float(sharp))


def main():
    q3 = (F(1, 5), F(3, 10), F(1, 2))
    small = [event(q3, (F(j+1, 200), F(j+2, 300), F(0))) for j in range(4)]
    large = [
        event((F(1, 20), F(1, 4), F(7, 10)), (F(3, 10), F(1, 5), F(0))),
        event((F(3, 5), F(1, 10), F(3, 10)), (F(1, 20), F(7, 10), F(0))),
        event(q3, (F(3, 5), F(1, 5), F(0))),
    ]
    no_trade = event(q3, (F(0), F(0), F(0)))
    fixtures = [
        ('small_singles', small, cap_family(4, 1)),
        ('small_doubles', small, cap_family(4, 2)),
        ('small_triples', small, cap_family(4, 3)),
        ('small_nonuniform_downset', small,
         facet_family(4, [frozenset((0, 1)), frozenset((1, 2)), frozenset((3,))])),
        ('large_singles', large, cap_family(3, 1)),
        ('large_doubles', large, cap_family(3, 2)),
        ('cash_only', large, cap_family(3, 0)),
        ('full_menu', large, cap_family(3, 3)),
        ('zero_gap_with_inactive_events', [small[0], no_trade, no_trade], cap_family(3, 1)),
    ]
    with localcontext() as ctx:
        ctx.prec = 80
        results = [check(*fixture) for fixture in fixtures]
    print(json.dumps(dict(status='all exact identities and bound checks passed',
                          fixtures=results), indent=2))


if __name__ == '__main__':
    main()
