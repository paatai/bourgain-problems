"""Lattice version: alpha=p/q; maximise min_{x,y} (bottom of band k+1) - max_{x,y} (top of band k) over trig polynomials f of degree D.
H=psi(n+1)+psi(n-1)+f(y+nx+n(n-1)alpha/2) psi(n).  x in [0,1/(2q)] suffices (shift and reflection)."""
import numpy as np, sys, time
from scipy.optimize import linprog
class Lat:
    def __init__(s,p,q,k,D,fr,Ny):
        """fr: list of (a,b): x=a/(b*2q), 0<=a/b<=1"""
        s.p,s.q,s.k,s.D=p,q,k,D;s.items=[]
        for (a,b) in fr:
            den=2*q*b
            for m in range(1,20*b):
                N=m*q
                # V(n+N)=V(n) for all n,y: N x + n N p/q + N(N-1)/2 p/q integer
                if (N*a*1*1 + (N*(N-1)//2)*p*2*b)%den==0: break
            n=np.arange(N)
            ph=((n*a+(n*(n-1)//2)*p*2*b)%den)/den
            s.items.append((a/b,N,m,ph))
        s.Ny=Ny;s.set_y(np.arange(Ny)/Ny)
    def set_y(s,ys): s.ys=np.array(ys)%1
    def ev(s,c,vec=True,items=None,ys=None):
        lo=[];hi=[];gl=[];gh=[];info=[];D=s.D
        ys=s.ys if ys is None else ys
        for (xr,N,m,ph) in (items or s.items):
            Y=(ys[:,None]+ph[None,:])
            z=np.exp(2j*np.pi*Y);B=np.empty((2*D+1,len(ys),N));B[0]=1;w=np.ones_like(z)
            for d in range(1,D+1): w=w*z;B[2*d-1]=w.real;B[2*d]=w.imag
            V=np.tensordot(c,B,axes=(0,0))
            H=np.zeros((2,len(ys),N,N));i=np.arange(N)
            H[:,:,i,i]=V
            for a,b in zip(range(N-1),range(1,N)): H[:,:,a,b]+=1;H[:,:,b,a]+=1
            H[0,:,0,N-1]+=1;H[0,:,N-1,0]+=1;H[1,:,0,N-1]-=1;H[1,:,N-1,0]-=1
            j=s.k*m
            if vec: E,U=np.linalg.eigh(H)
            else: E=np.linalg.eigvalsh(H)
            top=E[:,:,j-1];bot=E[:,:,j]
            it=top.argmax(0);ib=bot.argmin(0)
            for y in range(len(ys)):
                lo.append(top[it[y],y]);hi.append(bot[ib[y],y]);info.append((xr,ys[y]))
                if vec:
                    gl.append(B[:,y,:]@(U[it[y],y,:,j-1]**2));gh.append(B[:,y,:]@(U[ib[y],y,:,j]**2))
        return np.array(lo),np.array(hi),np.array(gl),np.array(gh),info
    def value(s,c,items=None,ys=None):
        lo,hi,_,_,info=s.ev(c,False,items,ys);i=lo.argmax();j=hi.argmin()
        return hi[j]-lo[i],(lo[i],info[i],hi[j],info[j])
def slp(P,F,c,r,iters=80,tmax=200,Rmax=None,verbose=False):
    """F: finer evaluator"""
    best,inf=F.value(c);extra=[];t0=time.time();base=np.arange(P.Ny)/P.Ny;n=len(c)
    for it in range(iters):
        if time.time()-t0>tmax or r<1e-6: break
        P.set_y(np.concatenate([base]+[np.array([y,y+.002,y-.002]) for y in extra[-8:]]) if extra else base)
        lo,hi,gl,gh,_=P.ev(c);L0=lo.max();H0=hi.min();w=100*r
        A=[np.concatenate([gl[i],[-1,0]]) for i in range(len(lo)) if lo[i]>L0-w]+[np.concatenate([-gh[i],[0,1]]) for i in range(len(hi)) if hi[i]<H0+w]
        b=[-lo[i] for i in range(len(lo)) if lo[i]>L0-w]+[hi[i] for i in range(len(hi)) if hi[i]<H0+w]
        ok=False
        for tr in range(7):
            bd=[(0,0)]+[(-r,r)]*(n-1)+[(None,None)]*2
            if Rmax is not None:
                bd=[(0,0)]+[(max(-r,-Rmax-ci),min(r,Rmax-ci)) for ci in c[1:]]+[(None,None)]*2
            sol=linprog(np.concatenate([np.zeros(n),[1,-1]]),A_ub=np.array(A),b_ub=np.array(b),bounds=bd,method='highs')
            if sol.status!=0: r*=.4;continue
            c2=c+sol.x[:n];v,i2=F.value(c2)
            if v>best+1e-8: ok=True;break
            extra+=[i2[1][1],i2[3][1]];r*=.4
        if not ok: break
        c=c2;best=v;inf=i2;extra+=[inf[1][1],inf[3][1]]
        if tr==0: r*=1.5
        if verbose and it%5==0: print(f"  it {it} gap {best:.6f} {inf} r {r:.4g} norm {np.sqrt((c**2).sum()):.3f}",flush=True)
    return c,best,inf
if __name__=='__main__':
    p,q,k,D=map(int,sys.argv[1:5]);tm=float(sys.argv[5]);seed=int(sys.argv[6]);tag=sys.argv[7];sc=float(sys.argv[8]);Rmax=float(sys.argv[9])
    fr=[(0,1),(1,1),(1,2),(1,3)]
    P=Lat(p,q,k,D,fr,24);F=Lat(p,q,k,D,fr+[(2,3),(1,4)],72);rng=np.random.default_rng(seed);t0=time.time();best=-9;cb=None;m=0
    while time.time()-t0<tm:
        m+=1
        if cb is None or rng.uniform()<0.6:
            c=np.concatenate([[0],rng.normal(size=2*D)*sc*np.exp(rng.uniform(-1,1))/np.repeat(np.arange(1,D+1),2)**rng.uniform(0,1.5)])
        else: c=cb+np.concatenate([[0],rng.normal(size=2*D)*sc*rng.choice([.05,.15,.4])])
        c,v,i=slp(P,F,c,0.3*sc,tmax=40,Rmax=Rmax)
        nn=np.sqrt((c**2).sum())
        rel=v/min(1,nn) if v<0 else v
        if nn>0.05 and rel>best:
            best=rel;cb=c;np.save(f'lslp_{tag}.npy',c);print(f"t={time.time()-t0:.0f} m={m} alpha={p}/{q} k={k} gap {v:.5f} rel {rel:.5f} norm {nn:.3f} {[(round(float(i[0]),4),i[1],round(float(i[2]),4),i[3])]} c {np.round(c[1:],3).tolist()}",flush=True)
    print('trials',m)
