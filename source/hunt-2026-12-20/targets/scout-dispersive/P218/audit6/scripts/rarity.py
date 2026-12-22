"""How rare are p-dominant modes in a typical sample?  d = 1, V uniform on [0,1], boxes of length 1000, modes with centre
at a distance >= 100 from the ends only.  Floating point, illustration."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import time
import numpy as np
from scipy.linalg import eigh_tridiagonal

rng = np.random.default_rng(1218)
L = 1000
for eps, boxes in ((0.25, 40), (0.5, 250), (1.0, 250)):
    t0 = time.time()
    tot = 0
    cnt = {1: 0, 2: 0}
    kept = 0
    mx = []
    for _ in range(boxes):
        w, U = eigh_tridiagonal(rng.random(L), np.full(L - 1, eps))
        P = U ** 2
        c = P.argmax(0)
        inn = (c >= 100) & (c < L - 100)
        tot += inn.sum()
        for p in (1, 2):
            T = P.T @ P ** p
            tau = np.diag(T).copy()
            np.fill_diagonal(T, 0)
            top = T.max(0)
            dom = inn & (4 * (p + 1) * top <= tau)
            cnt[p] += dom.sum()
            if p == 1:
                mx += list(P[:, dom].max(0))
                kept += (inn & (4 * top < tau)).sum()
    print(f"eps={eps}: {tot} modes; 1-dominant {cnt[1]} (fraction {cnt[1] / tot:.1e}), 2-dominant {cnt[2]} ({cnt[2] / tot:.1e}), "
          f"4T_nj < T_jj for all n (sign of (2.2) kept, p = 1): {kept} ({kept / tot:.1e}); "
          f"max psi^2 of the 1-dominant modes between {min(mx, default=0):.2f} and {max(mx, default=0):.2f}   [{time.time() - t0:.0f} s]", flush=True)
