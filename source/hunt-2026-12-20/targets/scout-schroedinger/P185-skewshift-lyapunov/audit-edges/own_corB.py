# Corollary B: (8.1), (8.2), upper bound for the spectrum; own computation.
import subprocess,numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import fresnel
# int cos(s^2+b) ds = sqrt(pi) cos(b+pi/4)
for b in (0.3,3*np.pi/4): 
    S,C=fresnel(1e8); print('int cos(s^2+b), b=%.4f: %.6f  sqrt(pi)cos(b+pi/4)=%.6f'%(b,2*np.sqrt(np.pi/2)*(np.cos(b)*0.5-np.sin(b)*0.5),np.sqrt(np.pi)*np.cos(b+np.pi/4)))
# ground state of h_{mu,3pi/4} by finite differences on [-S,S]
def e0(mu,S=60,h=0.01):
    s=np.arange(-S,S+h/2,h); d=2/h**2+mu*np.cos(s*s+3*np.pi/4); e=np.full(len(s)-1,-1/h**2)
    w=eigh_tridiagonal(d,e,select='i',select_range=(0,1),eigvals_only=True); return w
for mu in (0.5,1,1.5,2): print('mu=%g: two lowest eigenvalues of h_{mu,3pi/4}: '%mu,e0(mu))
# lowest spectrum of L+V on a long interval, in units of pi eps, several alpha near p/q and mu in [1,2]
rng=np.random.default_rng(3)
for p,q in ((0,1),(1,2),(2,5),(5,13)):
    for eta in (1e-2,1e-3):
        for mu in (1.0,2.0):
            eps=eta/q**2; cells=60 if q<13 else 25; M=int(cells*q/eta); best=9
            M=min(M,3000000)
            x,y=rng.random(2); n=np.arange(M); nn=(n*(n-1)//2)
            fr=((nn%q)*p%q)/q
            # quadratic phase in integers modulo 2^52 to avoid rounding
            E=int(round(eps*2**52)); ph=np.array((nn.astype(object)*E)%(2**52),dtype=float)/2**52 if M<=400000 else None
            if ph is None:
                a=np.uint64(E); ph=((nn.astype(np.uint64)*a)&np.uint64(2**52-1)).astype(float)/2**52
            V=np.pi*mu*np.sqrt(q)*eps*np.cos(2*np.pi*(y+(n*x)%1+fr+ph))
            w=eigh_tridiagonal(2+V,np.full(M-1,-1.0),select='i',select_range=(0,0),eigvals_only=True)
            print(f"p/q={p}/{q} eta={eta:g} mu={mu}: min spec(L+V)/(pi eps) = {w[0]/(np.pi*eps):.4f}  ({M*q*eps:.0f} cells)")
