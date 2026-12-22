import numpy as np
from scipy.linalg import eigh_tridiagonal
def lev(lam,y,T,dt,m=3):
    n=int(round(T/dt));t=(np.arange(n)+0.5)*dt;V=lam*np.cos(2*np.pi*(y+t*t/2))
    out=[]
    for par in (0,1):
        d=2/dt**2+V;d[0]+=(-1 if par==0 else 1)/dt**2
        out.append(eigh_tridiagonal(d,-np.ones(n-1)/dt**2,select='i',select_range=(0,m-1),eigvals_only=True))
    return out
for (T,dt) in ((6,.01),(10,.01),(10,.005),(16,.005)):
    for lam in (10,12,13,14,15,16,17):
        ya=np.linspace(.54,.60,25);yb=np.linspace(.55,.70,31)
        # coarse global check
        yg=np.arange(40)/40;G=[lev(lam,y,T,dt) for y in yg]
        m2=max([g[1][0] for g in G]);m3=min([g[0][1] for g in G])
        a=max(m2,max(lev(lam,y,T,dt)[1][0] for y in ya));b=min(m3,min(lev(lam,y,T,dt)[0][1] for y in yb))
        print(f"T={T} dt={dt} lam={lam} maxE2 {a:.4f} minE3 {b:.4f} gap {b-a:.4f}",flush=True)
