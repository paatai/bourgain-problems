# Repetition of the three runs of own_corB.py whose lowest eigenvalue was clearly higher than in the other runs: 8 random (x,y) each.
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng = np.random.default_rng(17)
for p, q, eta, mu, cells in ((2, 5, 1e-2, 1.0, 60), (5, 13, 1e-3, 1.0, 25), (5, 13, 1e-3, 2.0, 25)):
    eps = eta/q**2; M = int(cells*q/eta); n = np.arange(M, dtype=np.int64); nn = n*(n-1)//2
    fr = ((nn % q)*p % q)/q; E = np.uint64(int(round(eps*2**52)))
    ph = ((nn.astype(np.uint64)*E) & np.uint64(2**52-1)).astype(float)/2**52
    out = []
    for t in range(8):
        x, y = rng.random(2)
        V = np.pi*mu*np.sqrt(q)*eps*np.cos(2*np.pi*(y + (n*x) % 1 + fr + ph))
        w = eigh_tridiagonal(2+V, np.full(M-1, -1.0), select='i', select_range=(0, 0), eigvals_only=True)
        out.append(w[0]/(np.pi*eps))
    print(f"p/q={p}/{q} eta={eta:g} mu={mu:g}: min spec(L+V)/(pi eps) for 8 random (x,y): " + ' '.join('%.4f' % v for v in sorted(out)), flush=True)
