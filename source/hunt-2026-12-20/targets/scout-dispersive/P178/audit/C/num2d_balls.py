# Audit C, test 1.  2D minimizers of E_eps on the square Q=(-1,1)^2, extended trivially in x_3, are 3D minimizers on Q x R
# (slice-wise lower bound), so their restrictions to ALL 3D balls B_R(x) in Q x R are minimizers for their own trace.
# (The computed states are the best of a few descents, so they are local minimizers; global minimality is not certified.)
# For all centres x (grid) and radii R = 4,8,16,... eps we compute the suprema of
#   QD = log(R/eps) int_{B_R/2(x)} zeta^{1/2}|grad u|^2 / E(u;B_R(x))      (Theorem D says: bounded by an absolute constant)
#   QC = log(R/eps) int_{B_R/2(x)} V / E(u;B_R(x))                         (Theorem C)
#   Q8 = E(u;B_{7R/8}(x)) / (R log(R/eps)^2)                               (Lemma 8 at every scale = (1.1))
#   L1 = min over x with |u(x)|<=0.9 and 4r<=dist: int_{B_2r(x)}V / (r/eps)^{1/4} eps   (Lemma 1)
# Integrals over 3D balls of functions of x' : 2 int f sqrt(R^2-|x'|^2) dx'.
import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, time, sys
from scipy.fft import dstn
from scipy.signal import fftconvolve
T0=time.time()

def solve(g, eps, m, u0, its=1500, tol=1e-8):
    """g: complex function on the closed grid (only its boundary values are used); u0: initial guess (interior used)."""
    h=2.0/m; n=m-1
    u=g.copy(); u[1:-1,1:-1]=u0[1:-1,1:-1]
    j=np.arange(1,n+1); lam=4/h**2*np.sin(np.pi*j/(2*m))**2
    M=lam[:,None]+lam[None,:]
    def prec(r,c):
        den=(M+c)*(4*m*m)
        return dstn(dstn(r.real,type=1)/den,type=1)+1j*dstn(dstn(r.imag,type=1)/den,type=1)
    def energy(v):
        dx=v[1:,:]-v[:-1,:]; dy=v[:,1:]-v[:,:-1]
        return .5*(np.sum(abs(dx)**2)+np.sum(abs(dy)**2)) + h*h*np.sum((1-abs(v)**2)**2)/(4*eps**2)
    def grad(v):
        L=(4*v[1:-1,1:-1]-v[2:,1:-1]-v[:-2,1:-1]-v[1:-1,2:]-v[1:-1,:-2])/h**2
        w=v[1:-1,1:-1]
        return L-w*(1-abs(w)**2)/eps**2
    din=None; E=energy(u); hist=[]
    for it in range(its):
        r=-grad(u); z=prec(r,.3/eps**2); rz=np.sum((r.conj()*z).real)
        if din is None: din=z
        else:
            din=z+max(0,(rz-np.sum((rold.conj()*z).real))/rzold)*din
            if np.sum((r.conj()*din).real)<=0: din=z
        d=np.zeros_like(u); d[1:-1,1:-1]=din
        ux=u[1:,:]-u[:-1,:]; uy=u[:,1:]-u[:,:-1]; dx=d[1:,:]-d[:-1,:]; dy=d[:,1:]-d[:,:-1]
        q1=np.sum((ux.conj()*dx).real)+np.sum((uy.conj()*dy).real); q2=.5*(np.sum(abs(dx)**2)+np.sum(abs(dy)**2))
        a=1-abs(u)**2; b=-2*(u.conj()*d).real; c=-abs(d)**2; s=h*h/(4*eps**2)
        c1=q1+s*2*np.sum(a*b); c2=q2+s*np.sum(b*b+2*a*c); c3=s*2*np.sum(b*c); c4=s*np.sum(c*c)
        ro=np.roots([4*c4,3*c3,2*c2,c1]); ro=ro[abs(ro.imag)<1e-9*(1+abs(ro.real))].real; ro=ro[ro>0]
        if len(ro)==0: break
        vals=c1*ro+c2*ro**2+c3*ro**3+c4*ro**4
        u=u+ro[np.argmin(vals)]*d; rold=r; rzold=rz
        hist.append(-vals.min()); E+=vals.min()
        if it>30 and sum(hist[-10:])<tol*E: break
    return u, energy(u), it

def fields(u,eps,h):
    gx=.5*(abs(u[1:,1:]-u[:-1,1:])**2+abs(u[1:,:-1]-u[:-1,:-1])**2)/h**2; gy=.5*(abs(u[1:,1:]-u[1:,:-1])**2+abs(u[:-1,1:]-u[:-1,:-1])**2)/h**2
    z=1-abs(u)**2; zc=.25*(z[1:,1:]+z[1:,:-1]+z[:-1,1:]+z[:-1,:-1]); V=.25*(z[1:,1:]**2+z[1:,:-1]**2+z[:-1,1:]**2+z[:-1,:-1]**2)/(4*eps**2)
    return gx+gy, V, np.maximum(zc,0)

def report(name,u,eps,m,En,it):
    h=2.0/m; G2,V,z=fields(u,eps,h); e=.5*G2+V; Dd=np.sqrt(z)*G2
    xc=-1+h*(np.arange(m)+.5); X,Y=np.meshgrid(xc,xc,indexing='ij'); dist=1-np.maximum(abs(X),abs(Y))
    def conv(f,R):
        nt=int(np.ceil(R/h)); y=np.arange(-nt,nt+1)*h
        return np.maximum(fftconvolve(f,2*h*h*np.sqrt(np.maximum(R*R-y[:,None]**2-y[None,:]**2,0)),mode='same'),0)
    mask=(1-z)<=.81
    s="";QDm=QCm=Q8m=0;L1m=np.inf
    for R in [2.0**i*eps for i in range(2,12)]:
        ok=dist>=R
        if not ok.any(): break
        L=np.log(R/eps); ER=conv(e,R); FR=np.maximum(ER,1e-3*R)      # floor: avoids 0/0 for (nearly) constant u
        qd=np.max((L*conv(Dd,R/2)/FR)[ok]); qc=np.max((L*conv(V,R/2)/FR)[ok]); q8=np.max(conv(e,7*R/8)[ok])/(R*L*L)
        r=R/4; okm=ok&mask; l1=np.min(conv(V,2*r)[okm])/(max(r/eps,1)**.25*eps) if okm.any() else np.inf
        QDm=max(QDm,qd);QCm=max(QCm,qc);Q8m=max(Q8m,q8);L1m=min(L1m,l1)
        s+=f" {qd:.2f}/{qc:.2f}/{q8:.2f}"
    ph=np.angle(u); w=lambda a:(a+np.pi)%(2*np.pi)-np.pi
    q=w(ph[1:,:-1]-ph[:-1,:-1])+w(ph[1:,1:]-ph[1:,:-1])+w(ph[:-1,1:]-ph[1:,1:])+w(ph[:-1,:-1]-ph[:-1,1:]); q=np.rint(q/(2*np.pi)).astype(int)
    print(f"{name:24s} eps={eps:.3f} it={it:4d} E2D={En:8.2f} vortices={int(np.sum(abs(q))):3d} (dist>1/4: {int(np.sum(abs(q)*(dist>.25)))}) sup QD={QDm:5.3f} QC={QCm:5.3f} Q8={Q8m:5.3f} min L1={L1m:6.3f} | per R:{s} | t={time.time()-T0:4.0f}s",flush=True)

def compensated(Zc,pts):
    """phase factor with vortices +1 at pts and a harmonic polynomial phase that balances the mutual repulsion at pts"""
    pts=np.array(pts,dtype=complex); N=len(pts)
    f=np.ones_like(Zc)
    for a in pts: f=f*np.where(abs(Zc-a)>0,(Zc-a)/np.maximum(abs(Zc-a),1e-300),1)
    if N>1:
        # phase of (z-a) is Im log(z-a); want Im P with P'(a_i) = - sum_{j!=i} 1/(a_i-a_j)
        rhs=np.array([-sum(1/(pts[i]-pts[j]) for j in range(N) if j!=i) for i in range(N)])
        c=np.linalg.solve(np.vander(pts,N,increasing=True),rhs)
        P=sum(c[l]*Zc**(l+1)/(l+1) for l in range(N)); f=f*np.exp(1j*P.imag)
    return f

if __name__=="__main__":
    lim=float(sys.argv[1]) if len(sys.argv)>1 else 1100
    rng=np.random.default_rng(5)
    for eps,m in [(0.04,160),(0.02,320),(0.01,512)]:
        x=-1+2.0/m*np.arange(m+1); X,Y=np.meshgrid(x,x,indexing='ij'); Zc=X+1j*Y; th=np.angle(Zc)
        fam=[]
        for N in [1,3,8,32]: fam.append((f"degree {N}", np.exp(1j*N*th)))
        for d0 in [.05,.1,.2,.4]: fam.append((f"2 lines, dist {2*d0:.2f}, comp.", compensated(Zc,[d0,-d0])))
        for d0 in [.1,.3]: fam.append((f"3 lines, rad {d0}, comp.", compensated(Zc,[d0*np.exp(2j*np.pi*l/3) for l in range(3)])))
        fam.append(("4 lines (square .3) comp.", compensated(Zc,[.3,.3j,-.3,-.3j]))); fam.append(("7 lines (hex .35) comp.", compensated(Zc,[0]+[.35*np.exp(2j*np.pi*l/6) for l in range(6)])))
        fam.append(("dipole dist .1", ((Zc-.05)*(Zc+.05).conj())/np.maximum(abs((Zc-.05)*(Zc+.05)),1e-300)))
        for lam in [3,6,12,24,48]: fam.append((f"plane wave lam={lam}", np.exp(1j*lam*X)))
        for lam in [6,24]: fam.append((f"exp(2i lam XY) lam={lam}", np.exp(1j*lam*X*Y*2)))
        fam.append(("g=0 on the boundary", 0*Zc)); fam.append(("g=tanh(3X) real", np.tanh(3*X)+0j)); fam.append(("g=0.5 exp(6iX)", .5*np.exp(6j*X)))
        for s in range(3):
            c=rng.normal(size=(5,5))+1j*rng.normal(size=(5,5)); f=sum(c[a,b]*np.exp(1j*np.pi*((a-2)*X+(b-2)*Y)) for a in range(5) for b in range(5))
            fam.append((f"random {s}", f/abs(f)))
        for name,g in fam:
            if time.time()-T0>lim: print("time limit"); sys.exit()
            best=None; g=g.astype(complex)
            starts=[g.copy(), np.exp(1j*rng.uniform(0,2*np.pi,size=g.shape))*.1, .3*np.ones_like(g)]
            if eps<0.015: starts=starts[:2]
            for u0 in starts:
                u,En,it=solve(g,eps,m,u0.astype(complex))
                if best is None or En<best[1]: best=(u,En,it)
            report(name,best[0],eps,m,best[1],best[2])
