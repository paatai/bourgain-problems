# Best constant 4 sup F'^2 + sup F^2/(4 sin^2(phi/2)) in the family F = min(al*phi, 2 be sin(phi/2)) on [0,pi], symmetric, int F^2 = pi
import numpy as np
ph=np.linspace(0,np.pi,20001); d=ph[1]-ph[0]
best=(9,)
for al in np.linspace(0.385,0.5,231):
    lo,hi=0.3,0.8
    f=lambda be: 2*np.trapezoid(np.minimum(al*ph,2*be*np.sin(ph/2))**2,ph)-np.pi
    if f(hi)<0: continue
    for _ in range(50):
        m=(lo+hi)/2
        if f(m)<0: lo=m
        else: hi=m
    c=4*al**2+hi**2
    if c<best[0]: best=(c,al,hi)
print("best constant, al, be:",best)
