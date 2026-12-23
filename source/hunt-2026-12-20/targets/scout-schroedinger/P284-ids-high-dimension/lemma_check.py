"""Sanity check (not part of the proof) of Lemma 1 / Lemma 2 of CONSTRUCTOR.md on a discretized circle (d = 1).

H = -d^2/dx^2 + V on a circle of length M, V random with |V| <= K.  Cells of side h' <= h = pi/sqrt(Lam), Lam = max(pi^2, E0+K+3).
Ht = H + Lam * sum_{cells meeting {rho<m}} P_c.   theta = max(0, exp(-a rho) - exp(-a m)), rho = distance to a union of blocks.
Claims:  (*)  <theta^2 f, Ht f> >= (Lam-K-1)||theta f||^2 - exp(-2am)||f||^2   for all f
         (L2) ||theta psi||^2 <= (1/2) exp(-2am) ||psi||^2                     for psi in ran 1_{<=E0}(Ht)
The finite difference grid is fine compared with h.  a = (2+16 pi^2 d)^(-1/2) as in the text (d = 1)."""
import numpy as np, os
os.environ.setdefault("OMP_NUM_THREADS","1")
rng=np.random.default_rng(1)
def run(M,K,E0,m,ngrid):
    d=1; Lam=max(np.pi**2,E0+K+3); h=np.pi/np.sqrt(Lam); a=(2+16*np.pi**2*d)**-0.5
    ncell=int(np.ceil(M/h)); pts=ngrid; n=ncell*pts; dx=M/n; x=(np.arange(n)+.5)*dx
    V=np.repeat(rng.uniform(-K,K,size=int(np.ceil(M/0.5))),int(np.ceil(n/np.ceil(M/0.5))))[:n]
    D=np.zeros((n,n)); i=np.arange(n)
    D[i,i]=2/dx**2; D[i,(i+1)%n]=-1/dx**2; D[i,(i-1)%n]=-1/dx**2
    H=D+np.diag(V)
    blocks=[(0.15*M,0.18*M),(0.6*M,0.66*M)]
    def dist(x,b):
        lo,hi=b; dd=np.minimum(np.abs(((x-lo+M/2)%M)-M/2),np.abs(((x-hi+M/2)%M)-M/2)); dd[(x>=lo)&(x<=hi)]=0; return dd
    rho=np.min([dist(x,b) for b in blocks],axis=0)
    th=np.maximum(0,np.exp(-a*rho)-np.exp(-a*m))
    Ht=H.copy(); nc=0
    for c in range(ncell):
        s=slice(c*pts,(c+1)*pts)
        if (rho[s]<m).any(): Ht[s,s]+=Lam/pts; nc+=1
    # (*) : smallest eigenvalue of the symmetric part of th^2 Ht - (Lam-K-1) th^2 + exp(-2am)
    T=np.diag(th**2); S=(T@Ht+Ht@T)/2-(Lam-K-1)*T+np.exp(-2*a*m)*np.eye(n)
    lmin=np.linalg.eigvalsh(S)[0]
    w,U=np.linalg.eigh(Ht); P=U[:,w<=E0]
    ratio=np.linalg.eigvalsh(P.T@T@P)[-1]/(0.5*np.exp(-2*a*m)) if P.shape[1] else 0
    N0=(np.linalg.eigvalsh(H)<=E0).sum(); 
    print(f"M={M} K={K} E0={E0} m={m} grid={n}: min eig in (*) = {lmin:.3e} (claim >= 0);  max||theta psi||^2/(e^(-2am)/2) = {ratio:.3e} (claim <= 1);  dim ran1(H)={N0}, dim ran1(Ht)={P.shape[1]}, cells={nc}")
run(40,1.0,2.0,8,12); run(60,2.0,5.0,12,12); run(60,0.5,1.0,15,14); run(80,3.0,10.0,20,10); run(120,1.0,3.0,30,8)
