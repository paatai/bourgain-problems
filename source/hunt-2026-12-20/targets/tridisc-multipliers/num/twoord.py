import numpy as np, sys, time
from opt import *
# d=1,2 : best C^2 over c, several N,m. Numerics only.
for d in (1,2):
    for N in (2,3,4,5,6):
        for m in (5,8,12):
            if m**(N-1)>3e5: continue
            nat=list(range(N)); o=[nat] if d==1 else [nat,nat[::-1]]
            best=None
            for s in range(3):
                rng=np.random.default_rng(s)
                c=np.ones(N) if s==0 else rng.random(N)+0.1
                c/=np.linalg.norm(c)
                r=inradius(N,m,o,rounds=25,iters=800,tol=1e-3,c=c)
                if best is None or r[0]>best[0]: best=r
            print('d',d,'N',N,'m',m,'C2>=%.4f (up %.4f)'%(best[0],best[2]),np.round(best[1],3),flush=True)
