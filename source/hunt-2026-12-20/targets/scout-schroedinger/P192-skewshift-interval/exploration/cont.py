"""Continuum limit alpha->0: W_y = -d^2/dt^2 + g(y+t^2/2) on L^2(R), g mean zero trig polynomial of degree D.
Even/odd eigenvalues on the half line.  Common gap k: max_y E_k(y) < min_y E_{k+1}(y), E_k<0."""
import numpy as np, sys, time
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize
class Cont:
    def __init__(s,D,T=7.0,Ny=40):
        s.D=D;s.dt=min(0.02,0.4/(T*D));s.n=int(T/s.dt)
        # staggered grid t_i=(i+1/2)dt: Neumann/Dirichlet by reflection
        s.t=(np.arange(s.n)+0.5)*s.dt
        s.y=np.arange(Ny)/Ny
        cut=np.clip((T-s.t)/(0.25*T),0,1);s.cut=cut*cut*(3-2*cut)
        ph=s.y[:,None]+s.t[None,:]**2/2
        s.B=[]
        for d in range(1,D+1):
            s.B.append(np.cos(2*np.pi*d*ph)*s.cut);s.B.append(np.sin(2*np.pi*d*ph)*s.cut)
        s.B=np.array(s.B)   # (2D,Ny,n)
        s.off=-np.ones(s.n-1)/s.dt**2
    def eig(s,c,k,vec=False):
        """returns E_k(y),E_{k+1}(y) (k>=1) over y (and gradients)"""
        V=np.tensordot(c,s.B,axes=(0,0))
        out=[];grad=[]
        for iy in range(len(s.y)):
            row=[];gr=[]
            for kk in (k,k+1):
                par=(kk-1)%2;j=(kk-1)//2     # par 0 even
                d=V[iy]+2/s.dt**2
                d=d.copy();d[0]+= (-1 if par==0 else 1)/s.dt**2
                if vec:
                    w,v=eigh_tridiagonal(d,s.off,select='i',select_range=(j,j))
                    row.append(w[0]);gr.append(s.B[:,iy,:]@(v[:,0]**2))
                else:
                    w=eigh_tridiagonal(d,s.off,select='i',select_range=(j,j),eigvals_only=True);row.append(w[0])
            out.append(row);grad.append(gr)
        return np.array(out),np.array(grad)
    def gap(s,c,k):
        E,_=s.eig(c,k);return E[:,1].min()-E[:,0].max(),E[:,0].max(),E[:,1].min(),E
    def obj(s,c,k,beta):
        E,G=s.eig(c,k,True)
        lo=np.append(E[:,0],-1e9);hi=np.append(E[:,1],0.0)      # upper level also bounded by 0 (essential spectrum)
        m=lo.max();wl=np.exp(beta*(lo-m));L=m+np.log(wl.sum())/beta;wl/=wl.sum()
        mm=hi.min();wh=np.exp(-beta*(hi-mm));Hh=mm-np.log(wh.sum())/beta;wh/=wh.sum()
        gL=wl[:-1]@G[:,0,:];gH=wh[:-1]@G[:,1,:]
        nn=np.sqrt((c**2).sum());g=Hh-L
        # normalise by norm
        val=-g/nn;grad=-(gH-gL)/nn+g*c/nn**3
        return val,grad
if __name__=='__main__':
    D=int(sys.argv[1]);k=int(sys.argv[2]);tmax=float(sys.argv[3]);seed=int(sys.argv[4])
    C=Cont(D);rng=np.random.default_rng(seed);t0=time.time();best=-9
    while time.time()-t0<tmax:
        c=rng.normal(size=2*D)*rng.uniform(1,25)/np.repeat(np.arange(1,D+1),2)**rng.uniform(0,1.5)
        nn=np.sqrt((c**2).sum())
        for b in (6/nn,30/nn,100/nn):
            r=minimize(C.obj,c,args=(k,b),jac=True,method='L-BFGS-B',options=dict(maxiter=40));c=r.x
        g=C.gap(c,k);nn=np.sqrt((c**2).sum());v=min(g[0],0-g[1])/nn
        if v>best:
            best=v;print(f"k={k} D={D} rel gap {v:.4f} gap {g[0]:.4f} maxEk {g[1]:.4f} minEk+1 {g[2]:.4f} norm {nn:.2f} c {np.round(c,3).tolist()}",flush=True)
