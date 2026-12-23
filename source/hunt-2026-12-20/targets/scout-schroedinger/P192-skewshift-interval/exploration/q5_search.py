"""q=5, alpha=1/5 (and 2/5), x=0: search F in R^5 such that E=0 lies in the gap with label k/5
of the five period-5 potentials F[(j+T_n p) mod 5], j=0..4.
G_k(F) = min_j top edge - max_j bottom edge ; maximise."""
import numpy as np, sys
rng=np.random.default_rng(1)
def seq(q,p):
    # q odd: period q, phases p*n(n-1)/2 mod q
    return [ (p*(n*(n-1)//2))%q for n in range(q)]
def edges(v,k):
    # v: (m,q) potentials ; gap k (k eigenvalues below) : periodic if (q-k) even, antiperiodic otherwise
    m,q=v.shape
    s = 1.0 if (q-k)%2==0 else -1.0
    H=np.zeros((m,q,q))
    i=np.arange(q)
    H[:,i,i]=v
    for n in range(q-1):
        H[:,n,n+1]=1;H[:,n+1,n]=1
    H[:,0,q-1]+=s;H[:,q-1,0]+=s
    w=np.linalg.eigvalsh(H)
    return w[:,k-1],w[:,k]
def Gk(F,sq,k):
    # F: (m,q)
    m,q=F.shape
    lo=np.full(m,-1e9);hi=np.full(m,1e9)
    for j in range(q):
        v=F[:,[(j+s)%q for s in sq]]
        a,b=edges(v,k)
        lo=np.maximum(lo,a);hi=np.minimum(hi,b)
    return hi-lo
if __name__=="__main__":
    q=int(sys.argv[1]);p=int(sys.argv[2])
    sq=seq(q,p)
    print("q,p",q,p,"phases",sq)
    for k in range(1,q):
        best=-1e9;bF=None
        for scale in [0.5,1,2,3,5]:
            F=rng.normal(size=(200000//q,q))*scale
            g=Gk(F,sq,k)
            # local improvement
            idx=np.argsort(-g)[:200]
            X=F[idx];gx=g[idx]
            st=0.3*scale
            for it in range(400):
                Y=X+rng.normal(size=X.shape)*st
                gy=Gk(Y,sq,k)
                ok=gy>gx
                X[ok]=Y[ok];gx[ok]=gy[ok]
                if it%100==99: st*=0.4
            i=np.argmax(gx)
            if gx[i]>best: best=gx[i];bF=X[i]-0
        print("k",k,"best common gap at the q shifts",best,"F",np.round(bF-bF.mean(),3))
