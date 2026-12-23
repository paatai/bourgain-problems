"""For alpha=p/q and label a (k = a p mod q): random starts, stage 1: x=0, 1/(2q); stage 2: also x=1/(4q)."""
import numpy as np, sys, time
from opt_gap import *
from scipy.optimize import minimize
def opt(pr,c,betas,it):
    for beta in betas:
        r=minimize(pr.obj,c,args=(beta,),jac=True,method='L-BFGS-B',options=dict(maxiter=it));c=r.x
    return c
D=int(sys.argv[1]);tper=float(sys.argv[2]);jobs=sys.argv[3].split(',')
for job in jobs:
    fr,a=job.split(':');p,q=map(int,fr.split('/'));a=int(a);k=(a*p)%q
    Ny=max(5*D,2*q)
    p1=Prob(q,p,k,D,[(0,1),(1,2*q)],Ny);p2=Prob(q,p,k,D,[(0,1),(1,2*q),(1,4*q)],Ny)
    rng=np.random.default_rng(q*100+p*10+a);t0=time.time();best1=-9;best2=-9;n=0
    while time.time()-t0<tper:
        n+=1
        w=1/np.sqrt(np.maximum(1,(np.arange(2*D+1)+1)//2))**rng.uniform(0.5,2)
        c=rng.normal(size=2*D+1)*rng.uniform(1,9)*w;c[0]=0
        c=opt(p1,c,[3,12,50],60)
        g=p1.gap(c);nn=np.sqrt((c[1:]**2).sum());v1=g[0]/min(1,nn)
        if v1>best1: best1=v1;b1=(round(g[0],4),round(nn,2))
        if v1>-0.03:
            c=opt(p2,c,[10,60],60)
            g=p2.gap(c);nn=np.sqrt((c[1:]**2).sum());v2=g[0]/min(1,nn)
            if v2>best2:
                best2=v2;b2=(round(g[0],4),round(nn,2),np.round(g[1:],3).tolist());np.save(f"sw2_{q}_{p}_{a}.npy",c)
    print(f"alpha={p}/{q}={p/q:.4f} a={a} k={k} trials={n} best sym x: {b1}  best with middle x: {b2 if best2>-9 else None}",flush=True)
