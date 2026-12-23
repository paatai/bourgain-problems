"""Continuation: maximise the common gap for label k/q at alpha=p/q, first over the reflection-symmetric x, then over more x.
usage: multi.py q p k D Ny trials seed scale "x-list-1;x-list-2;..." tag"""
import numpy as np, sys, time
from opt_gap import *
from scipy.optimize import minimize
q,p,k,D,Ny,trials,seed=map(int,sys.argv[1:8]);scale=float(sys.argv[8])
stages=[[tuple(map(int,a.split('/'))) for a in st.split(',')] for st in sys.argv[9].split(';')]
tag=sys.argv[10]
start=np.load(sys.argv[11]) if len(sys.argv)>11 else None
prs=[Prob(q,p,k,D,xs,Ny) for xs in stages]
for P in prs: P.R0=1.0
rng=np.random.default_rng(seed)
t0=time.time();best=-1e9
def opt(pr,c,betas,it):
    for beta in betas:
        r=minimize(pr.obj,c,args=(beta,),jac=True,method='L-BFGS-B',options=dict(maxiter=it));c=r.x
    return c
for t in range(trials):
    if start is not None:
        c=np.zeros(2*D+1);m=min(len(c),len(start));c[:m]=start[:m]
        if t>0: c=c*rng.uniform(0.6,1.6)+rng.normal(size=2*D+1)*rng.uniform(0.05,0.8)/np.sqrt(np.maximum(1,(np.arange(2*D+1)+1)//2))
    else:
        c=rng.normal(size=2*D+1)*scale*rng.uniform(0.4,1.6)/np.sqrt(np.maximum(1,(np.arange(2*D+1)+1)//2))
    c[0]=0
    c=opt(prs[0],c,[3,12,50],80)
    g=prs[0].gap(c);n=np.sqrt((c[1:]**2).sum())
    hist=[round(g[0]/min(1,n),4)]
    if hist[0]<-0.03: continue
    for pr in prs[1:]:
        c=opt(pr,c,[10,50,250],80)
        g=pr.gap(c);n=np.sqrt((c[1:]**2).sum());hist.append(round(g[0]/min(1,n),4))
    if hist[-1]>best:
        best=hist[-1];np.save(f"multi_{tag}.npy",c)
        print("trial",t,"stage gaps",hist,"gap",round(g[0],5),"edges",np.round(g[1:],4),"norm",round(n,3),"t",round(time.time()-t0),"c",np.round(c,3).tolist(),flush=True)
print("done",round(time.time()-t0))
