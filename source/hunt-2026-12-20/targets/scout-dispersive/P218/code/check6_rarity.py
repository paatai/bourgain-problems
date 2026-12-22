"""Share of p-dominant modes for V uniform on [0,1], d = 1 (floating point; illustration only, not used in any proof).
Boxes of length L with Dirichlet ends; only modes whose centre is at a distance >= 100 from the ends are counted.
p-dominant: 4(p+1) sum_x psi_j^{2p} psi_n^2 <= sum_x psi_j^{2p+2} for all n != j (n runs over all modes of the box)."""
import os
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import time, numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261222)
L=1000
for eps,boxes in ((0.05,40),(0.1,40),(0.25,100),(0.5,250),(1.0,250)):
    t0=time.time(); tot=0; cnt={1:0,2:0}; kept=0
    for _ in range(boxes):
        w,U=eigh_tridiagonal(rng.random(L),np.full(L-1,eps)); P=U**2; c=P.argmax(0); inn=(c>=100)&(c<L-100); tot+=inn.sum()
        for p in (1,2):
            T=P.T@(P**p); tau=np.diag(T).copy(); np.fill_diagonal(T,0); top=T.max(0)
            cnt[p]+=(inn&(4*(p+1)*top<=tau)).sum()
            if p==1: kept+=(inn&(4*top<tau)).sum()
    print(f"eps={eps}: {tot} modes; 1-dominant {cnt[1]} ({cnt[1]/tot:.2e}); 2-dominant {cnt[2]} ({cnt[2]/tot:.2e}); 4T_nj<T_jj for all n (p=1): {kept} ({kept/tot:.2e}) [{time.time()-t0:.0f} s]",flush=True)
