import numpy as np, time, sys
from dr import *
m=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; reps=int(sys.argv[3])
rng=np.random.default_rng(5)
for N in Ns:
    vals=[]; two=None
    nat=list(range(N)); rev=nat[::-1]
    up,lo,*_=solve(N,m,[nat,rev],np.ones(N)/np.sqrt(N),iters=400,tol=3e-3); two=1/up**2
    for r in range(reps):
        t=time.time()
        h=list(rng.permutation(N))
        up,lo,*_=solve(N,m,[nat,rev,h],np.ones(N)/np.sqrt(N),iters=400,tol=3e-3)
        vals.append((1/up**2,1/max(lo,1e-9)**2))
    v=np.array(vals)
    print('N',N,'m',m,'two orders %.4f'%two,'three orders: mean lower %.4f mean upper %.4f max %.4f min %.4f'%(v[:,0].mean(),v[:,1].mean(),v[:,0].max(),v[:,0].min()),'t=%.1f'%(time.time()-t),flush=True)
