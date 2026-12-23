"""as cont.py, y grid refined after each stage around the extremal points; norm restricted by a soft wall at R1"""
import numpy as np, sys, time
from cont import Cont
from scipy.optimize import minimize
def add_y(C,ys):
    ys=np.array(ys)%1
    ph=ys[:,None]+C.t[None,:]**2/2;B=[]
    for d in range(1,C.D+1):
        B.append(np.cos(2*np.pi*d*ph)*C.cut);B.append(np.sin(2*np.pi*d*ph)*C.cut)
    C.B=np.concatenate([C.B,np.array(B)],axis=1);C.y=np.concatenate([C.y,ys])
def finegap(C,c,k,N=400):
    F=Cont(C.D,Ny=N) if not hasattr(C,'F') else C.F
    C.F=F
    g=F.gap(c,k);E=g[3];return g,F.y[E[:,0].argmax()],F.y[E[:,1].argmin()]
def run(D,k,tmax,seed,Rlo,Rhi,rounds=4):
    rng=np.random.default_rng(seed);t0=time.time();best=-9
    while time.time()-t0<tmax:
        C=Cont(D,Ny=40);C.F=FINE
        c=rng.normal(size=2*D)/np.repeat(np.arange(1,D+1),2)**rng.uniform(0,2)
        c*=np.exp(rng.uniform(np.log(Rlo),np.log(Rhi)))/np.sqrt((c**2).sum())
        def ob(c,b):
            v,g=C.obj(c,k,b);nn=np.sqrt((c**2).sum())
            if nn>Rhi: v+=0.1*(nn/Rhi-1)**2;g=g+0.2*(nn/Rhi-1)*c/nn/Rhi
            return v,g
        for r_ in range(rounds):
            nn=np.sqrt((c**2).sum())
            for b in ((8/nn,40/nn) if r_==0 else (60/nn,200/nn)):
                r=minimize(ob,c,args=(b,),jac=True,method='L-BFGS-B',options=dict(maxiter=40));c=r.x
            g,ya,yb=finegap(C,c,k)
            nn=np.sqrt((c**2).sum());v=min(g[0],-g[1])/nn
            if v<-0.05: break
            add_y(C,[ya,yb,ya+.003,ya-.003,yb+.003,yb-.003])
        if v>best:
            best=v;print(f"k={k} D={D} rel {v:.5f} gap {g[0]:.4f} maxEk {g[1]:.4f} (y={ya:.4f}) minEk+1 {g[2]:.4f} (y={yb:.4f}) norm {nn:.2f} c {np.round(c,3).tolist()}",flush=True)
if __name__=='__main__':
    D=int(sys.argv[1]);k=int(sys.argv[2]);tmax=float(sys.argv[3]);seed=int(sys.argv[4]);Rlo=float(sys.argv[5]);Rhi=float(sys.argv[6])
    FINE=Cont(D,Ny=400)
    run(D,k,tmax,seed,Rlo,Rhi)
