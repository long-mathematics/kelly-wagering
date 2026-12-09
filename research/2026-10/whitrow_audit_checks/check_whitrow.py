import numpy as np
from itertools import product, combinations
from scipy.optimize import brentq, minimize, root


def single(p,pi):
    c=brentq(lambda c: np.minimum(pi,p/c).sum()-1,1e-12,1.0,xtol=1e-14)
    s=np.maximum(p-c*pi,0.)
    return c,s,p/(c+s/pi)


def singles(ps,pis):
    cs,ss,qs=zip(*(single(p,q) for p,q in zip(ps,pis)))
    states=np.array(list(product(*(range(len(p)) for p in ps))))
    P=np.prod(np.array([p[states[:,j]] for j,p in enumerate(ps)]),axis=0)
    labels=[(j,i) for j,s in enumerate(ss) for i in range(len(s)) if s[i]>1e-10]
    Z=np.array([(states[:,j]==i)/pis[j][i]-1. for j,i in labels]).T
    x0=np.array([ss[j][i] for j,i in labels]); x0=x0/(max(x0.sum(),.9)/.9)
    def f(x):
        w=1+Z@x
        return -np.dot(P,np.log(w)) if w.min()>0 else 1e100
    def grad(x):return -(Z.T@(P/(1+Z@x)))
    res=minimize(f,x0,jac=grad,bounds=[(0,None)]*len(labels),constraints={'type':'ineq','fun':lambda x:1-x.sum(),'jac':lambda x:-np.ones_like(x)},method='SLSQP',options={'ftol':1e-14,'maxiter':3000})
    rt=root(grad,res.x,jac=lambda x: Z.T@((P/(1+Z@x)**2)[:,None]*Z),tol=1e-11)
    x=rt.x
    assert x.min()>-1e-9 and x.sum()<1
    w=1+Z@x; Q=P/w
    q0=np.prod(np.array([q[states[:,j]] for j,q in enumerate(qs)]),axis=0)
    max_marg=max(np.max(np.abs(np.bincount(states[:,j],weights=Q,minlength=len(p))-qs[j])) for j,p in enumerate(ps))
    ind=np.array([ss[j][i] for j,i in labels])
    growth=np.dot(P,np.log(w)); vp=np.dot(P,np.log(P/q0))
    KL=np.dot(P,np.log(P/(q0*w)))
    bounds=[]
    for j in range(len(ps)):
        B=np.full(len(P),1-x.sum())
        for t,(k,i) in enumerate(labels):
            if k!=j:B+=x[t]*(states[:,k]==i)/pis[k][i]
        kap=cs[j]**2*(np.dot(P,1/B**2)-np.dot(P,1/B)**2)
        for t,(k,i) in enumerate(labels):
            if k==j: bounds.append((x[t]/ind[t],1/(1+kap)))
    return dict(labels=labels,ind=ind,x=x,c=1-x.sum(),grad=float(np.max(np.abs(grad(x)))),marg_error=max_marg,contraction_error=float(np.max(x-ind)),bound_error=max(b-a for a,b in bounds),gap=vp-growth,kl_error=abs(vp-growth-KL),ratios=bounds)

ps=[np.array([.56,.27,.17]),np.array([.53,.31,.16])]
pis=[np.array([.45,.30,.35]),np.array([.43,.32,.35])]
print('Previous numerical example:',singles(ps,pis))

rng=np.random.default_rng(7226)
checks=[]
for _ in range(150):
    m=int(rng.integers(2,5)); ps=[];pis=[]
    for j in range(m):
        # nondegenerate probabilities, varied edges, overround
        p=rng.dirichlet(np.ones(3)*5); pi=rng.dirichlet(np.ones(3)*5)*rng.uniform(1.03,1.3)
        ps.append(p);pis.append(pi)
    if sum((single(p,pi)[1]>1e-10).sum() for p,pi in zip(ps,pis))==0:continue
    try:checks.append(singles(ps,pis))
    except (AssertionError,ValueError) as e:print('FAIL',e)
print('Random examples:',len(checks))
for key in ['grad','marg_error','contraction_error','bound_error','kl_error']:
    print(key,max(c[key] for c in checks))


def hierarchy(eps,m=4,r=1):
    a=np.array([.6,.8,1.,1.2])[:m]
    p=(1+a*eps)/2
    states=np.array(list(product([0,1],repeat=m)))
    P=np.prod(np.where(states,p,1-p),axis=1)
    masks=[s for k in range(1,r+1) for s in combinations(range(m),k)]
    R=np.array([2.**len(s)*np.prod(states[:,s],axis=1) for s in masks]).T
    Z=R-1
    # exact nonnegative ticket representation of the centered product truncation
    x=[]
    for s in masks:
        other=[j for j in range(m) if j not in s]
        coeff=sum((-1)**k*sum(np.prod(a[list(t)]*eps) for t in combinations(other,k)) for k in range(r-len(s)+1))
        x.append(np.prod(a[list(s)]*eps)*coeff)
    x=np.array(x)
    def grad(x):return Z.T@(P/(1+Z@x))
    for _ in range(30):
        w=1+Z@x
        H=-(Z.T@((P/w**2)[:,None]*Z))
        dx=np.linalg.solve(H,grad(x))
        x-=dx
        if abs(dx).max()<2e-16:break
    assert x.min()>0 and x.sum()<1
    w=1+Z@x
    F=np.prod(1+(a*eps)*(2*states-1),axis=1)
    # long double mitigates cancellation in quartic and sixth-order gaps
    P=P.astype(np.longdouble); F=F.astype(np.longdouble); w=w.astype(np.longdouble)
    gap=np.sum(P*np.log(F/w))
    pred=.5*sum(np.prod(a[list(s)]**2) for s in combinations(range(m),r+1))
    return float(gap/eps**(2*r+2)),pred,float(abs(grad(x)).max())
for r in [1,2]:
    print('Hierarchy r=',r)
    for eps in [.12,.08,.05,.03]:print(eps,hierarchy(eps,r=r))
