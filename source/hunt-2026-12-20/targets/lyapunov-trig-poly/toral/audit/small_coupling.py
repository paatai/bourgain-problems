"""S5: attack on (a) far below Herman's range, where L is smallest (auditor's own program).

f = cos(2 pi k.x) - 2 cos(s0) cos(2 pi kA.x) + cos(2 pi kA^2.x) has the spectral density
D(s) = (1/2) |1 - 2 cos(s0) e^{is} + e^{2is}|^2 = 2 (cos s - cos s0)^2, which vanishes at s0. The second order term of L
at E = 2 cos(kappa) is lambda^2 D(2 kappa)/(8 sin^2 kappa); it vanishes at kappa = s0/2. Herman's range is |lambda| > 2.
The theorem says L > 0 also there. Printed: minimum of L over a fine grid around 2 cos(s0/2), its size relative to
lambda^4, and the statistical error."""
import math, sys, time
import numpy as np
from crit import Aut
from numerics import lyap

t0 = time.time()
for m, k in (((2, 1, 1, 1), (1, 0)), ((2, 1, 3, 2), (1, 0)), ((-2, -1, -1, -1), (1, 0))):
    A = Aut(*m)
    k1 = A.fwd(k)
    k2 = A.fwd(k1)
    for s0 in (2.0, 1.3):
        f = {}
        for q, c in ((k, 0.5), (k1, -math.cos(s0)), (k2, 0.5)):
            f[q] = c
            f[(-q[0], -q[1])] = c
        E0 = 2 * math.cos(s0 / 2)
        for lam, N in ((0.1, 60000000), (0.2, 40000000), (0.4, 20000000), (0.8, 10000000), (1.6, 5000000), (1.9, 5000000)):
            w = 1.5 * lam ** 2 + 0.02
            r = lyap(m, f, lam, (25, E0 - w, E0 + w), N // 10, 2, 3)
            j = int(np.argmin(r[:, 1]))
            r2 = lyap(m, f, lam, (9, r[j, 0] - w / 12, r[j, 0] + w / 12), N, 2, 17)
            i = int(np.argmin(r2[:, 1]))
            L, err = r2[i, 1], r2[i, 2]
            D = lambda s: 2 * (math.cos(s) - math.cos(s0)) ** 2
            print("A=%s s0=%.1f lambda=%.2f: min L = %.3e +- %.1e at E = %.5f (E0 = %.5f), L/lambda^4 = %.4f, second order there %.3e  [%.0fs]" % (
                m, s0, lam, L, err, r2[i, 0], E0, L / lam ** 4,
                lam ** 2 * D(2 * math.acos(r2[i, 0] / 2)) / (8 * (1 - r2[i, 0] ** 2 / 4)), time.time() - t0), flush=True)
