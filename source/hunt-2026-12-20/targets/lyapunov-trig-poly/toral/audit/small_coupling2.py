"""S5b: the smallest exponents of S5 again, with 8 independent seeds (small_coupling.py used 2, and lyap.c printed 8 decimals
only, so its error estimates are not reliable), and one smaller coupling. Same potential as in small_coupling.py."""
import math, sys, time
import numpy as np
from crit import Aut
from numerics import lyap

t0 = time.time()
m, k = (2, 1, 1, 1), (1, 0)
A = Aut(*m)
k1 = A.fwd(k)
k2 = A.fwd(k1)
for s0 in (2.0, 1.3):
    f = {}
    for q, c in ((k, 0.5), (k1, -math.cos(s0)), (k2, 0.5)):
        f[q] = c
        f[(-q[0], -q[1])] = c
    E0 = 2 * math.cos(s0 / 2)
    for lam, N in ((0.05, 400000000), (0.1, 100000000), (0.2, 40000000)):
        w = 1.5 * lam ** 2 + 0.005
        r = lyap(m, f, lam, (41, E0 - w, E0 + w), N // 20, 2, 3)
        j = int(np.argmin(r[:, 1]))
        r2 = lyap(m, f, lam, (5, r[j, 0] - w / 20, r[j, 0] + w / 20), N // 2, 2, 17)
        i = int(np.argmin(r2[:, 1]))
        L = lyap(m, f, lam, [r2[i, 0]], N, 8, 101)[0]
        print("s0=%.1f lambda=%.2f: L = %.3e +- %.1e at E = %.5f, L/lambda^4 = %.4f, bias of size log(N)/N = %.1e  [%.0fs]" % (
            s0, lam, L[1], L[2], L[0], L[1] / lam ** 4, math.log(N) / N, time.time() - t0), flush=True)
