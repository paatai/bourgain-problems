"""Audit P192, floating point: for which mu do the operators h_phi (all phi) have a common gap above the second eigenvalue?
max_phi E2 (Dirichlet at S=26, upper value) and min_phi E3 (Neumann at S=26, lower value), golden section over phi."""
import numpy as np
from float_eigs import eigs
def E(phi,mu,bc,k): return np.sort(np.concatenate(eigs(phi,26.0,10,mu=mu,bc=bc,k=2)))[k-1]
def opt(f,a,b,n=13,it=14):
    g=np.linspace(a,b,n); v=[f(t) for t in g]; i=int(np.argmax(v)); a,b=g[max(i-1,0)],g[min(i+1,n-1)]
    r=(np.sqrt(5)-1)/2; c,d=b-r*(b-a),a+r*(b-a); fc,fd=f(c),f(d)
    for _ in range(it):
        if fc>fd: b,d,fd=d,c,fc; c=b-r*(b-a); fc=f(c)
        else: a,c,fc=c,d,fd; d=a+r*(b-a); fd=f(d)
    return (c,fc) if fc>fd else (d,fd)
for mu in (3.8,4.0,4.2,4.3,4.4,4.5,4.6,4.7,4.8,5.0,5.2):
    p2,e2=opt(lambda t:E(t,mu,'D',2),3.0,4.6); p3,e3=opt(lambda t:-E(t,mu,'N',3),3.0,4.6)
    print(f"mu={mu:.2f}: max E2={e2:.5f} at phi={p2:.3f}; min E3={-e3:.5f} at phi={p3:.3f}; common gap {'OPEN, length %.5f'%(-e3-e2) if -e3>e2 else 'closed'}",flush=True)
