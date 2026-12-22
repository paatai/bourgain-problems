# General alpha=p/q. v_n=2 lam cos(2 pi(p n(n-1)/(2q)+ n x + y)).  Period 2q for x in (1/(2q))Z.
# union over x in (1/(2q))Z and y; label m/q -> index 2m of the 2q-periodic problem.  common gap iff U>L.
import numpy as np, sys
from math import gcd
def widths(q,p,lam,ny,Nx=None):
    N=2*q
    n=np.arange(N)
    base=np.zeros((2,N,N))
    for t,s in enumerate((1.0,-1.0)):
        H=np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1); H[0,N-1]+=s; H[N-1,0]+=s; base[t]=H
    lo_=np.full(q-1,-99.0); up_=np.full(q-1,99.0)
    idx=2*np.arange(1,q)
    # x -> x+alpha symmetric; so only x in reps
    xs=sorted(set(min((i+2*p*j)%(2*q) for j in range(q)) for i in range(2*q)))
    for i in xs:
        res=((p*n*(n-1))%(2*q))/(2*q)+(n*i%N)/N
        for y in (np.arange(ny)+0.5)/ny:
            v=2*lam*np.cos(2*np.pi*(res+y))
            W=np.linalg.eigvalsh(base+np.diag(v)[None,:,:])[:, ::-1]
            lo_=np.maximum(lo_,W[:,idx].max(axis=0)); up_=np.minimum(up_,W[:,idx-1].min(axis=0))
    return up_-lo_
if __name__=="__main__":
    lams=[float(s) for s in sys.argv[3].split(',')]; ny=int(sys.argv[4])
    for q in range(int(sys.argv[1]),int(sys.argv[2])+1):
        worst=(-9,)
        for p in range(1,q):
            if gcd(p,q)>1 or p>q-p and q>2: continue
            for lam in lams:
                w=widths(q,p,lam,ny); m=int(np.argmax(w))
                if w[m]/min(lam,1)>worst[0]: worst=(w[m]/min(lam,1),p,lam,m+1)
                if w[m]>0: print('COMMON GAP (sampled) q=%d p=%d lam=%.3f m=%d width=%.5f'%(q,p,lam,m+1,w[m]),flush=True)
        print('q',q,'max of width/min(lam,1):',worst,flush=True)
