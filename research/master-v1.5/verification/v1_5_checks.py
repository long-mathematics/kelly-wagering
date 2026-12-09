"""Fresh v1.5 mathematical regressions. Run from any working directory.

Exact tests use Fraction or symbolic identities. Floating/high-precision tests
are diagnostics, not interval certificates. There are no runtime benchmarks or
end-to-end optimization-speed claims in this suite.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import combinations,permutations
from math import prod
from pathlib import Path
import sys,random,json,platform
import sympy as sp
import mpmath as mp
from structured_oracles import *
from counterexample import verify,serial

SEED=2026101605
rng=random.Random(SEED)
report={'seed':SEED,'environment':{'python':platform.python_version(),'sympy':sp.__version__,
                                 'mpmath':mp.__version__},'counts':{},'diagnostics':{},
        'limitations':['No old verification scripts were available or rerun.',
                       'No end-to-end fast optimizer or quadrature certifier is implemented.',
                       'Exact kernel tests establish these instances, not universal complexity.',
                       'mpmath calculations are high-precision diagnostics, not interval bounds.']}

def rr(pos=True):return F(rng.randint(1 if pos else -8,12),rng.randint(1,13))

def direct_ledger(P,c,g):
    out={}
    for S,p in P.items():
        w=c+sum(g[i] for i in S);out[w]=out.get(w,0)+p
    return out

# Arbitrary dependent top-k: exact formal-log identities, all inactive scores,
# ambient gradients/HVP, and budget-eliminated derivatives.
for trial in range(72):
    k=2+trial%3;n=k+2+trial%4
    states=list(combinations(range(n),k));raw=[rng.randint(1,50) for _ in states];Z=sum(raw)
    P={s:F(p,Z) for s,p in zip(states,raw)}
    m=trial%(n+1);A=tuple(sorted(rng.sample(range(n),m)));c=rr()
    g=[rr() if j in A else F(0) for j in range(n)]
    M=marginals(P);cells=coarsen(P,A)
    assert coarsen_from_marginals(M,A,k)==cells
    assert log_coefficient_ledger(M,c,g,A,k)==direct_ledger(P,c,g)
    cash,ds=direct_scores(P,c,g)
    qtest=[rr() for _ in range(n)]
    assert normalized_gap_bound(qtest,c,g,cash,ds)>=0
    fi=sparse_inactive_scores(M,c,g,A,k)
    assert all(fi[v]==ds[v] for v in fi)
    d=[rr(False) for _ in range(m+1)]
    gr,hv=coarse_derivatives(cells,c,g,A,d)
    assert gr==[cash]+[ds[i] for i in A]
    hcheck=[F(0)]*(m+1)
    for S,p in P.items():
        b=[1]+[int(i in S) for i in A]
        w=c+sum(g[i] for i in S);dw=sum(a*z for a,z in zip(b,d))
        for j in range(m+1):hcheck[j]-=p*b[j]*dw/w**2
    assert hv==hcheck
    # Nonnegative coarsening remains valid at c=0 when A hits every outcome.
    if n-m<k:
        cg,ch=coarse_derivatives(cells,F(0),g,A,d)
        cs,cd=direct_scores(P,F(0),g)
        assert cg==[cs]+[cd[i] for i in A]
report['counts']['arbitrary_topk_exact_fixtures']=72

# Product-weight top-k: cells, all inactive scores, and forward/reverse kernel.
for trial in range(48):
    k=2+trial%3;n=k+2+trial%3;pi=[rr() for _ in range(n)]
    states=list(combinations(range(n),k));Z=elementary(pi,k)
    P={S:prod(pi[i] for i in S)/Z for S in states}
    A=tuple(sorted(rng.sample(range(n),trial%(n+1))));c=rr()
    g=[rr() if i in A else F(0) for i in range(n)]
    assert rank_one_cells(pi,A,k)==coarsen(P,A)
    cs,ds=direct_scores(P,c,g)
    got=rank_one_inactive(pi,c,g,A,k)
    assert all(v==ds[j] for j,v in got.items())
    assert got==rank_one_inactive_reverse(pi,c,g,A,k)
    a=[rr() for _ in range(n)];v=[rr(False) for _ in range(n)]
    val,grad,hv=esp_value_grad_hvp(a,k,v)
    gv=[F(0)]*n;hh=[F(0)]*n
    assert val==sum(prod(a[i] for i in S) for S in states)
    for S in states:
        for i in S:
            gv[i]+=prod(a[j] for j in S if j!=i)
            for j in S:
                if j!=i:hh[i]+=v[j]*prod(a[l] for l in S if l not in (i,j))
    assert grad==gv and hv==hh
report['counts']['rank_one_topk_exact_fixtures']=48

# WPS distinct-rank kernels; value, gradient and Hessian-vector are compared
# against independent ordered-state enumeration in exact rational arithmetic.
for trial in range(36):
    n=3+trial%5;a=[[rr() for _ in range(3)] for _ in range(n)]
    v=[[rr(False) for _ in range(3)] for _ in range(n)]
    val,grad,hv=distinct3_value_grad_hvp(a,v)
    brute=F(0);gg=[[F(0)]*3 for _ in a];hh=[[F(0)]*3 for _ in a]
    for s in permutations(range(n),3):
        brute+=prod(a[s[r]][r] for r in range(3))
        for r in range(3):
            gg[s[r]][r]+=prod(a[s[t]][t] for t in range(3) if t!=r)
            for t in range(3):
                if t!=r:hh[s[r]][r]+=v[s[t]][t]*prod(a[s[u]][u] for u in range(3) if u not in(r,t))
    assert val==brute==distinct3_ie(a) and grad==gg and hv==hh
report['counts']['wps_exact_kernel_fixtures']=36

# Demonstrate exact zero-cash coverage, and reject undefined finite differences.
P={S:F(1,6) for S in combinations(range(4),2)};g=[F(1),F(2),F(3),F(0)]
cs,ds=direct_scores(P,F(0),g)
assert min(sum(g[i] for i in S) for S in P)==1
try:sparse_inactive_scores(marginals(P),F(0),g,[0,1,2],2)
except ValueError:pass
else:raise AssertionError('zero-cash finite difference was not rejected')
report['counts']['zero_cash_explicit_regression']=1
# Strict overround top-k does not guarantee positive cash (four horses, k=2).
P={S:(F(1,33) if 3 in S else F(10,33)) for S in combinations(range(4),2)}
q=[F(11,20)]*3+[F(1,2)];g=[F(20,33)]*3+[F(0)]
cs,ds=direct_scores(P,F(0),g)
assert sum(q)==F(43,20)>2 and cs==F(9,10)<1
assert ds[:3]==q[:3] and ds[3]==F(3,20)<q[3]
assert sum(qi*gi for qi,gi in zip(q,g))==1
report['counts']['strict_overround_zero_cash_exact_counterexample']=1

# Symbolic two-horse equation: polynomial degree three and additive wealth.
u,a,b,p00,p10,p01,p11=sp.symbols('u a b p00 p10 p01 p11')
q00=1-a-b+u
N=sp.expand(p11*q00*(a-u)*(b-u)+p00*u*(a-u)*(b-u)
            -p10*u*q00*(b-u)-p01*u*q00*(a-u))
assert sp.degree(N,u)==3
assert sp.expand(N).coeff(u,3)==p00+p10+p01+p11
# Exact rational example from the first answer.
P={S:F(v,400) for S,v in zip(combinations(range(4),2),[150,33,33,50,50,84])}
q=[F(2,5),F(1,2),F(3,5),F(3,5)];g=[F(1,2),F(2,5),F(0),F(0)];c=F(3,5)
h,ds=direct_scores(P,c,g)
assert c+sum(a*b for a,b in zip(q,g))==1 and h==1
assert ds[:2]==q[:2] and ds[2:]==[F(11,20)]*2
report['counts']['two_horse_symbolic_and_rational_fixtures']=2

# One-horse nested WPS: exact power transforms with r=1,2,3,4.
# Belief probabilities arise from positive ordered four-horse states.
s=[F(1,10),F(1,5),F(3,10),F(2,5)]
w=[F(2),F(3,2),F(1),F(1,2)];p=[si*wi for si,wi in zip(s,w)]
q=[s[0],s[0]+s[1],sum(s[:3])]
assert sum(p)==1
for power in [1,2,3,4]:
    N=sum(si*wi**power for si,wi in zip(s,w));ww=[wi**power/N for wi in w]
    c=ww[3];inc=[ww[0]-ww[1],ww[1]-ww[2],ww[2]-ww[3]]
    assert min(inc)>0 and c>0 and c+sum(qi*gi for qi,gi in zip(q,inc))==1
    # Common-shadow marginal utility: ww^(-1/power) is proportional to 1/w.
    assert all(ww[i]/ww[j]==(w[i]/w[j])**power for i in range(4) for j in range(4))
report['counts']['nested_wps_exact_power_implementations']=4

# Four-point obstruction; quadratic and cubic powers give exact strict signs.
for trial in range(24):
    u,a,b=rr(),rr(),rr()
    for r in [2,3]:assert (u+a+b)**r+u**r>(u+a)**r+(u+b)**r
report['counts']['four_point_exact_power_checks']=48

# Full counterexample: old residual-only report replaced with exact certificate.
ce=verify();Path(__file__).with_name('greedy_counterexample_certificate.json').write_text(json.dumps(serial(ce),indent=2)+'\n')
report['counts']['greedy_path_exact_certificates']=1
report['diagnostics']['greedy_stage_134_contraction_upper']=float(ce['stages']['horses_1_3_4']['contraction_lipschitz_upper'])
report['diagnostics']['greedy_stage_134_center_shift_upper']=float(ce['stages']['horses_1_3_4']['center_shift_upper'])

# High precision Frullani/Laplace checks against finite sums, including c=0 with
# positive min wealth. These are diagnostic integrations, NOT certified bounds.
mp.mp.dps=65
num=[]
for k,n,c in [(2,5,mp.mpf('0.35')),(3,6,mp.mpf('0.2')),(2,4,mp.mpf('0'))]:
    pi=[mp.mpf(i+1)/7 for i in range(n)]
    g=[mp.mpf(i+1)/5 for i in range(n)]
    if c==0:g[-1]=mp.mpf(0)
    Z=elementary(pi,k);states=list(combinations(range(n),k))
    P={S:prod(pi[i] for i in S)/Z for S in states}
    F0=lambda t:mp.exp(-c*t)*elementary([pi[i]*mp.exp(-g[i]*t) for i in range(n)],k)/Z
    direct=sum(p*mp.log(c+sum(g[i] for i in S)) for S,p in P.items())
    # At t=0 use the removable singularity E(W)-1.
    EW=sum(p*(c+sum(g[i] for i in S)) for S,p in P.items())
    fun=lambda t:(mp.exp(-t)-F0(t))/t if t else EW-1
    est=mp.quad(fun,[0,1,5,mp.inf])
    cash=mp.quad(F0,[0,1,5,mp.inf])
    cash0=sum(p/(c+sum(g[i] for i in S)) for S,p in P.items())
    err=max(abs(est-direct),abs(cash-cash0))
    assert err<mp.mpf('1e-50')
    num.append({'k':k,'n':n,'cash':str(c),'max_error':mp.nstr(err,12)})
report['counts']['high_precision_topk_integrations']=3
report['diagnostics']['topk_integrations']=num

# High precision nested law regret and dual decomposition, with explicit domains.
P=[mp.mpf('.2'),mp.mpf('.3'),mp.mpf('.3'),mp.mpf('.2')]
Q=[mp.mpf('.1'),mp.mpf('.2'),mp.mpf('.3'),mp.mpf('.4')]
Ph=[mp.mpf('.21'),mp.mpf('.30'),mp.mpf('.30'),mp.mpf('.19')]
reg=sum(P[i]*mp.log((P[i]/Q[i])/(Ph[i]/Q[i])) for i in range(4))
kl=sum(P[i]*mp.log(P[i]/Ph[i]) for i in range(4))
assert abs(reg-kl)<mp.mpf('1e-60')
report['counts']['high_precision_regret_identity']=1

path=Path(__file__).with_name('v1_5_results.json')
path.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
