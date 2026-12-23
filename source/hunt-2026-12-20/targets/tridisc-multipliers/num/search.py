import numpy as np, time, sys
from dr import *
from opt import inradius
N=int(sys.argv[1]); m=int(sys.argv[2]); seed=int(sys.argv[3]); T=float(sys.argv[4])
rng=np.random.default_rng(seed)
def mutate(o):
    o=[list(x) for x in o]
    i=rng.integers(1,3)
    if rng.random()<0.5:
        a,b=rng.choice(N,2,replace=False); o[i][a],o[i][b]=o[i][b],o[i][a]
    else:
        a,b=rng.choice(N,2,replace=False); x=o[i].pop(a); o[i].insert(b,x)
    return o
t0=time.time()
best=None; allbest=None
while time.time()-t0<T:
    o=[list(range(N)),list(rng.permutation(N)),list(rng.permutation(N))]
    v=inradius(N,m,o,rounds=8,iters=300,tol=5e-3); cur=(v[0],o,v[1]); fail=0
    while fail<40 and time.time()-t0<T:
        o2=mutate(cur[1])
        v=inradius(N,m,o2,rounds=8,iters=300,tol=5e-3)
        if v[0]>cur[0]*1.0005: cur=(v[0],o2,v[1]); fail=0
        else: fail+=1
    if allbest is None or cur[0]>allbest[0]:
        allbest=cur
        print(N,m,'seed',seed,'%.4f'%cur[0],cur[1],np.round(cur[2],3),'t=%.0f'%(time.time()-t0),flush=True)
