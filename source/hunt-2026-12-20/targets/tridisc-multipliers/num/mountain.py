"""Gram norm Lambda_N (gram.py) for structured third orders.  Numerical experiment, not a proof.
Positions 0..N-1; order 1 = left to right, order 2 = right to left, order 3 (listed from the top letter down):
  mountain : heights increase towards the middle (left and right interleaved)
  valley   : heights increase towards the two ends
  zigzag   : bit reversal
usage: python3 mountain.py m Nmin Nmax"""
import sys, time, numpy as np
from gram import Lam
def mountain(N):
    c=(N-1)/2
    return sorted(range(N), key=lambda i:(abs(i-c), i))
def valley(N): return mountain(N)[::-1]
def zigzag(N):
    k=max(1,int(np.ceil(np.log2(N))))
    return sorted(range(N), key=lambda i:int(format(i,'0%db'%k)[::-1],2))
m,N0,N1=map(int,sys.argv[1:4])
for N in range(N0,N1+1):
    nat=list(range(N)); rev=nat[::-1]
    for name,f in (('mountain',mountain),('valley',valley),('bitrev',zigzag)):
        t=time.time()
        b,u,r,G=Lam(N,m,[nat,rev,f(N)],rounds=5,iters=500,tol=4e-3)
        print('N',N,'m',m,name,f(N),'Lambda %.4f (upper for last rho %.4f)'%(b,u),'rho',np.round(r,3),'t=%.0f'%(time.time()-t),flush=True)
