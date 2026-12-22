"""Referee test 5 (Theorem 2 with Corollary 3): number of nodal domains of psi_l on S^2 divided by l^2.
Literature value of 4 pi nu_2 (random spherical harmonics, numerical): about 0.0589.  Also N=1 (zonal harmonic: l+1 domains) as a control of the counter,
and a check of Step 3: smallest area of a nodal domain times lambda^2, largest diameter-free quantity: share of domains with area*lambda^2 > 1000."""
import numpy as np
from math import pi, sqrt
from scipy.ndimage import label
def table(l,n=400001):
    th=np.linspace(0,pi,n); x=np.cos(th); p0=np.ones(n); p1=x.copy()
    for k in range(1,l): p0,p1=p1,((2*k+1)*x*p1-k*p0)/(k+1)
    return sqrt(2*l+1)*p1
def points(N):
    j=np.arange(1,N+1); t=2*((j*sqrt(3))%1)-1; ph=2*pi*j*sqrt(2)
    return np.c_[np.sqrt(1-t*t)*np.cos(ph),np.sqrt(1-t*t)*np.sin(ph),t]
def count(F):
    # rows: theta (cell centres), columns: phi (periodic); 4-connectivity, union over the seam and at the two poles
    tot=0; areas=[]
    nt,nf=F.shape; w=np.sin((np.arange(nt)+.5)*pi/nt)*(pi/nt)*(2*pi/nf)
    for S in (F>0,F<0):
        L,n=label(S); par=np.arange(n+1)
        def find(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        def join(a,b):
            a,b=find(a),find(b)
            if a!=b: par[b]=a
        for i in np.nonzero(S[:,0]&S[:,-1])[0]: join(L[i,0],L[i,-1])
        for r in (0,nt-1):
            z=L[r][L[r]>0]
            if len(z)==nf:
                for a in np.unique(z): join(z[0],a)
        root=np.array([find(a) for a in range(n+1)])
        A=np.bincount(L.ravel(),weights=np.repeat(w,nf),minlength=n+1); B=np.bincount(root,weights=A,minlength=n+1)
        ids=np.unique(root[1:]); tot+=len(ids); areas.append(B[ids])
    return tot,np.concatenate(areas)
def field(l,Y,c,nt):
    T=table(l); n=len(T); nf=2*nt; th=(np.arange(nt)+.5)*pi/nt; ph=(np.arange(nf)+.5)*2*pi/nf; F=np.zeros((nt,nf))
    for y,cj in zip(Y,c):
        for i in range(0,nt,200):
            s=np.sin(th[i:i+200])[:,None]; g=y[0]*s*np.cos(ph)+y[1]*s*np.sin(ph)+y[2]*np.cos(th[i:i+200])[:,None]
            a=np.arccos(np.clip(g,-1,1))/pi*(n-1); k=np.minimum(a.astype(np.int64),n-2); a-=k
            F[i:i+200]+=cj*((1-a)*T[k]+a*T[k+1])
    return F
F=field(40,np.array([[0,0,1.]]),[1.],800); print("control: zonal, l=40:",count(F)[0],"(exact 41)")
for l,N,nt in ((100,30,1200),(150,40,1800),(200,60,2200)):
    F=field(l,points(N),np.ones(N)/sqrt(N),nt); n,A=count(F); lam2=l*(l+1)
    print(f"l={l} N={N} grid {nt}x{2*nt}: {n} nodal domains, /l^2 = {n/l**2:.4f}, mean of psi^2 {np.average(F**2,weights=np.sin((np.arange(nt)+.5)*pi/nt),axis=0).mean():.3f}; min area*lambda^2 = {A.min()*lam2:.3f}; share of domains with area*lambda^2>1000: {np.mean(A*lam2>1000):.4f}, largest area/(4 pi) {A.max()/4/pi:.3f}",flush=True)
