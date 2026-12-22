"""Place 10, part 4: numerical norm of T_E^{(j)}T_{E'}^{(j-1)} in Fourier variables, against the bound sqrt(1-(1-s^2)/4) of g3 and against
the spectral radius of T_E (x-space, g3 part 5). (T_E f)^(k) = e^{-ikE} (r^)(-k) (Uf)^(-k), kernel of U: M(kl)."""
import numpy as np
from scipy.special import k0,y0
def M(p):
    a=2*np.sqrt(np.abs(p)); return np.where(p>0,(2/np.pi)*k0(np.maximum(a,1e-300)),-y0(np.maximum(a,1e-300)))
def grid(kmax,n1,n2):
    x,w=np.polynomial.legendre.leggauss(n1); a,b=np.log(1e-7),0.0; u=(b-a)/2*x+(a+b)/2; k1=np.exp(u); w1=w*(b-a)/2*k1
    # panels of Gauss-Legendre on [1,kmax]
    P=int(n2/10); ed=np.linspace(1,kmax,P+1); xg,wg=np.polynomial.legendre.leggauss(10)
    k2=np.concatenate([(ed[i+1]-ed[i])/2*xg+(ed[i]+ed[i+1])/2 for i in range(P)]); w2=np.concatenate([(ed[i+1]-ed[i])/2*wg for i in range(P)])
    k=np.concatenate([k1,k2]); w=np.concatenate([w1,w2]); return np.concatenate([-k[::-1],k]),np.concatenate([w[::-1],w])
def unif(lo,hi): return lambda k: np.exp(-1j*k*(lo+hi)/2)*np.sinc(k*(hi-lo)/2/np.pi)
def two(k): return 0.5*(unif(-1,-.75)(k)+unif(.75,1)(k))
def norm(rj,ri,E1,E2,kmax=60,n1=160,n2=1200,it=300):
    k,w=grid(kmax,n1,n2); W=np.sqrt(w)
    # T_{E1}^{(j)} T_{E2}^{(j-1)} = R_{E1}K_j U R_{E2} K_{i} U ; norm = || K_j U R_{E2} K_i ||
    A=(rj(k)[:,None]*M(np.outer(k,k))*W[:,None])*W[None,:]         # K_j U
    idx=np.arange(len(k))[::-1]                                     # l -> -l
    B=A*np.exp(-1j*k*E2)[None,:]; B=B[:,idx]*ri(k)[None,:]          # (R g)^(k)=e^{-ikE}g^(-k)
    v=np.random.default_rng(1).normal(size=len(k))*np.exp(-np.abs(k)/3)+0j; v/=np.linalg.norm(v); s=0
    for _ in range(it): u=B@v; z=B.conj().T@u; s=np.sqrt(np.linalg.norm(z)); v=z/np.linalg.norm(z)
    return s
u=unif(-1,1)
for name,rj,ri in (("uniform/uniform",u,u),("two-block/two-block",two,two),("two-block/uniform",two,u),("narrow [0,.5]/uniform",unif(0,.5),u)):
    print("%-24s"%name," ".join("E=%.1f: %.5f"%(E,norm(rj,ri,E,E)) for E in (-1.5,-0.5,0,0.5,1.0,2.0)))
print("resolution check, uniform, E=0: kmax 60 -> 120:",norm(u,u,0,0),norm(u,u,0,0,120,200,2400,200))
