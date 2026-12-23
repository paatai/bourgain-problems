import numpy as np
from cont import *
C=Cont(3,Ny=40)
c0=np.array([81.597,44.106,58.094,33.063,19.789,11.51])
for fac in (1.4,1,0.7,0.5,0.35,0.25,0.15):
    c=c0*fac
    g=C.gap(c,2);E=g[3]
    print(fac,'gap2',g[:3],'argmax',C.y[E[:,0].argmax()],'argmin',C.y[E[:,1].argmin()])
c=c0
E12,_=C.eig(c,1);E34,_=C.eig(c,3)
g=lambda y:sum(c[2*d-2]*np.cos(2*np.pi*d*y)+c[2*d-1]*np.sin(2*np.pi*d*y) for d in (1,2,3))
for iy in range(0,40,2): print(round(C.y[iy],3),np.round(E12[iy],4),np.round(E34[iy],4),round(g(C.y[iy]),2))
