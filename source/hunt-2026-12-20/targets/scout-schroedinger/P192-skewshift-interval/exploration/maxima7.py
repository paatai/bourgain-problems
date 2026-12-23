import numpy as np, sys
from scipy.optimize import minimize
from q5_search import seq
from string7 import setup,obj
q,p,k,trials=map(int,sys.argv[1:5])
sq,H0=setup(q,p,k)
rng=np.random.default_rng(3)
found=[]
def canon(z):
    z=z-z.mean()
    sh=[np.roll(z,-j) for j in range(q)]
    j=int(np.argmax([s[0] for s in sh]))
    return sh[j]
for t in range(trials):
    z=rng.normal(size=q)*rng.uniform(0.5,5)
    for beta in [5,20,80,300,1000,4000]:
        r=minimize(lambda u:obj(u,q,1,sq,H0,k,beta,1.0)[:2],z,jac=True,method='L-BFGS-B',options=dict(maxiter=300))
        z=r.x
    g=obj(z,q,1,sq,H0,k,4000,1.0)[2]
    if g>1e-4 and z.std()>0.2:
        c=canon(z)
        for i,(gg,cc,n) in enumerate(found):
            if np.abs(cc-c).max()<0.3:
                found[i]=(max(g,gg),c if g>gg else cc,n+1);break
        else: found.append((g,c,1))
found.sort(key=lambda a:-a[0])
print(q,p,k,"distinct maxima (mod cyclic shift):",len(found))
for g,c,n in found[:25]: print(round(g,5),n,np.round(c,2))
