import numpy as np
from gram import *
np.set_printoptions(precision=3,suppress=True,linewidth=160)
for N,m in ((3,15),(4,9),(5,7),(6,7),(7,5),(8,5)):
    nat=list(range(N)); b,u,r,G=Lam(N,m,[nat,nat[::-1]],rounds=12,iters=1200,tol=5e-4)
    print('two orders',N,m,b,u,r); print(G,flush=True)
