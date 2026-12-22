# AUDIT-2, test 5b (AI-generated referee code).  The stops of a5_search.py that are neither ball nor cylinder: true solutions blurred by the
# grid, or only local minima of the residual?  Take the ones with the smallest residual, refine the grid by a factor 3 (14 -> 42 slopes),
# perturb slightly and minimise again.  At a true solution the residual would drop to the discretisation level.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy.optimize import least_squares
import a5_search as a5
from revbody import *

rng = np.random.default_rng(2026)


def starts(n, k):
    out = []
    for tr in range(k):
        N = a5.N
        q = rng.random(N + 1) ** rng.integers(1, 7) * np.exp(rng.normal(size=N + 1))
        j = rng.integers(0, N) if rng.random() < .7 else 0
        q[:j] = 1e-3 * rng.random(j); q[N] *= rng.random() < .7
        q = q / np.linalg.norm(q) + 1e-6
        r = least_squares(a5.res, q, args=(n,), max_nfev=250, xtol=1e-12, ftol=1e-12, gtol=1e-12)
        K, p, b = a5.make(r.x, n); dB, dC = a5.dist(K)
        if dB >= .03 and dC >= .03: out.append((np.abs(r.fun).max(), r.x.copy(), dB, dC, K.P(a5.A)))
    return sorted(out, key=lambda o: o[0])


if __name__ == "__main__":
    coarseN, coarseX = a5.N, a5.X.copy()
    for n in (3, 4):
        a5.N, a5.X = coarseN, coarseX
        low = starts(n, 60)[:5]
        F = 3; N2 = F * coarseN; ang = np.interp(np.arange(N2 + 1) / F, np.arange(coarseN + 1), np.linspace(0, np.pi / 2, coarseN + 1))
        a5.N, a5.X = N2, np.sin(ang)
        zb = np.sqrt(np.maximum(1 - a5.X ** 2, 0)); pb = -np.diff(zb) / np.diff(a5.X)
        qb = np.concatenate([np.sqrt(np.maximum(np.diff(np.concatenate([[0], pb])), 0)), [0]])
        print(f"n={n}: discretisation level on the fine grid (inscribed {N2}-gon ball): {np.abs(a5.res(qb, n)).max():.1e}")
        for r0, q, dB, dC, P in low:
            q2 = np.full(N2 + 1, 2e-2) * np.linalg.norm(q) * (1 + rng.random(N2 + 1)); q2[:N2:F] = q[:coarseN]; q2[N2] = q[coarseN] + 1e-3
            r = least_squares(a5.res, q2, args=(n,), max_nfev=150, xtol=1e-12, ftol=1e-12, gtol=1e-12)
            K, p, b = a5.make(r.x, n); d1, d2 = a5.dist(K)
            print(f"   coarse: residual {r0:.2e}, P={P:.4f}, dist(ball)={dB:.3f}, dist(cyl)={dC:.3f}  ->  fine: residual {np.abs(r.fun).max():.2e}, P={K.P(a5.A):.4f}, dist(ball)={d1:.3f}, dist(cyl)={d2:.3f}", flush=True)
