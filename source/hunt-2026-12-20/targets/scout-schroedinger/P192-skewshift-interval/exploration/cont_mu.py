"""h_phi=-d^2/ds^2+mu cos(s^2+phi): float computation of E_1..E_4 (finite differences, Richardson)"""
import numpy as np, sys
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize_scalar
def lev(mu,phi,S,ds,par,j):
    n=int(round(S/ds));s=(np.arange(n)+0.5)*ds;V=mu*np.cos(s*s+phi)
    d=2/ds**2+V;d[0]+=(-1 if par==0 else 1)/ds**2
    return eigh_tridiagonal(d,-np.ones(n-1)/ds**2,select='i',select_range=(j,j),eigvals_only=True)[0]
def rich(mu,phi,S,ds,par,j): 
    a=lev(mu,phi,S,ds,par,j);b=lev(mu,phi,S,ds/2,par,j);return (4*b-a)/3
for mu in (4.2,4.3,4.4,4.5,4.6):
    S,ds=30,0.01
    r2=minimize_scalar(lambda p:-rich(mu,p,S,ds,1,0),bounds=(3.3,4.0),method='bounded',options=dict(xatol=1e-4))
    r3=minimize_scalar(lambda p:rich(mu,p,S,ds,0,1),bounds=(3.6,4.5),method='bounded',options=dict(xatol=1e-4))
    print(f"mu={mu} max E2 {-r2.fun:.7f} at phi={r2.x:.4f}; min E3 {r3.fun:.7f} at phi={r3.x:.4f}; width {r3.fun+r2.fun:.7f}",flush=True)
g=np.linspace(0,2*np.pi,129)[:-1]
for mu in (4.5,):
    E=np.array([[lev(mu,p,22,0.01,0,0),lev(mu,p,22,0.01,1,0),lev(mu,p,22,0.01,0,1),lev(mu,p,22,0.01,1,1)] for p in g])
    print('global: max E1 %.4f max E2 %.5f min E3 %.5f min E4 %.4f'%(E[:,0].max(),E[:,1].max(),E[:,2].min(),E[:,3].min()))
    for p,e in zip(g[::8],E[::8]): print(round(p,3),np.round(e,4))
