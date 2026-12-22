# Illustration for CONSTRUCTOR6.md (finite boxes, floating point; NOT part of any proof).
# (A) fraction of p-dominant modes  4(p+1) max_{n != j} sum_x psi_n^2 psi_j^{2p} <= sum_x psi_j^{2p+2}
#     and of gamma_p-good modes, V uniform on [0,1], d = 1.
# (B) the configuration of Lemma 1: V_0 = 1, V_x = 0 for 1 <= |x| <= N, random outside:
#     ratio  max_{n != s} sum psi_n^2 psi_s^{2p} / sum psi_s^{2p+2}  for the mode s with the largest psi(0)^2.
import os
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np
from math import factorial
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(218)
def modes(V,eps):
    return eigh_tridiagonal(V,eps*np.ones(len(V)-1))
print("(A) box 1500, 3 samples: eps, p, fraction dominant, fraction gamma_p-good")
for eps in (0.05,0.1,0.25,0.5,1.0,2.0):
    acc={p:[0,0,0] for p in (1,2)}
    for _ in range(3):
        L=1500; w,U=modes(rng.random(L),eps); P=U**2
        for p in (1,2):
            tau=(P**(p+1)).sum(0)
            T=P.T@(P**p)            # T[n,j] = sum_x psi_n^2 psi_j^{2p}
            np.fill_diagonal(T,0)
            dom=4*(p+1)*T.max(0)<=tau
            g=1/(200*3**p*factorial(p+1)); good=P.max(0)>=1-g
            acc[p][0]+=dom.sum(); acc[p][1]+=good.sum(); acc[p][2]+=L
    for p in (1,2):
        print(eps,p,round(acc[p][0]/acc[p][2],4),round(acc[p][1]/acc[p][2],4))
print("(B) eps, N, median and maximum of the ratio over 20 samples (p = 1), median of psi_s(0)^2, t = tanh(kappa)")
for eps in (0.5,1.0,2.0):
    t=np.tanh(np.arcsinh(1/(2*eps)))
    for N in (10,40,160,320):
        r=[];q=[]
        for _ in range(20):
            L=2*N+1200+1; c=L//2; V=rng.random(L); V[c-N:c+N+1]=0; V[c]=1
            w,U=modes(V,eps); P=U**2; s=P[c].argmax()
            T=(P*P[:,[s]]).sum(0); tau=T[s]; T[s]=0
            r.append(T.max()/tau); q.append(P[c,s])
        print(eps,N,round(float(np.median(r)),4),round(float(np.max(r)),4),round(float(np.median(q)),4),round(float(t),4))
