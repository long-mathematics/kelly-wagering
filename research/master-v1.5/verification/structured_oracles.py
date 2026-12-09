"""Reference algebraic kernels for fixed-dividend top-k and WPS markets.

Supports exact Fraction inputs. These are expectation/derivative kernels, not an
end-to-end Kelly optimizer or a certified quadrature package. No source files
from older checkpoints have been modified.
"""
from __future__ import annotations
from itertools import combinations
from math import prod


def subsets(items, k=None):
    items=tuple(items)
    for r in range(min(len(items),len(items) if k is None else k)+1):
        yield from combinations(items,r)


def coarsen(prob, active):
    active=set(active); out={}
    for S,p in prob.items():
        T=tuple(i for i in S if i in active)
        out[T]=out.get(T,0)+p
    return out


def marginals(prob):
    out={}
    for S,p in prob.items():
        for T in subsets(S): out[T]=out.get(T,0)+p
    return out


def direct_scores(prob,c,g):
    scores=[0]*len(g); cash=0
    for S,p in prob.items():
        w=c+sum(g[i] for i in S)
        if w<=0 and p: raise ValueError('positive-mass state has nonpositive wealth')
        if not p: continue
        s=p/w; cash+=s
        for i in S: scores[i]+=s
    return cash,scores


def coarse_derivatives(cells,c,g,active,direction=None):
    """Ambient (cash, payoff increments) gradient and optional Hessian-vector."""
    A=tuple(active); grad=[0]*(len(A)+1); hv=[0]*len(grad)
    loc={j:i+1 for i,j in enumerate(A)}
    for T,p in cells.items():
        if not p:continue
        idx=[0]+[loc[i] for i in T]; w=c+sum(g[i] for i in T)
        if w<=0:raise ValueError('nonpositive occupied-cell wealth')
        for j in idx:grad[j]+=p/w
        if direction is not None:
            z=sum(direction[j] for j in idx)
            for j in idx:hv[j]-=p*z/(w*w)
    return grad,hv


def inverse_differences(c,g,A,k):
    if c<=0:raise ValueError('finite-difference representation requires positive cash')
    result={}
    for T in subsets(A,k):
        result[T]=sum((-1)**(len(T)-len(U))/(c+sum(g[i] for i in U)) for U in subsets(T))
    return result


def sparse_inactive_scores(M,c,g,A,k):
    A=tuple(sorted(A)); n=len(g)
    dif=inverse_differences(c,g,A,k-1)
    return {v:sum(M.get(tuple(sorted(T+(v,))),0)*val for T,val in dif.items())
            for v in range(n) if v not in A}


def log_coefficient_ledger(M,c,g,A,k):
    """Formal coefficients of log(w), avoiding numerical logarithms."""
    if c<=0:raise ValueError('positive cash required')
    out={}
    for T in subsets(A,k):
        for U in subsets(T):
            w=c+sum(g[i] for i in U)
            out[w]=out.get(w,0)+(-1)**(len(T)-len(U))*M.get(T,0)
    return {w:p for w,p in out.items() if p}


def elementary(a,k):
    if k<0:return 0
    E=[1]+[0]*k
    for x in a:
        for j in range(k,0,-1):E[j]+=x*E[j-1]
    return E[k]


def rank_one_cells(pi,A,k):
    A=tuple(sorted(A)); B=[j for j in range(len(pi)) if j not in A]
    Z=elementary(pi,k)
    if Z<=0:raise ValueError('zero normalization')
    eb=[1]+[0]*k
    for j in B:
        for r in range(k,0,-1):eb[r]+=pi[j]*eb[r-1]
    return {T:prod(pi[j] for j in T)*eb[k-len(T)]/Z
            for T in subsets(A,k) if 0<=k-len(T)<=len(B)}


def rank_one_inactive(pi,c,g,A,k):
    """O(nk + sum_{r<k} r C(m,r)) exact arithmetic; c>0 convention."""
    if c<=0:raise ValueError('use occupied-cell formula at zero cash')
    A=tuple(sorted(A)); B=[j for j in range(len(pi)) if j not in A]
    Z=elementary(pi,k)
    E=[1]+[0]*k
    for j in B:
        for r in range(k,0,-1): E[r]+=pi[j]*E[r-1]
    fr=[0]*k
    for T in subsets(A,k-1): fr[len(T)]+=prod(pi[j] for j in T)/(c+sum(g[j] for j in T))
    out={}
    for v in B:
        leave=[1]
        for d in range(1,k):leave.append(E[d]-pi[v]*leave[-1])
        out[v]=pi[v]/Z*sum(fr[r]*leave[k-1-r] for r in range(k))
    return out


def esp_value_grad_hvp(a,k,v=None):
    """Forward/reverse elementary-symmetric DP, O(nk) time and storage.

    Returns e_k, its gradient in a, and its Hessian applied to v. The primal
    recurrence uses nonnegative additions when a>=0; tangents may be signed.
    """
    n=len(a)
    if not 0<=k<=n:raise ValueError('require 0<=k<=n')
    if v is None:v=[0]*n
    if len(v)!=n:raise ValueError('direction size')
    es=[[1]+[0]*k]; ts=[[0]*(k+1)]
    for x,dx in zip(a,v):
        E,T=es[-1],ts[-1]
        es.append([E[0]]+[E[j]+x*E[j-1] for j in range(1,k+1)])
        ts.append([T[0]]+[T[j]+dx*E[j-1]+x*T[j-1] for j in range(1,k+1)])
    b=[0]*k+[1]; db=[0]*(k+1); grad=[0]*n; hv=[0]*n
    for i in range(n-1,-1,-1):
        E,T=es[i],ts[i]
        grad[i]=sum(b[j]*E[j-1] for j in range(1,k+1))
        hv[i]=sum(db[j]*E[j-1]+b[j]*T[j-1] for j in range(1,k+1))
        b,db=([b[j]+(a[i]*b[j+1] if j<k else 0) for j in range(k+1)],
              [db[j]+(v[i]*b[j+1]+a[i]*db[j+1] if j<k else 0) for j in range(k+1)])
    return es[-1][k],grad,hv


def distinct3_ie(a):
    """Inclusion-exclusion kernel. a[i]=(weight for rank1,rank2,rank3)."""
    U=[x[0] for x in a]; V=[x[1] for x in a]; T=[x[2] for x in a]
    return (sum(U)*sum(V)*sum(T)-sum(u*v for u,v in zip(U,V))*sum(T)
            -sum(u*t for u,t in zip(U,T))*sum(V)-sum(v*t for v,t in zip(V,T))*sum(U)
            +2*sum(u*v*t for u,v,t in zip(U,V,T)))


def distinct3_value_grad_hvp(a,v=None):
    """Eight-mask injective assignment DP: O(n*3*8), including gradient/HVP.

    One horse is assigned to at most one of three ranks. With nonnegative input
    weights the primal recurrence has no subtractive inclusion-exclusion.
    """
    n=len(a)
    if n<3 or any(len(x)!=3 for x in a):raise ValueError('n>=3, three weights each')
    if v is None:v=[[0]*3 for _ in a]
    if len(v)!=n or any(len(x)!=3 for x in v):raise ValueError('direction size')
    es=[[1]+[0]*7]; ts=[[0]*8]
    for x,dx in zip(a,v):
        E,T=es[-1],ts[-1]; N=E.copy(); D=T.copy()
        for m in range(8):
            for j in range(3):
                bit=1<<j
                if m&bit:
                    N[m]+=x[j]*E[m^bit]
                    D[m]+=dx[j]*E[m^bit]+x[j]*T[m^bit]
        es.append(N); ts.append(D)
    b=[0]*7+[1]; db=[0]*8; grad=[[0]*3 for _ in a]; hv=[[0]*3 for _ in a]
    for i in range(n-1,-1,-1):
        E,T=es[i],ts[i]; nb=b.copy(); nd=db.copy()
        for m in range(8):
            for j in range(3):
                bit=1<<j
                if not m&bit:
                    mm=m|bit
                    grad[i][j]+=b[mm]*E[m]
                    hv[i][j]+=db[mm]*E[m]+b[mm]*T[m]
                    nb[m]+=a[i][j]*b[mm]
                    nd[m]+=v[i][j]*b[mm]+a[i][j]*db[mm]
        b,db=nb,nd
    return es[-1][7],grad,hv


def coarsen_from_marginals(M,A,k):
    """O(2^k sum_{r<=k} C(m,r)) arithmetic; exact inversion.

    With approximate marginals this can suffer cancellation; do not silently
    clip inconsistent negative cell probabilities and call the result exact.
    """
    A=tuple(sorted(A));out={T:0 for T in subsets(A,k)}
    for V in subsets(A,k):
        for T in subsets(V):out[T]+=(-1)**(len(V)-len(T))*M.get(V,0)
    return {T:p for T,p in out.items() if p}


def linear_esp_gradient(a,weights):
    """Gradient of sum_j weights[j]*e_j(a), O(nk); no subtraction for a,w>=0."""
    k=len(weights)-1;es=[[1]+[0]*k]
    for x in a:
        E=es[-1];es.append([E[0]]+[E[j]+x*E[j-1] for j in range(1,k+1)])
    b=list(weights);grad=[0]*len(a)
    for i in range(len(a)-1,-1,-1):
        grad[i]=sum(b[j]*es[i][j-1] for j in range(1,k+1))
        b=[b[j]+(a[i]*b[j+1] if j<k else 0) for j in range(k+1)]
    return grad


def rank_one_inactive_reverse(pi,c,g,A,k):
    if c<=0:raise ValueError('positive cash convention')
    A=tuple(sorted(A));B=[i for i in range(len(pi)) if i not in A]
    fr=[0]*k
    for T in subsets(A,k-1):fr[len(T)]+=prod(pi[j] for j in T)/(c+sum(g[j] for j in T))
    weights=[0]+[fr[k-j] for j in range(1,k+1)]
    grad=linear_esp_gradient([pi[j] for j in B],weights);Z=elementary(pi,k)
    return {j:pi[j]*grad[i]/Z for i,j in enumerate(B)}


def normalized_gap_bound(q,c,g,cash_score,indicator_scores):
    """Rational upper bound L-1 on normalized-candidate log-growth regret."""
    if len(q)!=len(g) or len(q)!=len(indicator_scores):raise ValueError('length mismatch')
    if c<0 or any(x<0 for x in g) or any(x<=0 for x in q):raise ValueError('invalid portfolio')
    cost=c+sum(x*y for x,y in zip(q,g))
    if cost<=0:raise ValueError('zero cost')
    L=cost*max([cash_score]+[x/y for x,y in zip(indicator_scores,q)])
    if L<1:raise ValueError('inconsistent scores: normalized maximum below one')
    return L-1
