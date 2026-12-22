# Audit script 6.  Floating point.  Do the energies of the numerically found FIKS pairs lie in the spectrum of the
# non-interacting operator?  h = Delta + 2 lam cos 2pi(n w+theta), lam=1.25 (lambda=2.5 of Flach et al. and Frahm-Shepelyansky),
# w=p/q=144/233; union over theta of the band spectra (kappa=0,pi; theta on a grid of [0,1/q)); then distance of E to sigma+sigma.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
p,q=144,233; lam=1.25; w=p/q
def ev(th,k):
    H=np.diag(2*lam*np.cos(2*np.pi*(np.arange(q)*w+th))).astype(complex)+np.diag(np.ones(q-1),1)+np.diag(np.ones(q-1),-1)
    H[0,q-1]+=np.exp(-1j*k); H[q-1,0]+=np.exp(1j*k); return np.linalg.eigvalsh(H)
lo=np.full(q,1e9); hi=np.full(q,-1e9)
for th in np.linspace(0,1/q,9):
    for k in (0,np.pi):
        e=ev(th,k); lo=np.minimum(lo,e); hi=np.maximum(hi,e)
B=sorted(zip(lo,hi)); M=[list(B[0])]
for a,b in B[1:]:
    if a<=M[-1][1]: M[-1][1]=max(M[-1][1],b)
    else: M.append([a,b])
print('sigma_%d/%d: %d intervals, total length %.4f (4|1-lam|=%.4f), min %.4f, max %.4f'%(p,q,len(M),sum(b-a for a,b in M),4*abs(1-lam),M[0][0],M[-1][1]))
S=sorted((a+c,b+d) for a,b in M for c,d in M); U=[list(S[0])]
for a,b in S[1:]:
    if a<=U[-1][1]: U[-1][1]=max(U[-1][1],b)
    else: U.append([a,b])
print('sigma+sigma: %d intervals; those longer than 0.02: %s'%(len(U),' '.join('[%.3f,%.3f]'%(a,b) for a,b in U if b-a>0.02)))
for (u,E) in ((4.5,-3.1),(4.5,-3.0645),(7.2,1.8072),(7.8,1.8151),(7.8,-2.787)):
    d=min(0 if a<=E<=b else min(abs(E-a),abs(E-b)) for a,b in U); print('U=%.1f E=%.4f: distance to sigma+sigma %.4f; |E-U|=%.2f'%(u,E,d,abs(E-u)))
