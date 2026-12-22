# Audit C, test 3.  Genuinely three-dimensional (no symmetry) minimization of E_eps in the cube (-1,1)^3 with data |g|=1 on the boundary.
# Preconditioned nonlinear conjugate gradients, exact line search (quartic), best of two starting maps.
# Then all quantities of Theorems C, D, Lemma 8, Lemma 1, Lemma 1 (a), (3.1) on many balls (random centres and centres in {|u|<=0.9}), and the
# global quantities of Theorem B and of the Main Theorem.
#   QD = max log(R/eps) int_{B_{R/2}} zeta^{1/2}|grad u|^2 / E(B_R);  QC = the same with V;  Q8 = max E(B_{7R/8})/(R log(R/eps)^2);
#   L1 = min over x in {|u|<=0.9} of int_{B_{2r}(x)} V / ((r/eps)^{1/4} eps);  S = max of zeta^{1/2}(D/eps)/log(D/eps), D = dist to {|u|<=.9} >= 4 eps;
#   F/tF' = max of F(t)/(t F'(t)) over the spheres (t>=6 eps) that do not meet {|u|<=0.9}  (Lemma 1 (a): < 2/3)
#   |g|^2 = Dirichlet energy of the harmonic extension; TB = int e/log(2+d/eps); Z = int zeta^{1/2}|grad u|^2; J = int |Ju| (all minors).
import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, time, sys
from scipy.fft import dstn
from scipy.ndimage import distance_transform_edt, label
T0=time.time()
I=(slice(1,-1),)*3

class Cube:
    def __init__(s,n,eps):
        s.n=n; s.eps=eps; s.h=2/(n+1); x=-1+s.h*np.arange(n+2); s.x=x
        lam=4/s.h**2*np.sin(np.pi*np.arange(1,n+1)/(2*(n+1)))**2
        s.lam=lam[:,None,None]+lam[None,:,None]+lam[None,None,:]
    def prec(s,R,c):
        N=(2*(s.n+1))**3
        f=lambda a: dstn(dstn(a,type=1)/(s.lam+c),type=1)/N
        return f(R.real)+1j*f(R.imag)
    def lap(s,u):   # -Laplace at interior nodes
        w=u[I]
        return (6*w-u[2:,1:-1,1:-1]-u[:-2,1:-1,1:-1]-u[1:-1,2:,1:-1]-u[1:-1,:-2,1:-1]-u[1:-1,1:-1,2:]-u[1:-1,1:-1,:-2])/s.h**2
    def energy(s,u):
        g=sum(np.sum(abs(np.diff(u,axis=a)[tuple(slice(None) if b==a else slice(1,-1) for b in range(3))])**2) for a in range(3))
        return .5*g*s.h+s.h**3*np.sum((1-abs(u[I])**2)**2)/(4*s.eps**2)
    def solve(s,g,u0,its,tol,tlim):
        u=g.copy(); u[I]=u0[I]; W=s.h**3; k=1/(4*s.eps**2); E=s.energy(u); D=None; hist=[]; t1=time.time()
        for it in range(its):
            w=u[I]; Lu=s.lap(u); R=-(Lu-w*(1-abs(w)**2)/s.eps**2); Z=s.prec(R,.3/s.eps**2); rz=np.sum((R.conj()*Z).real)
            if D is None: D=Z
            else:
                D=Z+max(0,(rz-np.sum((Ro.conj()*Z).real))/rzo)*D
                if np.sum((R.conj()*D).real)<=0: D=Z
            d=np.zeros_like(u); d[I]=D; Ld=s.lap(d)
            a=1-abs(w)**2; b=-2*(w.conj()*D).real; c=-abs(D)**2
            c1=np.sum((D.conj()*Lu).real)+k*2*np.sum(a*b); c2=.5*np.sum((D.conj()*Ld).real)+k*np.sum(b*b+2*a*c); c3=2*k*np.sum(b*c); c4=k*np.sum(c*c)
            ro=np.roots([4*c4,3*c3,2*c2,c1]); ro=ro[abs(ro.imag)<1e-9*(1+abs(ro.real))].real; ro=ro[ro>0]
            if len(ro)==0: break
            v=(c1*ro+c2*ro**2+c3*ro**3+c4*ro**4)*W; u=u+ro[np.argmin(v)]*d; Ro=R; rzo=rz; hist.append(-v.min())
            if it>30 and sum(hist[-10:])<tol*abs(E): break
            if time.time()-t1>tlim: break
        return u,s.energy(u),it

def report(name,A,g,u,En,it,rng):
    eps,h=A.eps,A.h; w=u[I]; G2=0
    for a in range(3):
        sl=tuple(slice(None) if b==a else slice(1,-1) for b in range(3)); d2=abs(np.diff(u,axis=a)[sl])**2/h**2
        G2=G2+.5*(d2[tuple(slice(1,None) if b==a else slice(None) for b in range(3))]+d2[tuple(slice(None,-1) if b==a else slice(None) for b in range(3))])
    zt=np.maximum(1-abs(w)**2,0); V=zt**2/(4*eps**2); e=.5*G2+V; Dd=np.sqrt(zt)*G2; x=A.x[1:-1]; mod=abs(w)
    D1=[(u[tuple(slice(2,None) if b==a else slice(1,-1) for b in range(3))]-u[tuple(slice(None,-2) if b==a else slice(1,-1) for b in range(3))])/(2*h) for a in range(3)]
    J=np.sqrt(sum((D1[a].conj()*D1[b]).imag**2 for a,b in ((0,1),(0,2),(1,2))))
    X,Y,ZZ=np.meshgrid(x,x,x,indexing='ij'); dG=1-np.maximum(np.maximum(abs(X),abs(Y)),abs(ZZ)); W=h**3
    gw=g.copy(); gw[I]=0; gw[I]=A.prec(-A.lap(gw),0.0)
    gg=sum(np.sum(abs(np.diff(gw,axis=a)[tuple(slice(None) if b==a else slice(1,-1) for b in range(3))])**2) for a in range(3))*h
    TB=np.sum(e/np.log(2+dG/eps))*W; ZD=Dd.sum()*W; IJ=J.sum()*W; IV=V.sum()*W
    mask=mod<=.9; core=np.argwhere(mask&(dG>5*eps)); ncomp=label(mod<=.5)[1]
    cen=[tuple(v) for v in rng.uniform(-.8,.8,size=(60,3))]
    if len(core): cen+=[tuple(x[j]) for j in core[rng.integers(0,len(core),60)]]
    QD=QC=Q8=ra=0; L1=np.inf; ng=0
    for c in cen:
        dist=1-max(abs(v) for v in c)
        if dist<4*eps: continue
        lo=[max(int((v-dist+1)/h)-1,0) for v in c]; hi=[min(int((v+dist+1)/h)+1,A.n) for v in c]; sl=tuple(slice(p,q) for p,q in zip(lo,hi))
        s=np.sqrt((x[sl[0]]-c[0])[:,None,None]**2+(x[sl[1]]-c[1])[None,:,None]**2+(x[sl[2]]-c[2])[None,None,:]**2)
        ee,vv,dd,mm=e[sl],V[sl],Dd[sl],mod[sl]
        inc=mask[tuple(min(max(int(round((v+1)/h))-1,0),A.n-1) for v in c)]
        R=4*eps
        while R<=dist:
            L=np.log(R/eps); E=max(ee[s<R].sum()*W,1e-3*R); b2=s<R/2
            QD=max(QD,L*dd[b2].sum()*W/E); QC=max(QC,L*vv[b2].sum()*W/E); Q8=max(Q8,ee[s<7*R/8].sum()*W/(R*L*L))
            if inc: L1=min(L1,vv[b2].sum()*W/(max(R/4/eps,1)**.25*eps))
            R*=2**.5
        dl=1.7*h; nb=int(dist/dl); kk=(s/dl).astype(int); ok=kk<nb
        if nb<3: continue
        Ek=np.bincount(kk[ok],weights=ee[ok],minlength=nb)*W; Fk=np.concatenate([[0],np.cumsum(Ek)])[:-1]+Ek/2; mn=np.full(nb,9.); np.minimum.at(mn,kk[ok],mm[ok])
        tm=(np.arange(nb)+.5)*dl; gd=(mn>.9)&(tm>=6*eps)
        if gd.any(): ra=max(ra,np.max((Fk*dl/(tm*Ek))[gd])); ng+=int(gd.sum())
    S=0
    if mask.any():
        D=distance_transform_edt(~mask,sampling=h); reg=(D>=4*eps)&(D<=dG/2)
        if reg.any(): S=np.max((np.sqrt(zt)*(D/eps)/np.log(D/eps))[reg])
    deep=dG[mask].max() if mask.any() else 0
    print(f"{name:26s} eps={eps:.3f} it={it:4d} E={En:7.2f} comp(|u|<.5)={ncomp:3d} deepest core={deep:4.2f} | QD={QD:5.3f} QC={QC:5.3f} Q8={Q8:5.3f} L1={L1:5.3f} S={S:5.3f} F/tF'={ra:5.3f}({ng}) | |g|^2={gg:7.2f} TB/(1+g2)={TB/(1+gg):5.3f} Z/(1+g2)={ZD/(1+gg):5.3f} J/(1+g2)={IJ/(1+gg):5.3f} V/(1+g2)={IV/(1+gg):5.3f} J/Z={IJ/max(ZD,1e-12):5.3f} t={time.time()-T0:4.0f}s",flush=True)

def data(A,kind,par,rng):
    X,Y,Z=np.meshgrid(A.x,A.x,A.x,indexing='ij')
    if kind=="lines":            # par straight lines with random directions and signs
        ph=0
        for j in range(par):
            t=rng.normal(size=3); t/=np.linalg.norm(t); a=np.cross(t,[1,0,0] if abs(t[0])<.8 else [0,1,0]); a/=np.linalg.norm(a); b=np.cross(t,a); p=rng.uniform(-.5,.5,3)
            ph=ph+(-1)**j*np.angle(((X-p[0])*a[0]+(Y-p[1])*a[1]+(Z-p[2])*a[2])+1j*((X-p[0])*b[0]+(Y-p[1])*b[1]+(Z-p[2])*b[2])+1e-9)
        return np.exp(1j*ph)
    if kind=="twist":            # par lines of the same sign, end points rotated by 2.5 rad between bottom and top
        w=X+1j*Y; f=1
        for j in range(par): f=f*(w-.45*np.exp(1j*(2*np.pi*j/par+1.25*Z))+1e-9)
        return f/abs(f)
    if kind=="wave":             # plane wave in an oblique direction
        v=np.array([1,.6,.3]); v/=np.linalg.norm(v); return np.exp(1j*par*(X*v[0]+Y*v[1]+Z*v[2]))
    if kind=="bend":             # exp(i par x y z-type oscillation)
        return np.exp(1j*par*(X*Y+Z**2*X))
    if kind=="rough":            # random phase with H^{1/2}-type spectrum
        ph=0
        for j in range(60):
            q=rng.normal(size=3); m=2**rng.uniform(0,4); q*=m/np.linalg.norm(q); ph=ph+par*m**-.5*np.cos(q[0]*X+q[1]*Y+q[2]*Z+rng.uniform(0,6.3))
        return np.exp(1j*ph)

if __name__=="__main__":
    lim=float(sys.argv[1]); eps=float(sys.argv[2]); n=int(sys.argv[3]); tl=float(sys.argv[4]); sel=sys.argv[5].split(",") if len(sys.argv)>5 else None
    A=Cube(n,eps)
    fam=[("lines",2),("lines",6),("lines",16),("twist",2),("twist",4),("wave",12),("wave",24),("bend",12),("rough",1.5),("rough",4)]
    for i,(kind,par) in enumerate(fam):
        if sel and str(i) not in sel: continue
        if time.time()-T0>lim: print("time limit"); break
        rng=np.random.default_rng(100+i); g=data(A,kind,par,rng).astype(complex); best=None
        for u0 in (g.copy(), .1*np.exp(2j*np.pi*rng.uniform(size=g.shape))):
            u,En,it=A.solve(g,u0,1500,1e-6,tl)
            if best is None or En<best[1]: best=(u,En,it)
        report(f"{kind} {par}",A,g,*best,rng)
