"""C_N^2 proxy (uniform c) for d random orders, N letters, group Z_m^N. Numerics only."""
import numpy as np, sys, time
from dr import *
m=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; ds=[int(x) for x in sys.argv[3].split(',')]; reps=int(sys.argv[4])
rng=np.random.default_rng(5)
for d in ds:
    row=[]
    for N in Ns:
        v=[]
        for r in range(reps):
            o=[list(rng.permutation(N)) for _ in range(d)]
            c=np.ones(N)/np.sqrt(N)
            up,lo,z,y,b=solve(N,m,o,c,iters=600,tol=5e-3)
            v.append(1/up**2)
        row.append((np.mean(v),np.max(v)))
        print('m',m,'d',d,'N',N,'mean C2 %.3f max %.3f'%row[-1],flush=True)
