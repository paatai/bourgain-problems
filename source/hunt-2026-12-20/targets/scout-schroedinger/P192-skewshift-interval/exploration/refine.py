"""Start from a given f (cosine/sine coefficients) or from random starts near it and maximise the common gap over several x."""
import numpy as np, sys, time
from opt_gap import *
from scipy.optimize import minimize
q,p,k=9,1,2
D=int(sys.argv[1]);Ny=int(sys.argv[2]);trials=int(sys.argv[3]);xs=[tuple(map(int,a.split('/'))) for a in sys.argv[4].split(',')];seed=int(sys.argv[5]);tag=sys.argv[6]
c0=np.zeros(2*D+1)
h=[0,-3.362,-0.037,1.881,-0.063,-0.907,-0.056]
c0[:7]=h
pr=Prob(q,p,k,D,xs,Ny);pr.R0=1.0
rng=np.random.default_rng(seed)
print("start gap",pr.gap(c0),flush=True)
best=None;t0=time.time()
for t in range(trials):
    c=c0.copy()
    if t>0:
        sc=rng.uniform(0.4,2.0)
        c=c*sc+rng.normal(size=2*D+1)*rng.uniform(0.1,1.0)/np.sqrt(np.maximum(1,(np.arange(2*D+1)+1)//2));c[0]=0
    for beta in [4,16,64,256]:
        r=minimize(pr.obj,c,args=(beta,),jac=True,method='L-BFGS-B',options=dict(maxiter=60));c=r.x
    g=pr.gap(c);n=np.sqrt((c[1:]**2).sum())
    if best is None or g[0]/min(1,n)>best[0]:
        best=(g[0]/min(1,n),g,c.copy());np.save(f"refine_{tag}.npy",c)
        print("trial",t,"gap",round(g[0],5),"edges",np.round(g[1:],4),"norm",round(n,3),"t",round(time.time()-t0),"c",np.round(c,3).tolist(),flush=True)
print("done",round(time.time()-t0))
