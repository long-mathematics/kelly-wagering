"""Exact rational fixtures for the second independent-singles research pass."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * x * determinant([row[:j] + row[j+1:] for row in a[1:]])
               for j, x in enumerate(a[0]))


def derivative(g, odds):
    rows = []
    for bits in product((0, 1), repeat=4):
        p = prod((o if b else 1) / (1 + o) for o, b in zip(odds, bits))
        rows.append(((1,) + bits, p, 1 + sum(b * a for b, a in zip(bits, g))))
    h = sum(p/x for _, p, x in rows)
    q = [sum(p*d[j]/(h*x) for d, p, x in rows) for j in range(5)]
    assert q[0] == 1 and h*(1 + sum(a*b for a,b in zip(q[1:],g))) == 1
    for cost in q[1:]:
        losing_quote = 1 - cost/2
        assert 0 < 1-cost < losing_quote < 1 and cost+losing_quote > 1
    gram = [[sum(p*d[i]*d[j]/x**2 for d,p,x in rows) for j in range(5)] for i in range(5)]
    determinant_gram = determinant(gram)
    assert determinant_gram > 0
    cofactor = -determinant([row[:1]+row[2:] for row in gram[:4]])
    return -q[1]*q[4]*h*h*cofactor/determinant_gram


def cross_price_fixture():
    g = tuple(map(F, (F(1,8), 32, 32, 128)))
    odds = tuple(map(F, (1, 16, 16, F(1,16))))
    response = derivative(g, odds)
    print("Q9 cross-price derivative", float(response), response)
    assert -F(4,10**7) < response < -F(3,10**7)


def subsets(n, cap):
    for size in range(cap+1):
        yield from combinations(range(n), size)


def parlay_fixtures():
    edges = (F(1,5), F(1,7), F(1,9), F(1,11))
    n = len(edges)
    t = prod(edges)
    atoms = []
    for bits in product((0,1), repeat=n):
        signs = tuple(2*b-1 for b in bits)
        f = prod(1+e*y for e,y in zip(edges,signs))
        parity = prod(signs)
        w = f/(1+t*parity)
        wealth_from_holdings = 0
        for subset in subsets(n,n):
            rem = [i for i in range(n) if i not in subset]
            holding = (2**len(subset)*prod(1-edges[i] for i in rem)
                       *(prod(edges[i] for i in subset)-(-1)**len(rem)*t)/(1-t*t))
            assert holding > 0 if rem else holding == 0
            wealth_from_holdings += holding*prod(bits[i] for i in subset)
        assert wealth_from_holdings == w
        atoms.append((bits, signs, f, (1+t*parity)/2**n, w))
    assert sum(s*w for _, _, _, s, w in atoms) == 1
    for subset in subsets(n,n-1):
        mass = sum(s*prod(bits[j] for j in subset) for bits,_,_,s,_ in atoms)
        assert mass == F(1,2)**len(subset)
    for cap in range(n+1):
        variance = sum(prod(edges[j]**2 for j in subset)
                       for subset in subsets(n,n) if len(subset)>cap)
        residual = budget = 0
        for bits, signs, f, _, _ in atoms:
            projection = sum(prod(edges[j]*signs[j] for j in subset)
                             for subset in subsets(n,cap))
            from_tickets = 0
            for subset in subsets(n,cap):
                rem = [i for i in range(n) if i not in subset]
                holding = sum(prod(-edges[rem[j]] for j in choice)
                              for choice in subsets(len(rem),cap-len(subset)))
                assert holding > 0
                from_tickets += holding*prod(2*edges[j]*bits[j] for j in subset)
            assert from_tickets == projection
            residual += (f-projection)**2/2**n
            budget += projection/2**n
        assert residual == variance and budget == 1
    print("Parlay projection, viability, variance and exact all-edge optimum verified")


def resolvent_fixture():
    for m in range(3,12):
        tiny = F(1, 2**(m*m))
        from math import comb
        law = [(F(k,m)+b*tiny, F(comb(m-1,k),2**m))
               for k in range(m) for b in (0,1)]
        mu = sum(y*p for y,p in law)
        tail = sum(p/y for y,p in law if 0<y<mu/2)
        assert tail >= F(2)**(m*m-m)
        for z in (F(1,m), tiny):
            variance = sum(p*(y-mu)**2 for y,p in law)
            p0 = sum(p for y,p in law if y==0)
            remainder = (sum(p/(z+y) for y,p in law)-1/(z+mu)
                         -variance/(z+mu)**3-mu**3*p0/(z*(z+mu)**3))
            exact = sum(p*(mu-y)**3/((z+mu)**3*(z+y)) for y,p in law if y)
            assert remainder == exact
    print("Q5 exact atom removal and divergent near-zero residual tail verified")


def screening_fixture():
    p, q, candidate = F(1,4), F(1,2), F(2,5)
    lam = (q-p)/(q*(1-q))
    f = (1-lam*(1-q), 1+lam*q)
    masses = p/f[0], (1-p)/f[1]
    assert masses == (q,1-q)
    # Compare exp(4 B) and exp(4 delta) without approximating logarithms.
    assert f[0]*f[1]**3 > p/candidate*((1-p)/(1-candidate))**3
    print("Q6 exact strict exclusion and relaxed equality distribution verified")


def whitrow_fixture():
    low, high, p = F(4,5), F(19,15), F(2,3)
    spread = high-low
    def harmonic(z):
        return 1/(p/(low+z)+(1-p)/(high+z))
    for i in range(1,9):
        first, second = F(i,20), F(i+3,20)
        d1, d2 = harmonic(first)-harmonic(0), harmonic(second)-harmonic(0)
        delta = second/d2-first/d1
        bound = spread**2/(4*low**2*high)
        assert 0 < delta <= bound*(second-first) <= bound*(d2-d1)
    print("Whitrow pairwise spread bound verified on rational increments")


if __name__ == "__main__":
    cross_price_fixture()
    parlay_fixtures()
    resolvent_fixture()
    screening_fixture()
    whitrow_fixture()
