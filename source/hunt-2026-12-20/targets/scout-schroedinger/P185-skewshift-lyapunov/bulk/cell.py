# check of the cell asymptotics: norm of the exact cell matrix (interaction picture) as a function of Gamma_K only, and the phase structure
import numpy as np
from math import gcd
rng=np.random.default_rng(1)
def gauss(q,p):
    n=np.arange(q); 
    return np.array([np.exp(2j*np.pi*(p*n*(n-q)/(2*q)-n*j/q)).sum()/q for j in range(q)])
def cell(q,p,eps,A,E,x,y,K,tau=0.0):
    al=p/q+eps; lam=A*np.sqrt(q*eps); kap=np.arccos(E/2)
    xi=q*x+(q-1)*p/2; cK=0.5-(xi+K)/(q*eps); l=1/(q*eps)
    n=np.arange(int(np.floor(cK-l/2))+1,int(np.floor(cK+l/2))+1).astype(np.longdouble)
    th=(y+n*x+ (n*(n-1)/2)*np.longdouble(al))%1
    v=(lam*np.cos(2*np.pi*th.astype(float)+1j*tau))/(2*np.sin(kap))
    ph=np.exp(-2j*kap*(n.astype(float)-np.floor(cK)))
    M=np.eye(2,dtype=complex)
    for vv,pp in zip(v,ph):
        N=np.array([[1,pp],[-1/pp,-1]])
        M=M+1j*vv*(N@M)
    Gam=(2*np.pi*(y-(eps/2)*cK**2)+np.angle(gauss(q,p)[K%q]))%(2*np.pi)
    return M,Gam
for (q,p,eps,A,E) in [(1,0,2e-4,4,1.2),(3,1,4e-5,4,1.45),(5,2,1.5e-5,3,0.9)]:
    s=A/(2*np.sin(np.arccos(E/2))); 
    out=[]
    for i in range(24):
        x,y=rng.random(2); K=int(rng.integers(-3,4)); 
        # choose y so that Gamma takes one of 4 prescribed values
        M,G=cell(q,p,eps,A,E,x,0.0,K); target=(i%4)*np.pi/3+0.2
        y=((target-G)/(2*np.pi))%1
        M,G=cell(q,p,eps,A,E,x,y,K)
        out.append((i%4,np.linalg.norm(M,2)))
    out=np.array(out)
    print(f"q={q} p={p} eps={eps} s={s:.3f}, 2q kappa/pi mod 1={(2*q*np.arccos(E/2)/np.pi)%1:.3f}, exp(s^2/4)={np.exp(s*s/4):.3f}")
    for g in range(4):
        o=out[out[:,0]==g,1]; print("  Gamma class",g,"norms",np.round(o,3))
