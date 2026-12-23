"""Consistency with Bjerkloev's example (auditor's own program). phi = t cos(2 pi x_1), f = exp(phi o A) + exp(-phi) has L_1(0) = 0
over every A (section z = -exp(phi)). f is not a trigonometric polynomial. The Fourier partial sums f_N are, their extreme
coefficients at lambda = 1 have modulus I_N(t) < 1, so (a) says L > 0 for every E. L must tend to 0 for N -> infinity
(upper semicontinuity). Printed: min over E of L_1 for f_N, and L_1(0) for f itself."""
import math, sys, time
import numpy as np
from crit import Aut
from numerics import lyap
from scipy.special import iv

t0 = time.time()
for m in ((2, 1, 1, 1), (-2, -1, -1, -1)):
    A = Aut(*m)
    k = (1, 0)
    k1 = A.fwd(k)
    for t in (1.0, 0.5):
        for N in (1, 2, 3, 4, 5, 14):
            f = {(0, 0): 2 * iv(0, t)}
            for n in range(1, N + 1):
                for s in (1, -1):
                    f[(s * n * k1[0], s * n * k1[1])] = iv(n, t)
                    f[(s * n * k[0], s * n * k[1])] = (-1) ** n * iv(n, t)
            r = lyap(m, f, 1.0, (121, -0.6, 0.6), 1000000, 2, 5)
            j = int(np.argmin(r[:, 1]))
            r2 = lyap(m, f, 1.0, (41, r[j, 0] - 0.01, r[j, 0] + 0.01), 8000000, 2, 9)
            i = int(np.argmin(r2[:, 1]))
            z = lyap(m, f, 1.0, [0.0], 8000000, 2, 9)[0]
            print("A=%s t=%.1f N=%2d extreme coeff %.2e: min L = %.3e +- %.0e at E = %.5f ; L(0) = %.3e +- %.0e [%.0fs]" % (
                m, t, N, iv(N, t), r2[i, 1], r2[i, 2], r2[i, 0], z[1], z[2], time.time() - t0), flush=True)
