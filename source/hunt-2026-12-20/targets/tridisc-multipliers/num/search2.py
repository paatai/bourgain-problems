"""local search over triples of orders AND coefficient vectors; one thread. m odd."""
import numpy as np, time, sys, pickle
import scipy.fft as sf
import dr
N=int(sys.argv[1]); m=int(sys.argv[2]); seed=int(sys.argv[3]); T=float(sys.argv[4])
dr.sf.set_global_backend if False else None
from opt import inradius
rng=np.random.default_rng(seed)
def mutate(o):
    o=[list(x) for x in o]
    for _ in range(1 if rng.random()<0.7 else 2):
        i=rng.integers(0,3)
        a,b=rng.choice(N,2,replace=False)
        if rng.random()<0.5: o[i][a],o[i][b]=o[i][b],o[i][a]
        else: x=o[i].pop(a); o[i].insert(b,x)
    return o
t0=time.time(); allbest=None; temp=0.03
while time.time()-t0<T:
    o=[list(range(N)),[int(x) for x in rng.permutation(N)],[int(x) for x in rng.permutation(N)]]
    v=inradius(N,m,o,rounds=6,iters=200,tol=1e-2); cur=(v[0],o,v[1]); fail=0; n=0
    while fail<60 and time.time()-t0<T:
        n+=1
        o2=mutate(cur[1])
        v=inradius(N,m,o2,rounds=6,iters=200,tol=1e-2,c=0.8*cur[2]+0.2/np.sqrt(N))
        if v[0]>cur[0]*(1-temp*rng.exponential()*(0.95**n)): 
            fail=0 if v[0]>cur[0]*1.0005 else fail+1
            cur=(v[0],o2,v[1])
        else: fail+=1
        if allbest is None or cur[0]>allbest[0]*1.0005:
            allbest=cur
            print(N,m,'seed',seed,'%.4f'%cur[0],cur[1],[round(float(x),3) for x in cur[2]],'t=%.0f'%(time.time()-t0),flush=True)
