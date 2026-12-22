"""Audit P192, floating point only: scan of all phases with float_eigs.py (Neumann and Dirichlet at S=26)."""
import numpy as np, time
from float_eigs import eigs
t0=time.time(); rows=[]
M=126
for i in range(M):
    phi=2*np.pi*i/M
    a=eigs(phi,26.0,10,bc='N',k=2); b=eigs(phi,26.0,10,bc='D',k=2)
    evN=np.sort(np.concatenate(a)); evD=np.sort(np.concatenate(b))
    rows.append((phi,evN[:3],evD[:3],a[0][:2],a[1][:2]))
    print(f"{phi:.4f}  N: {evN[0]:.6f} {evN[1]:.6f} {evN[2]:.6f}   D: {evD[0]:.6f} {evD[1]:.6f} {evD[2]:.6f}  even {a[0][0]:.4f} {a[0][1]:.4f} odd {a[1][0]:.4f} {a[1][1]:.4f}")
r2=max(rows,key=lambda r:r[2][1]); r3=min(rows,key=lambda r:r[1][2])
print("max E2 (Dirichlet value):",r2[2][1],"at",r2[0],"; min E3 (Neumann value):",r3[1][2],"at",r3[0],time.time()-t0,"s")
