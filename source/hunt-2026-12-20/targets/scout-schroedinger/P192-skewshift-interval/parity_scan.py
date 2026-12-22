# For q odd, alpha=p/q, a = p/2 mod q, potential V_y(n)=2*lam*cos(2 pi (a n^2/q + y)), reflection symmetric about 0.
# periodic gaps j=1..r: edges e_{j+1} (even, J^{e,+}) and o_j (odd, J^{o,-}).  Look for sign changes of g_j(y)=e_{j+1}-o_j.
import numpy as np, sys
from math import gcd
def gaps(q,a,lam,ny=720):
    r=(q-1)//2
    n=np.arange(r+1)
    res=((a*n*n)%q)/q
    G=np.zeros((ny,r))
    ys=(np.arange(ny)+0.37)/ny
    for i,y in enumerate(ys):
        v=2*lam*np.cos(2*np.pi*(res+y))
        Je=np.diag(v)+np.diag(np.ones(r),1)+np.diag(np.ones(r),-1)
        Je[0,1]=Je[1,0]=np.sqrt(2)
        if r==0: continue
        Je[r,r]+=1
        Jo=np.diag(v[1:])+np.diag(np.ones(r-1),1)+np.diag(np.ones(r-1),-1)
        Jo[r-1,r-1]-=1
        e=np.linalg.eigvalsh(Je)[::-1]; o=np.linalg.eigvalsh(Jo)[::-1]
        G[i]=e[1:]-o
    return ys,G
if __name__=="__main__":
    Q=[int(s) for s in sys.argv[1].split(',')]
    lams=[float(s) for s in sys.argv[2].split(',')]
    for q in Q:
        for a in range(1,q):
            if gcd(a,q)>1: continue
            if a>q-a: continue   # a -> -a symmetric (y->-y)
            for lam in lams:
                ys,G=gaps(q,a,lam)
                mx=G.max(axis=0); mn=G.min(axis=0)
                bad=[(j+1,mn[j],mx[j]) for j in range(G.shape[1]) if not (mx[j]>1e-13 and mn[j]<-1e-13)]
                if bad: print(q,a,lam,'no sign change:',[(j,"%.2e"%x,"%.2e"%z) for j,x,z in bad],flush=True)
    print('done')
