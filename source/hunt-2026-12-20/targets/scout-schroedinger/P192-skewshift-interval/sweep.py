import numpy as np, sys, time
from opt_gap import *
from scipy.optimize import minimize
from math import gcd
qs=list(map(int,sys.argv[1].split(',')));D=int(sys.argv[2]);trials=int(sys.argv[3]);tmax=float(sys.argv[4]);mode=sys.argv[5]
t0=time.time()
for q in qs:
    for p in range(1,q//2+1):
        if gcd(p,q)>1: continue
        for k in range(1,q//2+1):
            if mode=='sym':
                xs=[(0,1)] if q%2 else [(0,1),(p,2*q)]
                if q%2: xs.append((1,2))
            else: xs=[(0,1)] if q%2 else [(p,2*q)]
            Ny=max(6*D,4*q)
            pr=Prob(q,p,k,D,xs,Ny);pr.R0=1.0
            rng=np.random.default_rng(q*1000+p*37+k)
            res=[]
            for t in range(trials):
                c=rng.normal(size=2*D+1)*rng.uniform(1,6)/np.sqrt(D);c[0]=0
                for beta in [3,12,50]:
                    r=minimize(pr.obj,c,args=(beta,),jac=True,method='L-BFGS-B',options=dict(maxiter=80));c=r.x
                g=pr.gap(c);n=np.sqrt((c[1:]**2).sum())
                res.append((g[0],n,c))
            res.sort(key=lambda a:-a[0]/min(1,a[1]))
            print(q,p,k,"best gap",round(res[0][0],5),"norm",round(res[0][1],3),"time",round(time.time()-t0),flush=True)
            if res[0][0]>0: np.save(f"pos_{mode}_{q}_{p}_{k}.npy",res[0][2]);print("   POSITIVE",np.round(res[0][2],3).tolist(),flush=True)
            if time.time()-t0>tmax: sys.exit()
