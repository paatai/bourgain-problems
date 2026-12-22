"""alpha=p/q. f = trigonometric polynomial of degree D. Maximise the common gap with label k/q of the
operators H_{x,y}, V(n)=f(y+n x+n(n-1)p/(2q)), over a grid of (x,y).
x = r/(q*M2) (r=0..), period P computed exactly.  Soft-min objective, gradient by first-order perturbation."""
import numpy as np, sys, math
from scipy.optimize import minimize
from math import gcd
def orbit(q,p,xn,xd):
    # x = xn/xd ; phases n x + n(n-1) p/(2q) as fractions with denominator L ; minimal period P (phase periodic AND increments)
    L=np.lcm(xd,2*q)
    # y_n = (n*xn*(L//xd) + n(n-1)*p*(L//(2q))) mod L
    P=1
    while True:
        # y_{n+P}-y_n = P x + P(P-1)p/2q + nP p/q  must be integer for all n
        c0=(P*xn*(L//xd)+P*(P-1)*p*(L//(2*q)))%L
        c1=(P*2*p*(L//(2*q)))%L
        if c0==0 and c1==0: break
        P+=1
    n=np.arange(P)
    return (n*xn*(L//xd)+n*(n-1)*p*(L//(2*q)))%L, L, P
class Prob:
    def __init__(s,q,p,k,D,xs,Ny,reduced=True):
        s.q,s.p,s.k,s.D=q,p,k,D
        s.blocks=[];s.R0=1.0
        for (xn,xd) in xs:
            ph,L,P=orbit(q,p,xn,xd)
            assert P%q==0
            kk=k*P//q
            ys=(np.arange(Ny)+0.0)/Ny
            th=ys[:,None]+ph[None,:]/L        # (Ny,P)
            B=[np.ones_like(th)]
            for d in range(1,D+1):
                B.append(np.cos(2*np.pi*d*th));B.append(np.sin(2*np.pi*d*th))
            B=np.stack(B,-1)                  # (Ny,P,2D+1)
            sg=1.0 if (P-kk)%2==0 else -1.0
            H0=np.zeros((P,P))
            for n in range(P-1):
                H0[n,n+1]+=1;H0[n+1,n]+=1
            H0[0,P-1]+=sg;H0[P-1,0]+=sg
            s.blocks.append((B,H0,kk,P))
    def edges(s,c):
        out=[]
        for B,H0,kk,P in s.blocks:
            V=B@c
            H=np.broadcast_to(H0,(V.shape[0],P,P)).copy()
            i=np.arange(P);H[:,i,i]+=V
            w,U=np.linalg.eigh(H)
            lo=w[:,kk-1];hi=w[:,kk]
            dlo=np.einsum('ij,ijk->ik',U[:,:,kk-1]**2,B)
            dhi=np.einsum('ij,ijk->ik',U[:,:,kk]**2,B)
            out.append((lo,hi,dlo,dhi))
        return out
    def obj(s,c,beta):
        o=s.edges(c)
        lo=np.concatenate([a[0] for a in o]);hi=np.concatenate([a[1] for a in o])
        dlo=np.concatenate([a[2] for a in o]);dhi=np.concatenate([a[3] for a in o])
        m=lo.max();wl=np.exp(beta*(lo-m));sl=m+np.log(wl.sum())/beta;wl/=wl.sum()
        M=hi.min();wh=np.exp(-beta*(hi-M));sh=M-np.log(wh.sum())/beta;wh/=wh.sum()
        val=sh-sl
        g=wh@dhi-wl@dlo
        r=np.sqrt((c[1:]**2).sum()+1e-12)
        gr=np.concatenate([[0],c[1:]/r])
        # normalisation: value divided by min(r,R0) so that shrinking f does not pay
        R0=s.R0
        if r<R0:
            return -val/r,-(g/r-val*gr/r**2)
        return -val/R0,-g/R0
    def gap(s,c):
        o=s.edges(c)
        lo=max(a[0].max() for a in o);hi=min(a[1].min() for a in o)
        return hi-lo,lo,hi
def run(q,p,k,D,xs,Ny,trials,seed=0,scale=2.0,c0=None,verbose=False):
    pr=Prob(q,p,k,D,xs,Ny)
    rng=np.random.default_rng(seed)
    best=(-1e9,None)
    for t in range(trials):
        if c0 is not None and t==0: c=c0.copy()
        else:
            c=rng.normal(size=2*D+1)*scale/np.sqrt(D);c[0]=0
        for beta in [5,20,80,300]:
            r=minimize(pr.obj,c,args=(beta,),jac=True,method='L-BFGS-B',options=dict(maxiter=150))
            c=r.x
        g=pr.gap(c)
        if g[0]>best[0]:
            best=(g[0],c.copy(),g)
            if verbose: print(" trial",t,"gap",g,flush=True)
    return best
if __name__=="__main__":
    q,p,k,D,Ny,trials=map(int,sys.argv[1:7])
    xs=[tuple(map(int,a.split('/'))) for a in sys.argv[7].split(',')]
    b=run(q,p,k,D,xs,Ny,trials,verbose=False)
    print(q,p,"k",k,"D",D,"xs",xs,"best",b[0],"edges",b[2][1:], "coef",np.round(b[1],3).tolist())
