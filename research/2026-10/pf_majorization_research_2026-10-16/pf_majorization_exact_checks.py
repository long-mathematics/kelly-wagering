#!/usr/bin/env python3
"""Exact finite regressions for the 2026-10-16 PF/majorization research note.

These examples check algebra and polyhedral certificates, not the universal
quantifiers in the theorems. Run with Python 3 and SymPy installed.
"""
from __future__ import annotations
from itertools import combinations, permutations
from pathlib import Path
import json
import sympy as sp

R = sp.Rational


def subsets(n: int):
    return range(1 << n)


def row(mask: int, n: int):
    return tuple(sp.Integer(bool(mask & (1 << i))) for i in range(n))


def vertices(n: int, caps: dict[int, sp.Rational]):
    """Enumerate vertices of a bounded subset-cap polytope using exact algebra."""
    inequalities = [(row(mask, n), cap) for mask, cap in caps.items()]
    inequalities += [(tuple(-int(i == j) for i in range(n)), sp.Integer(0))
                     for j in range(n)]
    out = set()
    for selected in combinations(inequalities, n):
        matrix = sp.Matrix([v for v, _ in selected])
        if matrix.det() == 0:
            continue
        x = tuple(matrix.inv() * sp.Matrix([b for _, b in selected]))
        if all(sum(v[i] * x[i] for i in range(n)) <= b for v, b in inequalities):
            out.add(x)
    if not out:
        raise ValueError("No vertices found; the supplied test polytope may be invalid.")
    return sorted(out)


def ranks(n: int, verts):
    return {mask: max(sum(x[i] for i in range(n) if mask & (1 << i))
                      for x in verts) for mask in subsets(n)}


def submodular_violations(n: int, rank):
    return [(a, b, rank[a] + rank[b], rank[a | b] + rank[a & b])
            for a in subsets(n) for b in subsets(n)
            if rank[a] + rank[b] < rank[a | b] + rank[a & b]]


def greedy_points(n: int, rank):
    result = []
    for order in permutations(range(n)):
        x = [sp.Integer(0)] * n
        prefix = 0
        for i in order:
            nxt = prefix | (1 << i)
            x[i] = rank[nxt] - rank[prefix]
            prefix = nxt
        result.append(tuple(x))
    return result


def serialize_rank(rank):
    return {str(k): str(v) for k, v in rank.items()}


def main():
    n = 3
    # Fixed-price crossing family which IS a polymatroid.
    caps = {mask: {1: R(2, 5), 2: R(7, 10), 3: R(1)}[mask.bit_count()]
            for mask in range(1, 8)}
    verts = vertices(n, caps)
    rank = ranks(n, verts)
    assert not submodular_violations(n, rank)
    assert all(x in verts for x in greedy_points(n, rank))
    shadow = (R(2, 5), R(3, 10), R(3, 10))
    p = (R(3, 5), R(1, 4), R(3, 20))
    wealth = tuple(p[i] / shadow[i] for i in range(n))
    assert wealth == (R(3, 2), R(5, 6), R(1, 2))
    cash, singleton_increment, pair_increment = R(1, 2), R(2, 3), R(1, 3)
    assert cash + R(2, 5)*singleton_increment + R(7, 10)*pair_increment == 1
    assert tuple(cash + singleton_increment*int(i == 0) + pair_increment*int(i < 2)
                 for i in range(n)) == wealth
    assert sum(shadow[i]*wealth[i] for i in range(n)) == 1

    # Crossing-only family: an exact obstruction to all-utility invariance.
    caps_bad = {7: R(1), 3: R(3, 4), 6: R(3, 4)}
    verts_bad = vertices(n, caps_bad)
    rank_bad = ranks(n, verts_bad)
    violations = submodular_violations(n, rank_bad)
    assert rank_bad[3] + rank_bad[6] == R(3, 2)
    assert rank_bad[7] + rank_bad[2] == R(7, 4)
    assert violations
    s_bad = (R(1, 4), R(1, 2), R(1, 4))
    w_bad = (R(4, 5), R(6, 5), R(4, 5))
    p_bad = tuple(s_bad[i]*w_bad[i] for i in range(n))
    assert p_bad == (R(1, 5), R(3, 5), R(1, 5))
    assert sum(p_bad) == 1
    # gamma = 1/2: normalized common-shadow power candidate is infeasible.
    z_norm = sum(s_bad[i]*w_bad[i]**2 for i in range(n))
    z = tuple(w**2/z_norm for w in w_bad)
    transformed_cash = z[0] + z[2] - z[1]
    assert z == (R(8, 13), R(18, 13), R(8, 13))
    assert transformed_cash == -R(2, 13)

    # Exact packing instance for the approximate-universality factor.
    C = sp.Matrix([[1, 1, 0], [0, 2, 1]])
    x = sp.Matrix([R(2, 3), R(1, 3), R(1, 3)])
    y = sp.Matrix([R(1, 3), R(2, 3)])
    s = C.T*y
    p_pack = sp.Matrix([s[i]*x[i] for i in range(n)])
    assert C*x == sp.ones(2, 1) and sum(p_pack) == 1
    levels = sorted(set(x), reverse=True)
    betas = []
    for level in levels:
        indices = [i for i in range(n) if x[i] >= level]
        mass = sum(s[i] for i in indices)
        loads = [sum(C[k, i] for i in indices) for k in range(C.rows)]
        betas.append(max(loads)/mass)
    assert betas == [R(3), R(9, 8)]

    report = {
        "status": "All assertions passed; exact finite regressions, not proofs by testing.",
        "universal_crossing_example": {
            "vertex_count": len(verts), "rank": serialize_rank(rank),
            "submodularity_violations": 0,
            "shadow": list(map(str, shadow)), "probabilities": list(map(str, p)),
            "log_wealth": list(map(str, wealth)),
            "all_six_greedy_points_feasible": True,
        },
        "nonuniversal_crossing_example": {
            "vertex_count": len(verts_bad), "rank": serialize_rank(rank_bad),
            "explicit_violation": "r({1,2})+r({2,3})=3/2 < 7/4=r({1,2,3})+r({2})",
            "normalized_gamma_half_candidate": list(map(str, z)),
            "required_cash": str(transformed_cash),
        },
        "packing_factor_example": {
            "p": list(map(str, p_pack)), "log_x": list(map(str, x)),
            "shadow": list(map(str, s)), "beta": str(max(betas)),
            "upper_level_factors": list(map(str, betas)),
        },
        "sympy_version": sp.__version__,
    }
    destination = Path(__file__).with_name("pf_majorization_exact_checks.json")
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
