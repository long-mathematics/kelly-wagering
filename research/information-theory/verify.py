"""Regression checks for the information-theory research track (standard library only)."""
from fractions import Fraction as F
from itertools import product
from math import isclose, log
import random

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def kl(p, s):
    return sum(float(a)*log(float(a/b)) for a, b in zip(p, s))

def optimum(p, q):
    """Exact rational water filling, including ties and all price regimes."""
    if sum(q) <= 1:
        return F(0), tuple(p), tuple(q), tuple(a/b for a,b in zip(p,q))
    order = sorted(range(len(p)), key=lambda i: p[i]/q[i], reverse=True)
    active = []
    c = F(1)
    for i in order:
        if p[i] <= c*q[i]:
            break
        active.append(i)
        pa, qa = sum(p[j] for j in active), sum(q[j] for j in active)
        assert qa < 1
        c = (1-pa)/(1-qa)
    x = tuple(max(F(0), a-c*b) for a,b in zip(p,q))
    s = tuple(min(b, a/c) for a,b in zip(p,q))
    w = tuple(c+a/b for a,b in zip(x,q))
    return c,x,s,w

def close(a, b):
    assert isclose(a,b,rel_tol=1e-10,abs_tol=2e-12), (a,b)

def check(p,q):
    c,x,s,w = optimum(p,q)
    assert c+sum(x)==1 and all(a>=0 for a in x)
    assert sum(s)<=1 and all(0<a<=b for a,b in zip(s,q))
    assert tuple(a*b for a,b in zip(s,w))==p
    assert dot(s,w)==1
    g=dot(p, tuple(log(float(a)) for a in w))
    close(g,kl(p,s))
    if sum(q)>1:
        assert sum(s)==1 and c>0
        assert tuple(c*a+b for a,b in zip(s,x))==p
        a=[i for i,v in enumerate(x) if v>0]
        b=[i for i,v in enumerate(x) if v==0]
        assert all(s[i]==q[i] for i in a)
        assert c==(sum(p[i] for i in b))/(1-sum(q[i] for i in a))
        pp=tuple(p[i] for i in a)+(sum(p[i] for i in b),)
        qq=tuple(q[i] for i in a)+(1-sum(q[i] for i in a),)
        close(g,kl(pp,qq))
        t=tuple(v/sum(q) for v in q)
        rem=float(c)*kl(s,t)+sum(float(x[i])*log(float(q[i]/t[i])) for i in a)
        close(kl(p,t)-g,rem)
    return c,x,s,w

def test():
    p=tuple(F(v,100) for v in (45,35,12,8))
    q=tuple(F(v,100) for v in (30,30,40,30))
    c,x,s,w=check(p,q)
    assert c==F(1,2) and x==(F(3,10),F(1,5),F(0),F(0))
    assert s==tuple(F(v,100) for v in (30,30,24,16))
    assert sum(c*a+b for a,b in zip(q,x))==F(115,100)
    # Strict-overround exact tie at the threshold.
    c,x,s,w=check((F(3,4),F(1,8),F(1,8)),(F(1,2),F(1,4),F(3,4)))
    assert c==F(1,2) and x[1]==0 and s[1]==F(1,4)
    # Three pricing regimes and random positive rational cases.
    rng=random.Random(20261209)
    for _ in range(400):
        n=rng.randrange(2,10)
        raw=[rng.randrange(1,40) for _ in range(n)]
        p=tuple(F(a,sum(raw)) for a in raw)
        raw=[rng.randrange(1,40) for _ in range(n)]
        scale=rng.choice([F(3,4),F(1),F(5,4),F(2)])
        q=tuple(scale*F(a,sum(raw)) for a in raw)
        check(p,q)
        h=tuple(F(1,n) for _ in range(n))
        _,_,sp,wp=optimum(p,q)
        _,_,sh,wh=optimum(h,q)
        regret=dot(p,tuple(log(float(a/b)) for a,b in zip(wp,wh)))
        close(regret,kl(p,h)-(kl(p,sh)-kl(p,sp)))
        assert -2e-12<=regret<=kl(p,h)+2e-12
        # General certificate on a nonoptimal, positive cash portfolio.
        cash=F(1,3)
        stakes=tuple((1-cash)*a for a in h)
        wealth=tuple(cash+a/b for a,b in zip(stakes,q))
        m=dot(sp,wealth)
        assert 0<m<=1
        r=tuple(a*b/m for a,b in zip(sp,wealth))
        close(kl(p,sp)-dot(p,tuple(log(float(a)) for a in wealth)),kl(p,r)-log(float(m)))
    q=(F(3,5),F(3,5))
    prior=(F(1,2),F(1,2))
    for a in (F(11,20),F(7,10)):
        p=(a,1-a)
        _,_,s,w=check(p,q)
        _,_,s0,w0=check(prior,q)
        info=kl(p,prior)
        gain=kl(p,s)
        close(info-gain,kl(p,s0)-kl(p,s))
        assert 0<=gain+1e-12<=info+2e-12
        if a==F(11,20):
            assert w==w0
        else:
            assert 0<gain<info
            print(f"Figure example: information {info:.5f}, growth {gain:.5f}, loss {info-gain:.5f} nats")
    p1=(F(7,10),F(3,10)); p2=(F(4,5),F(1,5))
    _,_,s1,w1=check(p1,q); _,_,s2,w2=check(p2,q)
    p=tuple(a*b for a,b in product(p1,p2))
    s=tuple(a*b for a,b in product(s1,s2))
    w=tuple(a*b for a,b in product(w1,w2))
    assert tuple(a*b for a,b in zip(s,w))==p
    assert dot(s,w)==1
    close(kl(p,s),kl(p1,s1)+kl(p2,s2))
    print("Information-theory regression checks passed (400 rational markets and exact examples).")

if __name__=="__main__":
    test()
