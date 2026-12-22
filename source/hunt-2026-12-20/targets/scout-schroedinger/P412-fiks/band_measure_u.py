# Does the leading-order criterion x := lam |u| sin(pi s) = 1 become accurate as u -> infinity?  Same quantity as band_measure.py
# (lower bound for the total band length), multiplied by u/2 so that s=0, u=infinity gives 4.
import numpy as np
from band_measure import bands
lam=1.5
for u in (12.,24.,48.,100.,400.):
    for x in (0.5,0.8,0.95,1.05,1.2,1.4,1.7):
        s=np.arcsin(x/(lam*u))/np.pi; out=[]
        for (p,q) in ((13,21),(21,34),(34,55)):
            m,lo,hi=bands(p,q,lam,u,s,0.1234,6); out.append('%d/%d: %.5f'%(p,q,m*u/2))
        print('u=%5g x=%.2f s=%.6f  (AMO, leading order: 4-4x=%.2f)  '%(u,x,s,max(0,4-4*x)),' | '.join(out),flush=True)
