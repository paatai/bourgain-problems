"""Audit P192, floating point: best constants in Lemma 2 and Lemma 3.
Lemma 2: |sum zeta_K V_K' f g| <= C sqrt(eta) (|Df|+sqrt(eps)|f|)(|Dg|+sqrt(eps)|g|).
Computed: c2 = || (L+eps)^(-1/2) zeta_K V_K' (L+eps)^(-1/2) || / sqrt(eta)  (V_K' real, so the norm is the largest |eigenvalue| of the pencil
 (zeta_K V_K', L+eps)).  C >= c2/2 and C <= c2 up to the equivalence of the two norms.
V_K' = V - V_K is computed directly from the definition of V and from |beta_K|, arg beta_K (no use of the exponential sums of the text).
Lemma 3: c3 = R * || (L+eps)^(-1/2) 1_{|s|>=R} zeta_K V_K 1_{|s|>=R} (L+eps)^(-1/2) || , f supported in |s_n|>=R."""
import numpy as np, sys
from math import gcd, pi, sqrt
from fractions import Fraction as Fr
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh, splu, LinearOperator
MU=4.5
def zeta(t):                      # smooth, 1 on [-2/3,2/3], 0 outside [-3/4,3/4]
    a=np.clip((np.abs(t)-2/3)/(3/4-2/3),0,1)
    def h(x): return np.where(x>0,np.exp(-1/np.maximum(x,1e-12)),0)
    return h(1-a)/(h(1-a)+h(a))
def norm_pencil(W,eps):
    n=len(W); A=diags([-np.ones(n-1),(2+eps)*np.ones(n),-np.ones(n-1)],[-1,0,1],format='csc')
    lu=splu(A); Mi=LinearOperator((n,n),matvec=lu.solve,dtype=float)
    M=diags(W); 
    e=eigsh(M,k=1,M=A,Minv=Mi,which='LM',return_eigenvectors=False,tol=1e-4,ncv=30)
    return abs(e[0])
def run(p,q,eta,x,K,y=0.0,R=(2,4,8)):
    eps=eta/q**2; lam=pi*MU*sqrt(q)*eps; ell=1/(q*eps)
    kap=q*x+(q-1)*p/2; cK=0.5-(kap+K)/(q*eps)
    n0=int(np.floor(cK-ell)); n=np.arange(n0,n0+int(2*ell)+2); m=n-cK
    # phase of the potential, exactly reduced:  y+nx+n(n-1)p/(2q)+n(n-1)eps/2 ; use integers for the rational part
    nn=n.astype(object); rat=np.array([float(Fr(int(a)*(int(a)-1)*p % (2*q),2*q)) for a in nn])
    # n x + n(n-1) eps/2 = (eps/2)(m^2-cK^2) - n (kap+K)/q + n x  ->  use  n x - n(kap+K)/q = -n((q-1)p/2+K)/q
    r2=np.array([float(Fr(int(a)*((q-1)*p+2*K) % (2*q),2*q)) for a in nn])
    th=rat-r2+eps/2*m*m                      # = theta_n - (y - eps cK^2/2)   (x enters only through cK)
    b=np.exp(2j*pi*(rat-r2))                 # q-periodic, mean value = beta_K
    beta=b[:q].mean(); assert abs(abs(beta)-1/sqrt(q))<1e-9, (abs(beta)*sqrt(q))
    out=[];z=zeta(m/ell)
    for y0 in (0.0,0.25):
        V=lam*np.cos(2*pi*(y0+th)); VK=lam*np.real(np.exp(2j*pi*(y0+eps/2*m*m))*beta); Vp=V-VK
        c2=norm_pencil(z*Vp,eps)/sqrt(eta) if q>1 else 0
        s=sqrt(pi*eps)*np.abs(m); c3=[]
        for r in R:
            # f supported in |s|>=r : restrict to the two half lines (Dirichlet at |s|=r)
            best=0
            for side in (m>0,m<0):
                idx=np.where(side&(s>=r))[0]
                if len(idx)>50: best=max(best,norm_pencil((z*VK)[idx],eps))
            c3.append(best*r)
        out.append((c2,c3))
    return out
rng=np.random.default_rng(3)
print(" q   p    eta     x       K |  c2 (y0=0, 1/4)       |  c3 for R=2,4,8 (y0=0)")
for eta in (0.05,0.01,0.002):
    for q in (1,2,3,4,5,8,13,21,32,45,64):
        if q/eta>40000: continue
        ps=[p for p in range(1,q+1) if gcd(p,q)==1]; 
        for p in (ps if len(ps)<=2 else [ps[0],ps[len(ps)//2]]):
            x=rng.random(); K=int(rng.integers(-3,q+3))
            o=run(p,q,eta,x,K)
            print(f"{q:3d} {p:3d} {eta:7.4f} {x:.4f} {K:4d} | {o[0][0]:8.4f} {o[1][0]:8.4f}   | "+" ".join(f"{c:7.3f}" for c in o[0][1]),flush=True)
