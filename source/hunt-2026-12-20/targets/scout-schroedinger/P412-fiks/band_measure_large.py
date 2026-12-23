# Continuation of band_measure.py to larger denominators near the predicted transition s ~ 0.0177 (lam u sin(pi s) = 1).
# Same quantity: sum over the q top eigenvalue branches of |E_j(0) - E_j(1/2)|  (a LOWER bound for the total band length), |n-m| <= L.
import numpy as np
from band_measure import bands
lam=1.5; u=12.0
for L in (6,9):
    for s in (0.005,0.01,0.015,0.0175,0.02,0.025,0.03):
        out=[]
        for (p,q) in ((13,21),(21,34),(34,55),(55,89)):
            m,lo,hi=bands(p,q,lam,u,s,0.1234,L); out.append('%d/%d: %.5f'%(p,q,m))
        print('L=%d s=%.4f lam*u*sin(pi s)=%.3f '%(L,s,lam*u*np.sin(np.pi*s)),' | '.join(out),flush=True)
