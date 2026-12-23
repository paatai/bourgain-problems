# floating point (DOP853): smallest distance of an angle to beta mod pi, first 160 phases, then a fine grid around the critical phases
import numpy as np
from check_angles import psi
def dist(mu,S,be,ph):
    d=[]
    for x in psi(mu,S,ph):
        y=(x-be)/np.pi; y-=np.rint(y); d.append(y*np.pi)
    return d
for mu,S,be in ((2,8,1.177),(3,8,2.174),(4,10,.189),(4.5,16,1.342)):
    g=np.arange(160)*2*np.pi/160; D=np.array([dist(mu,S,be,p) for p in g]); res=[]
    for sgn in (1,-1):
        X=np.where(sgn*D>0,sgn*D,9); i,j=np.unravel_index(X.argmin(),X.shape); lo,hi=g[i]-2*np.pi/160,g[i]+2*np.pi/160
        for _ in range(4):
            h=np.linspace(lo,hi,17); v=np.array([sgn*dist(mu,S,be,p)[j] for p in h]); v=np.where(v>0,v,9); m=v.argmin(); lo,hi=h[max(m-1,0)],h[min(m+1,16)]
        res.append((v.min(),h[m]%(2*np.pi),'even' if j==0 else 'odd'))
    print('mu=%g beta=%g  nearest from above %.6f (phi=%.5f, %s)  from below %.6f (phi=%.5f, %s)  half-length of the free arc %.6f'%(mu,be,*res[0],*res[1],(res[0][0]+res[1][0])/2))
