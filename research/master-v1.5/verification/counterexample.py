"""Exact rational verification of the four-horse greedy-pruning counterexample.

No approximate optimizer is used for the proof.  A one-dimensional rational
bracket and a rational contraction enclosure certify the intermediate optima.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
import sympy as sp

@dataclass(frozen=True)
class I:
    lo: F
    hi: F
    def __post_init__(self):
        if self.lo > self.hi: raise ValueError('invalid interval')
    @staticmethod
    def of(x): return x if isinstance(x,I) else I(F(x),F(x))
    def __add__(self,o):
        o=I.of(o); return I(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo)
    def __sub__(self,o): return self+-I.of(o)
    def __rsub__(self,o): return I.of(o)+-self
    def __mul__(self,o):
        o=I.of(o); v=[a*b for a in (self.lo,self.hi) for b in(o.lo,o.hi)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def inv(self):
        if self.lo<=0<=self.hi: raise ValueError('division interval contains zero')
        return I(1/self.hi,1/self.lo)
    def __truediv__(self,o): return self*I.of(o).inv()
    def __rtruediv__(self,o): return I.of(o)*self.inv()
    def absmax(self): return max(abs(self.lo),abs(self.hi))

def out(v: F, places: int=14, up=False):
    scale=10**places
    z=-((-v.numerator*scale)//v.denominator) if up else v.numerator*scale//v.denominator
    return str(F(z,scale))

def serial(v):
    if isinstance(v,F): return str(v)
    if isinstance(v,I): return {'lo':str(v.lo),'hi':str(v.hi),
                               'display_lo':out(v.lo),'display_hi':out(v.hi,up=True)}
    if isinstance(v,dict): return {str(k):serial(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)): return list(map(serial,v))
    return v

P={s:F(v,637) for s,v in zip(combinations(range(4),2),[25,500,50,20,2,40])}
Q=[F(1100,4641),F(814,10829),F(53,100),F(1594,10829)]

def scores(c,g):
    h={s:p/(c+sum(g[j] for j in s)) for s,p in P.items()}
    return sum(h.values()),[sum(v for s,v in h.items() if i in s) for i in range(4)]

def verify():
    assert sum(P.values())==1
    pi=[25,1,20,2]
    assert all(P[s]==F(pi[s[0]]*pi[s[1]],637) for s in P)
    assert sum(Q)==F(35321,35700)<2
    records={}
    h,d=scores(F(1),[F(0)]*4)
    vv=[d[i]-Q[i] for i in range(4)]
    assert vv[0]>0 and all(vv[0]>vv[j] for j in [1,2,3])
    records['cash']={'violations':vv,'entry':1}
    p1=sum(p for s,p in P.items() if 0 in s)
    c=(1-p1)/(1-Q[0]); g=[p1/Q[0]-c,F(0),F(0),F(0)]
    h,d=scores(c,g); vv=[d[i]-Q[i] for i in range(4)]
    assert h==1 and d[0]==Q[0] and c+sum(a*b for a,b in zip(Q,g))==1
    assert g[0]>0 and c>0 and vv[2]>0 and vv[2]>max(vv[1],vv[3])
    records['horse_1']={'cash':c,'increments':g,'violations':vv,'entry':3}
    # Two-active-horse coupling equation.  All four cells have positive mass.
    p00,p10,p01,p11=map(lambda n:F(n,637),[2,75,60,500])
    q1,q3=Q[0],Q[2]
    def eq(u):
        return p11/u+p00/(1-q1-q3+u)-p10/(q1-u)-p01/(q3-u)
    a=F('0.204000146273'); b=F('0.204000146274')
    assert eq(a)>0>eq(b) # eq strictly decreasing in the coupling interval
    for _ in range(70):
        m=(a+b)/2
        if eq(m)>0:a=m
        else:b=m
    u=I(a,b)
    ci=p00/(1-q1-q3+u)
    gi=[p10/(q1-u)-ci,I.of(0),p01/(q3-u)-ci,I.of(0)]
    mass,di=scores(ci,gi); vi=[di[i]-Q[i] for i in range(4)]
    assert ci.lo>0 and gi[0].lo>0 and gi[2].lo>0
    assert vi[3].lo>0 and vi[3].lo>vi[1].hi
    records['horses_1_3']={'sigma':u,'cash':ci,'increments':gi,'violations':vi,'entry':4}
    # Three-positive-increment, zero-cash restricted optimum.
    A=[0,2,3]
    z=[F('3.643522488868'),F('0.153858440786'),F('0.372799096160')]
    rad=F(1,10**8)
    zbox=[I(t-rad,t+rad) for t in z]
    def FJ(zz):
        gg=[F(0)]*4
        for k,j in enumerate(A): gg[j]=zz[k]
        hh,dd=scores(F(0),gg)
        ff=[dd[j]-Q[j] for j in A]
        JJ=[[-sum(P[s]/(sum(gg[l] for l in s))**2
                    for s in P if i in s and j in s) for j in A] for i in A]
        return ff,JJ,hh,dd
    ff,J0,_,_=FJ(z)
    C=sp.Matrix([[sp.Rational(v.numerator,v.denominator) for v in row] for row in J0]).inv()
    C=[[F(int(C[i,j].p),int(C[i,j].q)) for j in range(3)] for i in range(3)]
    gg=[I.of(0)]*4
    for k,j in enumerate(A):gg[j]=zbox[k]
    mass,di=scores(I.of(0),gg)
    Jbox=[[-sum(P[s]/((sum(gg[l] for l in s))*(sum(gg[l] for l in s)))
                for s in P if i in s and j in s) for j in A] for i in A]
    E=[[I.of(int(i==j))-sum(C[i][k]*Jbox[k][j] for k in range(3))
         for j in range(3)] for i in range(3)]
    lipschitz=max(sum(E[i][j].absmax() for j in range(3)) for i in range(3))
    shift=max(abs(sum(C[i][j]*ff[j] for j in range(3))) for i in range(3))
    assert lipschitz<1 and shift+lipschitz*rad<rad
    # z -> z-CF(z) is a strict contraction of the rational box into itself.
    # Banach gives a unique root. Euler gives its exact budget q.g=1.
    assert all(t.lo>0 for t in zbox)
    assert mass.hi<1 and di[1].lo>Q[1]
    records['horses_1_3_4']={'center':z,'radius':rad,'max_residual':max(map(abs,ff)),
       'contraction_lipschitz_upper':lipschitz,'center_shift_upper':shift,
       'maps_box_strictly_inside':True,'cash_score':mass,
       'horse_2_violation':di[1]-Q[1],'entry':2}
    # Final optimal portfolio is entirely rational.
    c=F(0); g=[F(15,4),F(1,2),F(0),F(1,2)]
    mass,d=scores(c,g)
    assert sum(a*b for a,b in zip(Q,g))==1
    assert all(d[j]==Q[j] for j in [0,1,3])
    assert d[2]==F(760,1911)<Q[2]
    assert mass==F(13922,32487)<1
    records['final']={'cash':c,'increments':g,'budget':F(1),'degrees':d,
                      'cash_score':mass,'pruned_horse':3,'horse_3_slack':Q[2]-d[2]}
    return {'proof_kind':'exact rational signs, scalar root bracket, Banach contraction enclosure',
            'prices':Q,'probabilities':P,'rank_one_parameters':pi,'sum_prices':sum(Q),
            'greedy_rule':'maximize raw degree minus payoff-unit quote; not relative score',
            'stages':records,
            'scope':'underround; no implication for strict-overround-only or different-entry conjectures'}

if __name__=='__main__':
    result=serial(verify())
    path=Path(__file__).with_name('greedy_counterexample_certificate.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'passed':True,'file':str(path),
                      'stage3_lipschitz_upper':out(F(result['stages']['horses_1_3_4']['contraction_lipschitz_upper']),up=True),
                      'stage3_shift_upper':out(F(result['stages']['horses_1_3_4']['center_shift_upper']),up=True)},indent=2))
