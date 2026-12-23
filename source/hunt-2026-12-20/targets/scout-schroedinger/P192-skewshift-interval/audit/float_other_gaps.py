"""Audit P192, floating point: common gaps of the family h_phi = -d^2/ds^2 + mu cos(s^2+phi), all phi, between the k-th and the (k+1)-th
eigenvalue, for other mu and k = 1,2,3,4.  Grid in phi with 63 points and then a local refinement of max E_k (Dirichlet) and min E_{k+1} (Neumann)."""
import numpy as np
from float_eigs import eigs
S=24.0
def spec(phi,mu,bc): return np.sort(np.concatenate(eigs(phi,S,10,mu=mu,bc=bc,k=3)))[:5]
g=np.arange(63)*2*np.pi/63
def refine(f,t0,h,it=12):
    a,b=t0-h,t0+h; r=(np.sqrt(5)-1)/2; c,d=b-r*(b-a),a+r*(b-a); fc,fd=f(c),f(d)
    for _ in range(it):
        if fc>fd: b,d,fd=d,c,fc; c=b-r*(b-a); fc=f(c)
        else: a,c,fc=c,d,fd; d=a+r*(b-a); fd=f(d)
    return max(fc,fd)
for mu in (1.0,1.5,2.0,2.5,3.0,3.5,4.0,4.5,5.0,5.1,5.2,6.0,7.0,8.0,9.0,10.0,12.0,14.0,16.0):
    D=np.array([spec(p,mu,'D') for p in g]); N=np.array([spec(p,mu,'N') for p in g]); h=g[1]; out=[]
    for k in (1,2,3,4):
        i=int(np.argmax(D[:,k-1])); j=int(np.argmin(N[:,k])); up,lo=D[i,k-1],N[j,k]
        if lo-up>-0.05*abs(lo):
            up=max(up,refine(lambda t:spec(t,mu,'D')[k-1],g[i],h)); lo=min(lo,-refine(lambda t:-spec(t,mu,'N')[k],g[j],h))
        out.append(f"k={k}: ({up:.4f},{lo:.4f}) {'GAP' if up<lo and up<-1e-3 else '-'}")
    print(f"mu={mu:5.1f}  "+"   ".join(out),flush=True)
