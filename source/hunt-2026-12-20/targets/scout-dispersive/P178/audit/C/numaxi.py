# Audit C, test 2.  Axially symmetric minimizers u(r,z) e^{i n theta} of E_eps in the cylinder r<1, |z|<1 (n=0: vortex RINGS; n=1: a line
# on the axis and rings).  Minimal in the symmetric class (best of a few descents); balls of all centres and radii are tested.
# Reported:  QD, QC, Q8 as in num2d_balls.py, L1 (Lemma 1), and
#   S = sup over y of zeta^{1/2}(y) (D(y)/eps) / log(D(y)/eps), D = distance to {|u|<=0.9}, 4 eps<=D<=dist(y,boundary)/2      ((3.1))
#   the rings (r,z) found;  |g|^2 = Dirichlet energy of the harmonic extension; TB = int e/log(2+d/eps) (Theorem B), Z = int zeta^{1/2}|grad u|^2,
#   J = int |Ju|, V = int V over the whole cylinder;  F/tF' = max over good spheres (number of them) of the quotient in Lemma 1 (a), claim < 2/3.
import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, time, sys
from scipy.fft import dst
from scipy.linalg import eigh_tridiagonal
from scipy.ndimage import distance_transform_edt
T0=time.time()

class Axi:
    def __init__(s,nr,M,eps,nw):
        s.nr=nr; s.M=M; s.eps=eps; s.nw=nw; s.h=1/(nr+.5); s.hz=2.0/M
        s.r=(np.arange(nr+1)+.5)*s.h; s.z=-1+s.hz*np.arange(M+1); s.rh=(np.arange(nr)+1)*s.h   # r_{j+1/2}
        # radial operator for the interior nodes j=0..nr-1, symmetrized by sqrt(r)
        d=np.zeros(nr); d+= s.rh/s.h**2; d[1:]+=s.rh[:-1]/s.h**2; d=d/s.r[:nr]+nw**2/s.r[:nr]**2
        o=-s.rh[:nr-1]/s.h**2/np.sqrt(s.r[:nr-1]*s.r[1:nr])
        s.mu,s.Q=eigh_tridiagonal(d,o); s.sq=np.sqrt(s.r[:nr])[:,None]
        m=np.arange(1,M); s.nuz=4/s.hz**2*np.sin(np.pi*m/(2*M))**2
    def prec(s,R,c):      # solves (A+c) x = R in the interior (R = strong residual)
        def one(f):
            a=s.Q.T@(f*s.sq); a=dst(a,type=1,axis=1)/(2*s.M); a/= (s.mu[:,None]+s.nuz[None,:]+c); a=dst(a,type=1,axis=1); return (s.Q@a)/s.sq
        return one(R.real)+1j*one(R.imag)
    def dens(s,u):
        """energy pieces per node/edge with weights (without 2 pi)"""
        er=.5*abs(u[1:,1:-1]-u[:-1,1:-1])**2/s.h**2*s.rh[:,None]*s.h*s.hz
        ez=.5*abs(u[:-1,1:]-u[:-1,:-1])**2/s.hz**2*s.r[:-1,None]*s.h*s.hz
        ep=(s.nw**2*abs(u[:-1,1:-1])**2/(2*s.r[:-1,None]**2)+(1-abs(u[:-1,1:-1])**2)**2/(4*s.eps**2))*s.r[:-1,None]*s.h*s.hz
        return er,ez,ep
    def energy(s,u): return sum(x.sum() for x in s.dens(u))
    def grad(s,u):       # strong form -Lap u - u(1-|u|^2)/eps^2 at interior nodes
        a=np.zeros((s.nr,s.M-1),complex)
        f=(u[1:,1:-1]-u[:-1,1:-1])*s.rh[:,None]/s.h**2
        a-=f; a[1:]+=f[:-1]; a/=s.r[:-1,None]
        w=u[:-1,1:-1]
        a+=(2*w-u[:-1,2:]-u[:-1,:-2])/s.hz**2+s.nw**2*w/s.r[:-1,None]**2-w*(1-abs(w)**2)/s.eps**2
        return a
    def solve(s,g,u0,its=1500,tol=1e-8):
        u=g.copy(); u[:-1,1:-1]=u0[:-1,1:-1]; W=s.r[:-1,None]*s.h*s.hz
        E=s.energy(u); din=None; hist=[]
        for it in range(its):
            R=-s.grad(u); Z=s.prec(R,.3/s.eps**2); rz=np.sum(W*(R.conj()*Z).real)
            if din is None: din=Z
            else:
                din=Z+max(0,(rz-np.sum(W*(Rold.conj()*Z).real))/rzold)*din
                if np.sum(W*(R.conj()*din).real)<=0: din=Z
            d=np.zeros_like(u); d[:-1,1:-1]=din
            Ad=s.grad(d)+d[:-1,1:-1]*(1-abs(d[:-1,1:-1])**2)/s.eps**2   # linear part of the operator applied to d
            w=u[:-1,1:-1]
            Au=s.grad(u)+w*(1-abs(w)**2)/s.eps**2
            q1=np.sum(W*(din.conj()*Au).real); q2=.5*np.sum(W*(din.conj()*Ad).real)
            a=1-abs(w)**2; b=-2*(w.conj()*din).real; c=-abs(din)**2; k=1/(4*s.eps**2)
            c1=q1+k*2*np.sum(W*a*b); c2=q2+k*np.sum(W*(b*b+2*a*c)); c3=k*2*np.sum(W*b*c); c4=k*np.sum(W*c*c)
            ro=np.roots([4*c4,3*c3,2*c2,c1]); ro=ro[abs(ro.imag)<1e-9*(1+abs(ro.real))].real; ro=ro[ro>0]
            if len(ro)==0: break
            v=c1*ro+c2*ro**2+c3*ro**3+c4*ro**4
            u=u+ro[np.argmin(v)]*d; Rold=R; rzold=rz; hist.append(-v.min())
            if it>30 and sum(hist[-10:])<tol*abs(E): break
        return u,s.energy(u),it

def report(name,A,g,u,En,it):
    eps=A.eps; r=A.r[:-1]; z=A.z[1:-1]
    # node densities (averages of the adjacent edges)
    gr=.5*np.vstack([abs(u[1:2,1:-1]-u[:1,1:-1])**2*2, abs(u[2:,1:-1]-u[1:-1,1:-1])**2+abs(u[1:-1,1:-1]-u[:-2,1:-1])**2])/A.h**2
    gz=.5*(abs(u[:-1,2:]-u[:-1,1:-1])**2+abs(u[:-1,1:-1]-u[:-1,:-2])**2)/A.hz**2
    w=u[:-1,1:-1]; G2=gr+gz+A.nw**2*abs(w)**2/r[:,None]**2; zt=np.maximum(1-abs(w)**2,0); V=zt**2/(4*eps**2); e=.5*G2+V; Dd=np.sqrt(zt)*G2
    RR,ZZ=np.meshgrid(r,z,indexing='ij')
    ph=np.angle(u); f=lambda a:(a+np.pi)%(2*np.pi)-np.pi
    q=f(ph[1:,:-1]-ph[:-1,:-1])+f(ph[1:,1:]-ph[1:,:-1])+f(ph[:-1,1:]-ph[1:,1:])+f(ph[:-1,:-1]-ph[:-1,1:]); q=np.rint(q/(2*np.pi)).astype(int)
    idx=np.argwhere(q!=0); rings=[(round(float((a+1)*A.h),3),round(float(A.z[b]+A.hz/2),3),int(q[a,b])) for a,b in idx]
    rng=np.random.default_rng(3)
    cen=[(0.0,zz) for zz in np.linspace(-.8,.8,9)]+[(a,b) for a,b,_ in rings]+[(float(a),float(b)) for a,b in zip(rng.uniform(0,.95,60),rng.uniform(-.95,.95,60))]
    # points close to rings
    cen+=[(max(a+da,0),b+db) for a,b,_ in rings[:20] for da,db in rng.normal(size=(4,2))*3*eps]
    if A.nw: cen+=[(3*eps,zz) for zz in np.linspace(-.7,.7,5)]
    mask=np.sqrt(np.maximum(1-zt,0))<=.9
    QD=QC=Q8=0; L1=np.inf
    vol=2*A.h*A.hz*RR
    for (a,b) in cen:
        dist=min(1-a,1-abs(b))
        if dist<4*eps: continue
        ja=min(int(round(a/A.h-.5)),A.nr-1); mb=min(max(int(round((b+1)/A.hz))-1,0),A.M-2)
        incore=mask[max(ja,0),mb]
        s2=RR**2+a*a+(ZZ-b)**2; den=np.maximum(2*RR*a,1e-14)
        def F(ff,t):
            j0=max(int((a-t)/A.h)-1,0); j1=min(int((a+t)/A.h)+2,A.nr); m0=max(int((b-t+1)/A.hz)-2,0); m1=min(int((b+t+1)/A.hz)+2,A.M-1)
            sl=(slice(j0,j1),slice(m0,m1))
            return np.sum(ff[sl]*vol[sl]*np.arccos(np.clip((s2[sl]-t*t)/den[sl],-1,1)))
        R=4*eps
        while R<=dist:
            L=np.log(R/eps); E=max(F(e,R),1e-3*R)
            QD=max(QD,L*F(Dd,R/2)/E); QC=max(QC,L*F(V,R/2)/E); Q8=max(Q8,F(e,7*R/8)/(R*L*L))
            if incore: L1=min(L1,F(V,R/2)/(max(R/4/eps,1)**.25*eps))
            R*=2
    # global: ||g||^2, Theorem B, int zeta^{1/2}|grad u|^2, int |Ju|
    lin=lambda f: A.grad(f)+f[:-1,1:-1]*(1-abs(f[:-1,1:-1])**2)/eps**2
    gw=g.astype(complex).copy(); gw[:-1,1:-1]=0; gw[:-1,1:-1]=A.prec(-lin(gw),0.0)
    er,ez,_=A.dens(gw); gg=2*2*np.pi*(er.sum()+ez.sum()+np.sum(.5*A.nw**2*abs(gw[:-1,1:-1])**2/A.r[:-1,None]*A.h*A.hz))
    dW=2*np.pi*A.h*A.hz*RR; dG=np.minimum(1-RR,1-abs(ZZ))
    ur=np.vstack([(u[1:2,1:-1]-u[:1,1:-1])/A.h, (u[2:,1:-1]-u[:-2,1:-1])/(2*A.h)]); uz=(u[:-1,2:]-u[:-1,:-2])/(2*A.hz)
    J=np.sqrt((ur.conj()*uz).imag**2+(A.nw/r[:,None])**2*((ur.conj()*w).real**2+(uz.conj()*w).real**2))
    TB=np.sum(e/np.log(2+dG/eps)*dW); ZD=np.sum(Dd*dW); IJ=np.sum(J*dW); IV=np.sum(V*dW)
    S=0
    if mask.any():
        D=distance_transform_edt(~mask,sampling=(A.h,A.hz)); bd=np.minimum(1-RR,1-abs(ZZ)); reg=(D>=4*eps)&(D<=bd/2)
        if reg.any(): S=np.max((np.sqrt(zt)*(D/eps)/np.log(D/eps))[reg])
    # Lemma 1 (a): max of F(t)/(t F'(t)) over the spheres around points of the axis that do not meet {|u|<=0.9}, 8 eps<=t<=dist
    ra=0.0; ng=0; dl=max(eps/2,1.6*max(A.h,A.hz)); mw=np.sqrt(np.maximum(1-zt,0))
    for b in np.linspace(-.8,.8,17):
        dist=1-abs(b); s1=np.sqrt(RR**2+(ZZ-b)**2); nb=int(dist/dl)
        kk=(s1/dl).astype(int).ravel(); ok=kk<nb
        Ek=np.bincount(kk[ok],weights=(e*dW).ravel()[ok],minlength=nb); Fk=np.concatenate([[0],np.cumsum(Ek)])[:-1]+Ek/2
        mn=np.full(nb,9.0); np.minimum.at(mn,kk[ok],mw.ravel()[ok]); tm=(np.arange(nb)+.5)*dl
        gd=(mn>.9)&(tm>=8*eps)&(Ek>1e-6)
        if gd.any(): ra=max(ra,np.max((Fk*dl/(tm*np.maximum(Ek,1e-300)))[gd])); ng+=gd.sum()
    rs=sorted(rings,key=lambda t:-min(1-t[0],1-abs(t[1])))
    print(f"n={A.nw} {name:22s} eps={eps:.4f} it={it:4d} E={2*np.pi*En:8.2f} rings={len(rings):3d} deepest={rs[:3]} smallest r={min([t[0] for t in rings],default=np.nan):.3f} | QD={QD:5.3f} QC={QC:5.3f} Q8={Q8:5.3f} L1={L1:6.3f} S={S:5.3f} F/tF'={ra:5.3f}({ng}) | |g|^2={gg:7.2f} TB/(1+g2)={TB/(1+gg):5.3f} Z/(1+g2)={ZD/(1+gg):5.3f} J/(1+g2)={IJ/(1+gg):5.3f} V/(1+g2)={IV/(1+gg):5.3f} J/Z={IJ/max(ZD,1e-12):5.3f} t={time.time()-T0:4.0f}s",flush=True)

if __name__=="__main__":
    lim=float(sys.argv[1]) if len(sys.argv)>1 else 1100
    rng=np.random.default_rng(7)
    for eps,nr in [(0.04,80),(0.02,160),(0.01,300)]:
        for nw in (0,1):
            A=Axi(nr,2*nr,eps,nw); R,Z=np.meshgrid(A.r,A.z,indexing='ij')
            cut=R/np.sqrt(R*R+2*eps**2) if nw else 1.0
            fam=[(f"exp(i lam z) lam={l}",cut*np.exp(1j*l*Z)) for l in (3,6,12,24,48)]
            fam+=[(f"exp(i lam z^2) lam={l}",cut*np.exp(1j*l*Z**2)) for l in (8,24)]
            fam+=[(f"exp(i lam r^2 z) lam={l}",cut*np.exp(1j*l*R**2*Z)) for l in (8,24)]
            fam+=[("g=0",0*cut*np.exp(0j*Z)), ("real tanh(3z)",cut*np.tanh(3*Z)+0j)]
            # rings prescribed: phase = sum of half-plane angles around (a,0), a = .1,.3,.5
            for a in (.1,.3,.5):
                fam.append((f"trace of ring r={a}",cut*np.exp(1j*(np.angle((R-a)+1j*Z)-np.angle((R+a)+1j*Z)))))
            if eps<.015: fam=[fam[i] for i in ((3,4,6,8,10,12) if nw==0 else (3,4,8,10,12))]
            for name,g in fam:
                if time.time()-T0>lim: print("time limit"); sys.exit()
                g=g.astype(complex); best=None
                starts=[g.copy(), (.1 if not nw else .1*cut)*np.exp(1j*rng.uniform(0,2*np.pi,size=g.shape)), .5*cut*np.ones_like(g)]
                if eps<.015: starts=starts[1:2]
                for u0 in starts:
                    u,En,it=A.solve(g,u0.astype(complex))
                    if best is None or En<best[1]: best=(u,En,it)
                report(name,A,g,*best)
