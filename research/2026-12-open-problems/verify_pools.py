"""Exact checks for the pool research pass. Run with standard Python 3."""
from fractions import Fraction as F
from itertools import combinations


def expected(probabilities, values):
    return sum(p * v for p, v in zip(probabilities, values))


def degrees(pairs, masses, n):
    return [sum(m for (s, m) in zip(pairs, masses) if i in s) for i in range(n)]


def check_greedy_place():
    pairs = list(combinations(range(6), 2))
    probabilities = [F(i, 365) for i in (6,192,4,36,4,11,3,48,3,9,9,9,1,29,1)]
    quotes = [F(28,81), F(20,81), F(20,81), F(99,100), F(28,81)+F(1,1000), F(99,100)]
    assert sum(probabilities) == 1 and min(probabilities) > 0
    assert sum(quotes) == F(85487,27000) > 2
    initial = degrees(pairs, probabilities, 6)
    winner = 2
    cash = (1-initial[winner]) / (1-quotes[winner])
    increment = initial[winner]/quotes[winner]-cash
    assert (cash,increment) == (F(2187,4453), F(91773,44530))
    stage_wealth = [cash + increment * (winner in s) for s in pairs]
    stage_shadow = [p / w for p,w in zip(probabilities,stage_wealth)]
    assert sum(stage_shadow) == 1
    second = degrees(pairs,stage_shadow,6)
    assert second[winner] == quotes[winner]
    for scores, entrant in ((initial, 2), (second, 4)):
        raw = [d-q for d,q in zip(scores,quotes)]
        relative = [d/q-1 for d,q in zip(scores,quotes)]
        for criterion in raw, relative:
            assert criterion[entrant] > max([0] + [v for j,v in enumerate(criterion) if j != entrant])
    for j in [3,5]:
        excluded_mass = min(quotes) * (1-initial[j])
        assert excluded_mass == F(1276,5913) and 1-excluded_mass < quotes[j]
    scale = F(81,365)
    increments = [scale*g for g in [3,2,8,0,0,0]]
    assert scale+expected(quotes,increments) == 1
    final = [scale+sum(increments[i] for i in pair) for pair in pairs]
    shadow = [p/w for p,w in zip(probabilities,final)]
    assert shadow == [F(i,81) for i in [1,16,1,9,1,1,1,16,1,1,1,1,1,29,1]]
    assert sum(shadow) == 1
    slack = [q-d for q,d in zip(quotes,degrees(pairs,shadow,6))]
    assert slack[:3] == [0]*3 and min(slack[3:]) > 0 and slack[4] == F(1,1000)


def check_primal_sweep():
    q1, q2 = F(2,5), F(9,10)
    c, g = F(4,5), F(1,2)
    assert c+q1*g == 1
    g = F(1,2)/q1-c
    cash_score = F(1,2)/(c+g)+F(1,2)/c
    d2 = F(1,6)/(c+g)+F(1,3)/c
    assert g == F(9,20) and d2 == F(11,20) < q2 and cash_score == F(41,40)
    assert 2*(cash_score-1)-(d2-q2)>0 and c+q1*g == F(49,50)
    w_lose, w_win = F(1,2)/(1-q1), F(1,2)/q1
    assert (c+g)/c == F(25,16) and w_win/w_lose == F(3,2)
    assert F(1,6)/w_win+F(1,3)/w_lose == F(8,15) < q2


def check_equilibrium():
    payout, cap = F(4,5), F(1,4)
    for t in (F(0),F(1,3),F(1)):
        d1 = F(3,16)+t/8
        d2 = d1+cap
        assert (d1+cap)/(d1+d2+cap) == F(1,2)
        assert payout*(1+d1/(d1+cap))-1 >= F(1,7)
    assert payout*F(5,8)/F(1,2) == 1


def check_pool_coordinates():
    H, D = F(3), F(4,5)
    a = [F(1,2), F(3,10), F(1,5)]
    x = [F(1,5), F(1,10), F(0)]
    T = sum(x)
    r = [(H*ai+xi)/(H+T) for ai,xi in zip(a,x)]
    probabilities = [F(3,5),F(3,10),F(1,10)]
    pairs = list(combinations(range(3),2))
    wealth = []
    for s in pairs:
        initial = 1-T+D*(H+T)*sum(x[i]/(H*a[i]+x[i]) for i in s)/2
        transformed = 1+D*H-(1-D)*T-D*H*sum(a[i]/r[i] for i in s)/2
        assert initial == transformed > 0
        wealth.append(initial)
    g = [D*H*a[i]*sum(p/w for p,w,s in zip(probabilities,wealth,pairs) if i in s)/(2*r[i]**2)
         for i in range(3)]
    eta = (1-D)*sum(p/w for p,w in zip(probabilities,wealth))
    m = max(g)
    C = H*(m-expected(g,a))
    for i in range(3):
        for t in [F(0),F(1,3),F(1)]:
            r_vertex = [(H*aj+t*(j==i))/(H+t) for j,aj in enumerate(a)]
            exact = expected(g,r_vertex)-eta*t
            upper = m-C/(H+t)-eta*t
            assert exact<=upper
            if g[i]==m:
                assert exact==upper


def check_profit_split():
    H, D, T = F(1,100), F(9,10), F(1,2)
    a = [F(4,5), F(1,200), F(39,200)]
    r = [F(1,4), F(1,4), F(1,2)]
    v = [1,-3,2]
    p = [F(998,1000), F(1,1000), F(1,1000)]
    assert sum(a) == sum(r) == sum(p) == 1 and sum(v) == 0
    assert all(ri>H*ai/(H+T) for ri,ai in zip(r,a))
    curvature = F(0)
    for S,probability in zip(combinations(range(3),2),p):
        s = sum(r[j] for j in S)
        ds = sum(v[j] for j in S)
        z = sum(a[j]/r[j] for j in S)
        dz = -sum(a[j]*v[j]/r[j]**2 for j in S)
        ddz = 2*sum(a[j]*v[j]**2/r[j]**3 for j in S)
        wealth = 1 + D*H - (1-D)*T - H*sum(a[j] for j in S) + H*(s-D)*z/2
        dw = H*(ds*z+(s-D)*dz)/2
        ddw = H*(2*ds*dz+(s-D)*ddz)/2
        assert s<D and wealth>0
        curvature += probability * (ddw/wealth - (dw/wealth)**2)
    assert curvature == F(94244906786598070754731413904204,2600014589237317464666711849871125) > 0
    return curvature


if __name__ == '__main__':
    for check in [check_greedy_place,check_primal_sweep,check_equilibrium,check_pool_coordinates,check_profit_split]:
        check()
        print(check.__name__ + " passed")
