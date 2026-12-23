# S_0 = union over y of the spectrum of the q-periodic potentials 2 lam cos(2 pi(a n^2/q + y)), q odd.
# For each gap index m (from the top) compute L_m = max_y lower edge, U_m = min_y upper edge.  Common gap iff U_m > L_m.
import numpy as np, sys
from math import gcd
def edges_all(q,a,lam,ny):
    n=np.arange(q)
    res=((a*n*n)%q)/q
    ys=(np.arange(ny)+0.5)/ny
    out_lo=np.full(q-1,-99.0); out_up=np.full(q-1,99.0)
    base=np.zeros((2,q,q))
    for t,s in enumerate((1.0,-1.0)):
        H=np.diag(np.ones(q-1),1)+np.diag(np.ones(q-1),-1)
        if q>2:
            H[0,q-1]+=s; H[q-1,0]+=s
        base[t]=H
    for y in ys:
        v=2*lam*np.cos(2*np.pi*(res+y))
        W=np.linalg.eigvalsh(base+np.diag(v)[None,:,:])[:, ::-1]
        lo=W[:,1:].max(axis=0)   # top of band m+1
        up=W[:,:-1].min(axis=0)  # bottom of band m
        out_lo=np.maximum(out_lo,lo); out_up=np.minimum(out_up,up)
    return out_up-out_lo
if __name__=="__main__":
    qs=range(int(sys.argv[1]),int(sys.argv[2])+1,2); lams=[float(s) for s in sys.argv[3].split(',')]; ny=int(sys.argv[4])
    for q in qs:
        worst=(-9,)
        for a in range(1,q):
            if gcd(a,q)>1 or a>q-a: continue
            for lam in lams:
                w=edges_all(q,a,lam,ny)
                m=int(np.argmax(w))
                if w[m]>worst[0]: worst=(w[m],a,lam,m+1)
                if w[m]>0: print('COMMON GAP S0: q=%d a=%d lam=%.3f m=%d width=%.5f'%(q,a,lam,m+1,w[m]),flush=True)
        print('q',q,'largest overlap measure (negative = closed):',worst,flush=True)
