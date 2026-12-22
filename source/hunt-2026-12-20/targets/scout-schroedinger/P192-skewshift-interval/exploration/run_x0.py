import numpy as np, sys
from opt_gap import *
from scipy.optimize import minimize
q,p,k,D,Ny,trials=map(int,sys.argv[1:7]); scale=float(sys.argv[7]); xs=[tuple(map(int,a.split('/'))) for a in sys.argv[8].split(',')]
seed=int(sys.argv[9]) if len(sys.argv)>9 else 0
pr=Prob(q,p,k,D,xs,Ny); pr.R0=float(sys.argv[10]) if len(sys.argv)>10 else 1.0
rng=np.random.default_rng(seed)
res=[]
for t in range(trials):
    c=rng.normal(size=2*D+1)*scale/np.sqrt(D)*rng.uniform(0.5,1.5);c[0]=0
    for beta in [3,10,40,150]:
        r=minimize(pr.obj,c,args=(beta,),jac=True,method='L-BFGS-B',options=dict(maxiter=120));c=r.x
    g=pr.gap(c); n=np.sqrt((c[1:]**2).sum())
    res.append((g[0]/max(1e-9,min(n,pr.R0)),g[0],n,c))
res.sort(key=lambda a:-a[0])
print(q,p,k,"D",D,"xs",xs,"best (gap/norm, gap, norm):",[tuple(np.round(a[:3],5)) for a in res[:6]],flush=True)
np.save("x0_best_%d_%d_%d.npy"%(q,p,k),res[0][3])
