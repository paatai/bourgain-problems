# Audit of CONSTRUCTOR-2-edges.md, Lemmas 4 and 5: smallest singular value of the weighted lattice operators
#   B^rho = L^rho + V_tau + pi eps k^2, divided by pi eps, on a long finite interval, rho = r sqrt(pi eps), r = +-(k-dp).
# (a) one stationary point (B_K, cut-off zeta_K), as a function of the phase; (b) the full operator with many cells.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
rng=np.random.default_rng(5)
def smin(A):
    lu=sla.splu(A.tocsc()); n=A.shape[0]; v=rng.normal(size=n)+1j*rng.normal(size=n); v/=np.linalg.norm(v); s=0
    for i in range(200):
        w=lu.solve(v); w=lu.solve(w,trans='H'); t=np.linalg.norm(w); v=w/t
        if abs(t-s)<1e-7*t: break
        s=t
    return 1/np.sqrt(t)
def smooth(t):
    t=np.clip(t,0,1); a=np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0); b=np.where(t<1,np.exp(-1/np.maximum(1-t,1e-300)),0); return a/(a+b)
zeta=lambda t: 1-smooth((np.abs(t)-2/3)*12)
def full(p,q,eta,mu,k,tau,r,x,y,n0,n1,cut=None):
    eps=eta/q**2; n=np.arange(n0,n1+1); a=np.sqrt(np.pi*eps); rho=r*a
    nn=n.astype(object); fr=np.array([(int(v)*(int(v)-1)//2*p)%q for v in nn])/q
    th=y+n*x+fr+n*(n-1.0)/2*eps
    V=np.pi*mu*np.sqrt(q)*eps*np.cos(2*np.pi*th+1j*tau)
    if cut is not None: V=V*zeta((n-cut)*q*eps)
    m=len(n); return sp.diags([np.full(m-1,-np.exp(rho)),2+V+np.pi*eps*k*k,np.full(m-1,-np.exp(-rho))],[-1,0,1],dtype=complex)/(np.pi*eps)
print('(a) one stationary point; min over 24 phases of sigma_min/(pi eps)')
for mu,k,tau,dp in ((1,0.5,0.3,0.1),(4,1.0,0.3,0.2),(4,0.2,0.1,0.05),(2,1.6,0.5,0.3)):
    for p,q in ((0,1),(1,2),(2,5)):
        row=[]
        for eta in (1e-2,2.5e-3,1e-3,4e-4):
            eps=eta/q**2; ell=1/(q*eps); best=9e9
            R=min(int(1.2*ell),int(14/(dp*np.sqrt(np.pi*eps))))
            for ph in np.arange(24)/24:
                x=0.0; xi=(q-1)*p/2; c=0.5-xi/(q*eps); ic=int(np.floor(c))
                for r in (k-dp,-(k-dp)):
                    best=min(best,smin(full(p,q,eta,mu,k,tau,r,x,ph,ic-R,ic+R,cut=c)))
            row.append(best)
        print(f"  mu={mu} k={k} tau={tau} |r|={k-dp:.2f} p/q={p}/{q}: "+"  ".join(f"eta={e:g}: {b:.4f}" for e,b in zip((1e-2,2.5e-3,1e-3,4e-4),row)))
print('(b) full operator, 12 cells, 6 random (x,y)')
for mu,k,tau,dp in ((1,0.5,0.3,0.1),(4,1.0,0.3,0.2),(4,0.2,0.1,0.05)):
    for p,q in ((0,1),(1,2),(2,5)):
        row=[]
        for eta in (1e-2,2.5e-3,1e-3):
            ell=q/eta; best=9e9; M=int(12*ell)
            for t in range(6):
                x,y=rng.random(2)
                for r in (k-dp,-(k-dp)): best=min(best,smin(full(p,q,eta,mu,k,tau,r,x,y,0,M)))
            row.append(best)
        print(f"  mu={mu} k={k} tau={tau} |r|={k-dp:.2f} p/q={p}/{q}: "+"  ".join(f"eta={e:g}: {b:.4f}" for e,b in zip((1e-2,2.5e-3,1e-3),row)))
print('(c) for comparison: tau=0 and k^2 inside a band (Lemma 4 must fail): mu=4, k=1, |r|=0.8, one stationary point')
for eta in (1e-2,1e-3):
    eps=eta; c=0.5; R=int(1.2/eta) if eta>=1e-2 else int(14/(0.2*np.sqrt(np.pi*eps)))
    v=[smin(full(0,1,eta,4,1.0,0.0,0.8,0.0,ph,-R,R,cut=c)) for ph in np.arange(400)/400]; print(f"   eta={eta:g}: min over 400 phases {min(v):.5f}")
