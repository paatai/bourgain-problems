"""Auditor A: partD_match3.py with correct errors. If f1 is near an integer, the slopes of the phases z_K hardly change from cell to cell, so the blocks of one orbit are not independent.
Here many short orbits with random (x, y) are used; the error is computed from the means over the orbits.  Value = mean over (x, y) of L_n/L_* for orbits of `cells' cells after a transient of one twentieth."""
import sys, math, time, random
import numpy as np
from fractions import Fraction as Fr
from partD_match3 import *
from lyaplib import *
def runw(p, q, eta, h, vr, s, cells, seeds):
    kap = math.pi * (h + vr) / q; lam = 2 * s * math.sin(kap) * math.sqrt(float(eta) / q); eps = Fr(eta) / q**2; n = int(cells * q / float(eta)); nb = 20; m = []
    a = round((Fr(p, q) + eps) * M64) % M64; rng = random.Random(77)
    for _ in range(seeds):
        th = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); d = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)])
        buf = np.zeros(nb * W); L8.lyap8(a, th, d, n, 2 * math.cos(kap), lam, nb, buf.ctypes.data_as(ctypes.POINTER(D))); m += list(buf.reshape(nb, W)[1:].mean(0))
    m = np.array(m) * 16 * math.sin(kap)**2 / lam**2; return m.mean(), m.std(ddof=1) / math.sqrt(m.size)
if __name__ == "__main__":
    t0 = time.time(); N = 512 + GG
    for p, q, h, vr, s in [(377, 610, 133, .0742, 7.874), (0, 1, 0, .0742, 7.874)]:
        f1, f2, c = par(p, q, h, vr, N); v, e = runw(p, q, 1 / N, h, vr, s, 60, 40)
        print("reference %d/%d h = %d s = %.3f varrho = %.4f 1/eta = %.3f: f1 = %.4f f2 = %.4f c = %.4f   L/L_* = %.3f(%.0f)" % (p, q, h, s, vr, N, (N + f1) % 1, f2, c, v, 1000 * e)); sys.stdout.flush()
        for Q in (89, 233, 610, 1009, 1597, 2003):
            best = None; H = np.arange(Q // 5, 4 * Q // 5 + 1)
            for PB in range(1, Q):
                if math.gcd(PB, Q) > 1: continue
                P = pow(PB, -1, Q)
                if M(P, Q) > 3 or (P, Q) == (p, q): continue
                N2 = N + f1 - PB / Q; mm = np.maximum(dist(PB * H / Q - vr * N2 - f2), dist(PB * H * H / Q + vr * vr * N2 - c)); i = int(mm.argmin())
                if best is None or mm[i] < best[0]: best = (float(mm[i]), P, int(H[i]), N2)
            mi, P, hh, N2 = best; v, e = runw(P, Q, 1 / N2, hh, vr, s, 60, 40 if Q < 1000 else 24)
            print("     %5d/%-5d M = %.2f h = %4d 1/eta = %.3f mismatch %.4f   L/L_* = %.3f(%.0f)   [%.0f s]" % (P, Q, M(P, Q), hh, N2, mi, v, 1000 * e, time.time() - t0)); sys.stdout.flush()
