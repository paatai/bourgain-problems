"""Constraints: generations 1..J, parameters: generations 1..J+m. Smallest sup norm of u for given data (LP)."""
import numpy as np,sys,time
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from linear_test import system
rng=np.random.default_rng(1)
def minsup(A,t):
    n=A.shape[1]
    c=np.zeros(n+1);c[-1]=1
    Aeq=np.hstack([A,np.zeros((A.shape[0],1))])
    I=np.eye(n);o=np.ones((n,1))
    Aub=np.vstack([np.hstack([I,-o]),np.hstack([-I,-o])])
    r=linprog(c,A_ub=csr_matrix(Aub),b_ub=np.zeros(2*n),A_eq=Aeq,b_eq=t,bounds=[(None,None)]*n+[(0,None)],method='highs')
    return r.fun if r.status==0 else np.nan
for tau in (0.2,0.5,0.8):
    for m in (0,1,2,3):
        row=[]
        for J in range(2,8 if m<3 else 7):
            A,g=system(J+m,tau);A=A[g<=J]
            t=np.zeros(A.shape[0]);t[0]=1
            a=minsup(A,t);b=max(minsup(A,rng.choice([-1.,1.],A.shape[0])) for _ in range(3))
            row.append('%.2f/%.2f'%(a,b))
        print('tau',tau,'m',m,'J=2..: delta at gen 1 / random signs:',' '.join(row),flush=True)
