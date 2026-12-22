"""AUDIT8-KAM, script d.  Remark 2 of 13.10: for p = 2 the derivative of k.omega in tau_{n0} can vanish although all |D_x| <= kap/(3.9 B^p) (case (tau) of
Prop. 40; n0 = first index with |k| maximal).  Search over orthonormal functions on B sites and actions in [1,2]; T = T^{(p)}_{n0 n0}.  The second divided
difference is then still [(p+1)sum psi_{n0}^{2p}D_x - p k_{n0}T] (exact identity), about -p k_{n0}T.   usage: python3 d_slope.py"""
import numpy as np, itertools
from math import factorial
from scipy.optimize import minimize
from scipy.linalg import expm
rng = np.random.default_rng(3)
def Z0grad_hess(psi2, I, p):
    """psi2[n,x] = psi_n(x)^2.  returns d^2 Z0/dI_n dI_m for lam=1 by explicit monomials"""
    n, B = psi2.shape; H = np.zeros((n, n))
    for gam in itertools.combinations_with_replacement(range(n), p + 1):
        g = np.bincount(gam, minlength=n); c = (factorial(p + 1) / np.prod([factorial(v) for v in g])) ** 2 / (p + 1)
        w = c * np.prod(psi2 ** g[:, None], axis=0).sum()
        idx = np.nonzero(g)[0]
        for a in idx:
            for b in idx:
                e = g.copy(); f = e[a]; e[a] -= 1; f *= e[b]; e[b] -= 1
                if f > 0: H[a, b] += w * f * np.prod(I ** e)
    return H
def basis(v, B):
    A = np.zeros((B, B)); A[np.triu_indices(B, 1)] = v; return expm(A - A.T)
def test(B, k, p, trials=40, big=1.0):
    k = np.array(k, float); kap = np.abs(k).max(); n0 = int(np.argmax(np.abs(k) == kap)); nv = B * (B - 1) // 2; best = None
    for _ in range(trials):
        x0 = np.concatenate([rng.normal(size=nv), rng.uniform(1, 2, B)])
        def f(x):
            psi2 = basis(x[:nv], B) ** 2; I = np.clip(x[nv:], 1, 2); D = k @ psi2; H = Z0grad_hess(psi2, I, p); s = k @ H[:, n0] / kap
            T = (psi2[n0] ** (p + 1)).sum()
            return 1e4 * (np.maximum(np.abs(D) - 0.9 * kap / (3.9 * B ** p), 0) ** 2).sum() + (s / T) ** 2 + 10 * (np.maximum(x[nv:] - 2, 0) ** 2 + np.maximum(1 - x[nv:], 0) ** 2).sum()
        r = minimize(f, x0, method="L-BFGS-B", options=dict(maxiter=150))
        if best is None or r.fun < best[0]: best = (r.fun, r.x)
        if best[0] < 1e-10: break
    x = best[1]; psi2 = basis(x[:nv], B) ** 2; I = np.clip(x[nv:], 1, 2); H = Z0grad_hess(psi2, I, p); T = (psi2[n0] ** (p + 1)).sum()
    DD = ((p + 1) * (psi2[n0] ** p) @ (k @ psi2) - p * k[n0] * T) / kap / T
    return best[0], np.abs(k @ psi2).max() * 3.9 * B ** p / kap, k @ H[:, n0] / kap / T, psi2, I, n0, DD
if __name__ == "__main__":
    import sys
    for B, k in [(3, (1, -1, 0)), (3, (1, 1, -1)), (4, (1, -1, 1, -1)), (4, (1, 1, -1, -1)), (4, (2, -1, -1, 0)), (4, (1, -1, -1, 1)), (4, (2, -2, -1, 1)), (4, (3, -1, -1, -1))]:
        for p in (2,):
            b = test(B, k, p, 12); print("B=%d k=%s p=%d: max|D_x|*3.9B^p/kap = %.3f (case (tau) if < 1), |slope|/(kap T) = %.1e, second divided difference/(kap T) = %.3f, I = %s, n0 = %d %s" % (B, k, p, b[1], abs(b[2]), b[6], b[4].round(3), b[5] + 1, "SLOPE VANISHES" if b[1] < 1 and abs(b[2]) < 1e-5 else ""), flush=True)
