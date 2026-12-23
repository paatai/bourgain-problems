import numpy as np, sys, time
from gram import *
m=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; reps=int(sys.argv[3]); rng=np.random.default_rng(7)
for N in Ns:
    nat=list(range(N)); rev=nat[::-1]; t=time.time()
    b2,u2,r2,_=Lam(N,m,[nat,rev],rounds=6,iters=500)
    vals=[];bestp=None
    for r in range(reps):
        h=[int(x) for x in rng.permutation(N)]
        b,u,rr,_=Lam(N,m,[nat,rev,h],rounds=6,iters=500)
        vals.append(b)
        if b==max(vals): bestp=(h,np.round(rr,3))
    print('N',N,'m',m,'two orders %.4f'%b2,'three: mean %.4f max %.4f min %.4f'%(np.mean(vals),max(vals),min(vals)),bestp,'t=%.0f'%(time.time()-t),flush=True)
