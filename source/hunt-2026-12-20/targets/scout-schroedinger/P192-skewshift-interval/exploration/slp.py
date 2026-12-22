"""Sequential linear programming for: maximise  H-L,  L=max_y E_k(W_y), H=min(min_y E_{k+1}(W_y), min_{q>=2,y} E_1(W^(q)_y), Hmax)
W_y=-d^2/dt^2+g(y+t^2/2), W^(q)_y=-d^2/dt^2+g^(q)(y+t^2/2), g^(q)=sum_m ghat(qm)e(qm .).  g=sum c."""
import numpy as np, sys, time
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import linprog
class S:
    def __init__(s,D,T=3.2,Ny=160,k=2,Nq=16,dtmax=0.012,qmax=None,useq=True):
        s.D=D;s.k=k;s.T=T;s.dt=min(dtmax,0.45/(T*D));s.n=int(T/s.dt);s.t=(np.arange(s.n)+0.5)*s.dt
        cut=np.clip((T-s.t)/(0.2*T),0,1);s.cut=cut*cut*(3-2*cut);s.off=-np.ones(s.n-1)/s.dt**2
        s.base=np.arange(Ny)/Ny;s.set_y(s.base)
        s.yq=np.arange(Nq)/Nq;ph=s.yq[:,None]+s.t[None,:]**2/2
        s.qs=list(range(2,(qmax or D)+1)) if useq else []
        M=D//2
        s.E=[np.exp(2j*np.pi*m*ph)*s.cut for m in range(1,M+1)]
    def set_y(s,y):
        s.y=np.array(y)%1;ph=s.y[:,None]+s.t[None,:]**2/2
        s.B=np.empty((2*s.D,len(s.y),s.n))
        z=np.exp(2j*np.pi*ph);p=np.ones_like(z)
        for d in range(1,s.D+1):
            p=p*z;s.B[2*d-2]=p.real*s.cut;s.B[2*d-1]=p.imag*s.cut
    def one(s,V,par,j,vec):
        d=2/s.dt**2+V;d[0]+=(-1 if par==0 else 1)/s.dt**2
        if vec:
            w,v=eigh_tridiagonal(d,s.off,select='i',select_range=(j,j));return w[0],v[:,0]
        return eigh_tridiagonal(d,s.off,select='i',select_range=(j,j),eigvals_only=True)[0],None
    def main(s,c,vec):
        V=np.tensordot(c,s.B,axes=(0,0));lo=[];hi=[];gl=[];gh=[]
        for iy in range(len(s.y)):
            for kk,L,G in ((s.k,lo,gl),(s.k+1,hi,gh)):
                e,v=s.one(V[iy].copy(),(kk-1)%2,(kk-1)//2,vec);L.append(e)
                if vec: G.append(s.B[:,iy,:]@(v**2))
        return np.array(lo),np.array(hi),np.array(gl),np.array(gh)
    def res(s,c,vec):
        eq=[];gq=[];lab=[]
        for q in s.qs:
            M=s.D//q
            for iy in range(len(s.yq)):
                V=sum((c[2*q*m-2]*s.E[m-1][iy].real+c[2*q*m-1]*s.E[m-1][iy].imag) for m in range(1,M+1))/q if True else 0
                e,v=s.one(V.copy(),0,0,vec);eq.append(q*e);lab.append((q,s.yq[iy]))
                if vec:
                    g=np.zeros(2*s.D)
                    for m in range(1,M+1):
                        x=s.E[m-1][iy]@(v**2);g[2*q*m-2]=x.real;g[2*q*m-1]=x.imag
                    gq.append(g)
        return np.array(eq),np.array(gq),lab
    def value(s,c,Hmax=0.0):
        lo,hi,_,_=s.main(c,False);eq,_,lab=s.res(c,False)
        i=lo.argmax();j=hi.argmin();e=eq.min() if len(eq) else 9e9
        return min(hi[j],e,Hmax)-lo[i],(lo[i],s.y[i],hi[j],s.y[j],e,lab[eq.argmin()] if len(eq) else None)
def slp(P,F,c,r,iters=60,Hmax=0.0,tmax=300,verbose=True,decay=None,smooth=0.0):
    """r: trust radius (absolute, for coefficient n multiplied by decay[n])"""
    D=P.D;dec=np.ones(2*D) if decay is None else decay
    extra=[];best,info=F.value(c,Hmax);t0=time.time()
    for it in range(iters):
        if time.time()-t0>tmax or r<1e-5: break
        ye=np.concatenate([P.base]+[np.array([y+d for d in (0,.0012,-.0012,.003,-.003)]) for y in extra[-6:]]) if extra else P.base
        P.set_y(ye)
        lo,hi,gl,gh=P.main(c,True);eq,gq,_=P.res(c,True)
        L0=lo.max();H0=min(hi.min(),eq.min() if len(eq) else 9e9,Hmax)
        n=2*D
        A=[];b=[]
        w=40*r*3
        for i in np.where(lo>L0-w)[0]: A.append(np.concatenate([gl[i],[-1,0]]));b.append(-lo[i])
        for i in np.where(hi<H0+w)[0]: A.append(np.concatenate([-gh[i],[0,1]]));b.append(hi[i])
        if len(eq):
            for i in np.where(eq<H0+w)[0]: A.append(np.concatenate([-gq[i],[0,1]]));b.append(eq[i])
        ok=False
        for tr in range(6):
            bd=[(-r*dec[i],r*dec[i]) for i in range(n)]+[(None,None),(None,Hmax)]
            sol=linprog(np.concatenate([np.zeros(n),[1,-1]]),A_ub=np.array(A),b_ub=np.array(b),bounds=bd,method='highs')
            if sol.status!=0: r*=0.5;continue
            c2=c+sol.x[:n];v,inf=F.value(c2,Hmax)
            if v>best+1e-7: ok=True;break
            extra+=[inf[1],inf[3]];r*=0.4
            if r<1e-5: break
        if not ok: break
        c=c2;best=v;info=inf;extra+=[inf[1],inf[3]];r*=1.4 if tr==0 else 1
        if verbose and it%5==0: print(f"  it {it} t={time.time()-t0:.0f} gap {best:.5f} maxE2 {info[0]:.4f}@{info[1]:.4f} minE3 {info[2]:.4f}@{info[3]:.4f} eq {info[4]:.4f} {info[5]} r {r:.4f} norm {np.sqrt((c**2).sum()):.2f}",flush=True)
    return c,best,info
