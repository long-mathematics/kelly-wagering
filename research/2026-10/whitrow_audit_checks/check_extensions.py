import numpy as np
from itertools import product
from scipy.optimize import root
from check_whitrow import single, singles

ps=[np.array([.56,.27,.17]),np.array([.53,.31,.16])]
pis=[np.array([.45,.30,.35]),np.array([.43,.32,.35])]
cs,ss,qs=zip(*(single(p,pi) for p,pi in zip(ps,pis)))
states=np.array(list(product(range(3),repeat=2)))
P=np.prod(np.array([p[states[:,j]] for j,p in enumerate(ps)]),axis=0)
labels=[(j,i) for j,s in enumerate(ss) for i in range(len(s)) if s[i]>1e-10]
Z=np.array([(states[:,j]==i)/pis[j][i]-1 for j,i in labels]).T
xlog=singles(ps,pis)['x']
for gamma in [.5,2,4]:
    x=xlog.copy() if gamma<1 else xlog/gamma
    for step in range(100):
        W=1+Z@x
        grad=Z.T@(P/W**gamma)
        H=-gamma*Z.T@((P/W**(gamma+1))[:,None]*Z)
        direction=-np.linalg.solve(H,grad)
        eta=1.
        old=np.dot(P,W**(1-gamma))/(1-gamma)
        while True:
            trial=x+eta*direction; wt=1+Z@trial
            if trial.min()>0 and trial.sum()<1 and wt.min()>0:
                value=np.dot(P,wt**(1-gamma))/(1-gamma)
                if value>=old-1e-14:break
            eta*=.5
            if eta<1e-14:raise RuntimeError('Line search failure')
        x=trial
        if abs(grad).max()<1e-13:break
    W=1+Z@x
    assert abs(Z.T@(P/W**gamma)).max()<1e-12
    lam=np.dot(P,W**(-gamma)); Q=P*W**(-gamma)/lam
    margerr=max(np.max(np.abs(np.bincount(states[:,j],weights=Q,minlength=3)-qs[j])) for j in range(2))
    alpha=1/gamma
    renyi=np.log(np.sum(P**alpha*Q**(1-alpha)))/(alpha-1)
    logce=np.log(np.dot(P,W**(1-gamma)))/(1-gamma)
    print('CRRA',gamma,'marginal error',margerr,'Renyi-CE error',abs(renyi-logce))

for eps in [.025,.015,.01,.006]:
    pis=[np.array([.3,.25,.55]) for _ in range(3)]
    ps=[np.array([.3,.25,.45])+eps*np.array(v) for v in [[.4,.25,-.65],[.2,.45,-.65],[.5,.15,-.65]]]
    info=singles(ps,pis); labels=info['labels'];x=info['x'];ind=info['ind']
    cs,ss,qs=zip(*(single(p,pi) for p,pi in zip(ps,pis)))
    states=np.array(list(product(range(3),repeat=3)))
    P=np.prod(np.array([p[states[:,j]] for j,p in enumerate(ps)]),axis=0)
    c0=1-ind.sum();approx=np.zeros_like(ind)
    for j in range(3):
        B=np.full(len(P),c0)
        for k in range(3):
            if k!=j:B+=ss[k][states[:,k]]/pis[k][states[:,k]]
        h=np.dot(P,1/B);m2=np.dot(P,1/B**2);m3=np.dot(P,1/B**3)
        kap=m2/h**2-1;beta=(h*m3-m2*m2)/h**3
        for t,(k,i) in enumerate(labels):
            if k==j:approx[t]=ind[t]/(1+kap)+beta*ind[t]**2/(pis[j][i]*(1+kap)**3)
    print('Fourth-order approximation',eps,'max error',max(abs(x-approx)),'scaled / eps^5',max(abs(x-approx))/eps**5)
