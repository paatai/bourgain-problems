# Floating point check of Lemma 7(c): sup over traceless M, |M|=1, of |<rho_g phi, phi>| (N mu)^{1/3}, g = exp(mu M). Not used in the proofs.
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(1)
def a0(t):
    out=np.zeros_like(t); m=np.abs(t)<0.5
    out[m]=np.exp(-1/(1-4*t[m]**2)); return out
def phi(th,N):
    t=np.tan(th); m=np.abs(t)<0.5
    v=np.zeros_like(th,dtype=complex); v[m]=a0(t[m])*np.exp(1j*N*np.exp(t[m])); return v
def ip(N,g,n=400001):
    th=np.linspace(-0.4637,0.4637,n); gi=np.linalg.inv(g)
    c,s=np.cos(th),np.sin(th)
    x=gi[0,0]*c+gi[0,1]*s; y=gi[1,0]*c+gi[1,1]*s
    jac=1/np.sqrt(x*x+y*y)
    th2=np.arctan(y/x)   # directions mod pi
    p=phi(th,N); q=jac*phi(th2,N)
    return abs(np.trapezoid(q*np.conj(p),th))/np.trapezoid(abs(p)**2,th)
for N in (1e3,1e4):
    for mu in (3/N,10/N,30/N,100/N):
        if mu>0.05: continue
        best=0
        for _ in range(150):
            p,q,r=rng.normal(size=3); M=np.array([[p,q],[r,-p]]); M/=np.linalg.norm(M,2)
            best=max(best,ip(N,expm(mu*M)))
        print(f"N={N:.0f} N*mu={N*mu:.0f} max|<>|={best:.4f}  times (N mu)^(1/3): {best*(N*mu)**(1/3):.3f}",flush=True)
# the slowest direction: P(t) = r - 2pt - qt^2 = 1 - t + t^2/2, so that P(t)e^t = 1 + O(t^3)
print("slowest direction M = [[1/2,-1/2],[1,-1/2]] (normalised)")
M=np.array([[0.5,-0.5],[1.0,-0.5]]); M/=np.linalg.norm(M,2)
for N,mu in ((1e6,1e-4),(1e7,1e-4),(1e8,1e-4),(1e9,1e-4)):
    v=ip(N,expm(mu*M),n=2000001)
    print(f"N={N:.0e} N*mu={N*mu:.0e} |<>|={v:.4f}  times (N mu)^(1/3): {v*(N*mu)**(1/3):.3f}",flush=True)
