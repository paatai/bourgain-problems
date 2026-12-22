"""q odd: path from F to its cyclic shift inside the set of F with a common gap (x=0, all shifts).
Maximise the minimal common gap along a piecewise linear path F(s), s=0..S, F(S)=sigma F(0).
Equivalent to continuous f and x=0 only."""
import numpy as np, sys
from scipy.optimize import minimize
from q5_search import seq
def setup(q,p,k):
    sq=np.array(seq(q,p)); s=1.0 if (q-k)%2==0 else -1.0
    H0=np.zeros((q,q))
    for n in range(q-1): H0[n,n+1]+=1;H0[n+1,n]+=1
    H0[0,q-1]+=s;H0[q-1,0]+=s
    return sq,H0
def obj(z,q,S,sq,H0,k,beta,R0):
    # z : values f(i/(qS)), i=0..qS-1  (f on a grid of qS points)
    N=q*S
    idx=(np.arange(N)[:,None]+S*sq[None,:])%N
    V=z[idx]
    H=np.broadcast_to(H0,(N,q,q)).copy();i=np.arange(q);H[:,i,i]+=V
    w,U=np.linalg.eigh(H)
    lo=w[:,k-1];hi=w[:,k]
    m=lo.max();wl=np.exp(beta*(lo-m));sl=m+np.log(wl.mean())/beta;wl/=wl.sum()
    M=hi.min();wh=np.exp(-beta*(hi-M));sh=M-np.log(wh.mean())/beta;wh/=wh.sum()
    g=np.zeros(N)
    np.add.at(g,idx,(wh[:,None]*U[:,:,k]**2)-(wl[:,None]*U[:,:,k-1]**2))
    val=sh-sl
    zz=z-z.mean();r=np.sqrt((zz**2).mean()+1e-14)
    if r<R0:
        gr=zz/(N*r)
        return -val/r,-(g/r-val*gr/r**2),hi.min()-lo.max()
    return -val/R0,-g/R0,hi.min()-lo.max()
if __name__=="__main__":
    q,p,k,S,trials=map(int,sys.argv[1:6])
    sq,H0=setup(q,p,k)
    rng=np.random.default_rng(5)
    best=-1e9
    for t in range(trials):
        # start: random smooth function with random amplitude
        N=q*S;x=np.arange(N)/N
        z=np.zeros(N)
        D=rng.integers(2,q+3)
        for d in range(1,D+1):
            a,b=rng.normal(size=2);z+=a*np.cos(2*np.pi*d*x)+b*np.sin(2*np.pi*d*x)
        z*=rng.uniform(0.5,4)/z.std()
        for beta in [5,20,80,300,1000]:
            r=minimize(lambda u:obj(u,q,S,sq,H0,k,beta,1.0)[:2],z,jac=True,method='L-BFGS-B',options=dict(maxiter=200))
            z=r.x
        g=obj(z,q,S,sq,H0,k,1000,1.0)[2]
        if g>best:
            best=g;bz=z.copy()
            print(q,p,"k",k,"trial",t,"gap",g,"std",z.std(),flush=True)
    np.save(f"best_q{q}p{p}k{k}.npy",bz)
