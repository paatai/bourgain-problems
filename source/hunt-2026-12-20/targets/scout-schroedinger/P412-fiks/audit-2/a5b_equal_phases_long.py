# Audit script 5b.  Floating point.  Continuation of a5_equal_phases.py: longer times for the fastest starts (equal phases).
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
from a5_equal_phases import evolve,w
th=0.1234; q2=1/np.sqrt(2)
for (lam,u,j) in ((1.25,4.5,9),(1.25,2.0,6)):
    Ts=(300.,600.,1200.,2400.); M=[]; ed=0
    for T in Ts:
        m2,r2,nrm,edge=evolve(lam,u,th+j*w,th+j*w,((0,1,q2),(1,0,q2)),1100,36,T); M.append(m2); ed=max(ed,edge)
    print('lam=%.2f u=%.1f equal phases, start (j,j+1), j=%d: '%(lam,u,j)+' '.join('M2(%g)=%.1f'%x for x in zip(Ts,M))+' | exponents '+' '.join('%.2f'%np.log2(M[i+1]/M[i]) for i in range(3))+' | max edge %.0e'%ed,flush=True)
