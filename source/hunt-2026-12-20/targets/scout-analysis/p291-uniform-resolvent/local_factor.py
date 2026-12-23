"""Sanity check (floating point, not part of the proof): the local factor
   Lambda(M) = (sum_{l mod M} |S_M(l)/N_M|^p)^(2/p) * N_M / M^(n-1),  p = 2n/(n-2),
   S_M(l) = sum_{b mod M, M | b.b} e(b.l/M),  N_M = S_M(0),
computed by an n-dimensional FFT of the indicator of the cone {b mod M : M | b.b}."""
import numpy as np, itertools, sys
def Lam(n,M):
    g=np.indices((M,)*n).reshape(n,-1)
    Q=(g**2).sum(0)%M
    ind=(Q==0).astype(float).reshape((M,)*n)
    S=np.fft.fftn(ind)            # S(l) = sum_b ind(b) e(-b.l/M); |S| is the same as for e(+b.l/M)
    N=ind.sum(); p=2*n/(n-2)
    return (np.sum(np.abs(S/N)**p))**(2/p)*N/M**(n-1), N
for n,Ms in [(3,[3,5,7,9,25,49]),(4,[3,5,7,9,11,15]),(5,[3,5,7,9,25]),(6,[3,5,7,9,11]),(8,[3,5,7])]:
    out=[]
    for M in Ms:
        if M**n>3e7: continue
        L,N=Lam(n,M); out.append("M=%d: N_M=%d Lambda=%.4f"%(M,N,L))
    print("n=%d  "%n+";  ".join(out))
