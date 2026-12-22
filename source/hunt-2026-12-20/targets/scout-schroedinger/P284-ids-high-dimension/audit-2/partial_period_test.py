"""Lattice analogue of Lemma 5' (stabiliser of rank 1 in dimension 2) and of the full-rank case (1 core).

Lieb lattice, potential f_j(omega + alpha n_1) depends only on n_1 (period lattice {0} x Z), alpha = p/q.
Fibre operator at momentum k in the n_2 direction: 3q x 3q.  H^0 has a flat band at 0 with mass 1/3.
Prediction of the claim: the jump disappears for almost every f.
Full-rank case without hopping: Omega finite, f(T_n omega) takes finitely many values: jumps for EVERY f.
"""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(v,'1')
import numpy as np, time
from scipy.linalg import eigvalsh
from flatband_test import Q

def fibre(q,k,V):
    H=np.zeros((3*q,3*q),complex); x=np.arange(q); a=3*x
    H[a,3*x+1]+=1; H[a,3*((x-1)%q)+1]+=1; H[a,3*x+2]+=1+np.exp(-1j*k)
    H=H+H.conj().T; H[np.arange(3*q),np.arange(3*q)]+=V.reshape(-1); return H

deltas=[1e-1,3e-2,1e-2,3e-3,1e-3,3e-4,1e-4]
print('delta                     ',' '.join('%8.0e'%d for d in deltas))
for p,q in ((21,34),(55,89)):
    rng=np.random.default_rng(5); M=6; a=rng.uniform(-1,1,(3,M+1)); b=rng.uniform(-1,1,(3,M+1))
    def f(om,sym=False):
        u=om+p*np.arange(q)/q; V=np.zeros((q,3))
        for j in range(3):
            for m in range(M+1): V[:,j]+=np.exp(-0.5*m)*(a[j,m]*np.cos(2*np.pi*m*u)+b[j,m]*np.sin(2*np.pi*m*u))
        return V
    for name,g in (('f=0',lambda om:np.zeros((q,3))),('random f(n_1)',f),('0.1*random f(n_1)',lambda om:0.1*f(om))):
        t=time.time(); ev=[]
        for om in ((0.123,0.123+0.37/q,0.123+0.71/q) if name!='f=0' else (0.1,)):
            V=g(om)
            for k in (np.arange(97)+0.5)*2*np.pi/97: ev.append(eigvalsh(fibre(q,k,V)))
        print('q=%d %-20s'%(q,name),' '.join('%8.5f'%z for z in Q(np.concatenate(ev),deltas)),' (%.0f s)'%(time.time()-t),flush=True)
