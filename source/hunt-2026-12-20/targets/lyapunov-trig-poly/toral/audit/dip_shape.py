"""How narrow is the dip of L at a zero? (auditor's own program; calibration of all grid searches)
Z1: v = 2[cos x1 + cos x2 + cos(2x1+x2) + cos(3x1+2x2)], cat map, zero at (lambda, E) = (1, 1).
Z2: Bjerkloev's function exp(phi o A) + exp(-phi), phi = t cos(2 pi x_1), zero at (1, 0) (Fourier series up to rounding errors)."""
import sys
from crit import Aut
from numerics import lyap
from scipy.special import iv
m = (2, 1, 1, 1)
v = {}
for k in ((1, 0), (0, 1), (2, 1), (3, 2)):
    v[k] = v[(-k[0], -k[1])] = 1.0
H = [10.0 ** (-j / 2) for j in range(2, 17)]
r = lyap(m, v, 1.0, [1.0] + [1.0 + h for h in H] + [1.0 - h for h in H], 4000000, 3, 5)
print("Z1 at lambda = 1: L(E=1) = %.2e" % r[0, 1])
print("   E = 1+h:", "  ".join("%.0e:%.4f" % (h, r[1 + i, 1]) for i, h in enumerate(H)))
print("   E = 1-h:", "  ".join("%.0e:%.4f" % (h, r[1 + len(H) + i, 1]) for i, h in enumerate(H)), flush=True)
print("   lambda = 1+h, E = 1:", "  ".join("%.0e:%.4f" % (h, lyap(m, v, 1 + h, [1.0], 4000000, 3, 5)[0, 1]) for h in H[::2]))
print("   lambda = 1-h, E = 1:", "  ".join("%.0e:%.4f" % (h, lyap(m, v, 1 - h, [1.0], 4000000, 3, 5)[0, 1]) for h in H[::2]), flush=True)
for t in (1.0, 0.5):
    f = {(0, 0): 2 * iv(0, t)}
    for n in range(1, 15):
        for s in (1, -1):
            f[(s * n * 2, s * n)] = iv(n, t)
            f[(s * n, 0)] = (-1) ** n * iv(n, t)
    r = lyap(m, f, 1.0, [0.0] + [h for h in H] + [-h for h in H], 2000000, 2, 5)
    print("Z2 t = %.1f at lambda = 1: L(E=0) = %.4f (the exact value is 0; rounding errors of size 1e-16)" % (t, r[0, 1]))
    print("   E = +h:", "  ".join("%.0e:%.4f" % (h, r[1 + i, 1]) for i, h in enumerate(H)))
    print("   E = -h:", "  ".join("%.0e:%.4f" % (h, r[1 + len(H) + i, 1]) for i, h in enumerate(H)), flush=True)
