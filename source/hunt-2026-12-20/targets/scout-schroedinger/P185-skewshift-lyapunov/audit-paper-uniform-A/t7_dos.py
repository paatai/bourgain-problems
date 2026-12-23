# Number in the final text, Section 11: "For s = 10, eta = 2*10^-3, p/q = 25/32 and q kappa/pi = 12.05 the difference |N_lambda - N_0| is 12.4 eta/q."
# Own program: number of sign changes of solutions (rot.c of audit-uniform/num), 16 orbits with random (x,y), exact phases (multiples of 2^-64).
import ctypes, os, math, random, time
import numpy as np
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__)); src = os.path.join(here, "..", "audit-uniform", "num", "rot.c"); so = os.path.join(here, "rot_own.so")
assert os.system("gcc -O3 -march=native -ffast-math -fopenmp-simd -shared -fPIC -o %s %s -lm" % (so, src)) == 0
L = ctypes.CDLL(so); W = 16; P = ctypes.POINTER(ctypes.c_uint64); D = ctypes.c_double; L.rot.argtypes = [ctypes.c_uint64, P, P, ctypes.c_long, D, D, ctypes.POINTER(D)]; L.rot.restype = None
t0 = time.time(); M64 = 1 << 64
def diff(p, q, h, vr, s, N, cells, seed):
    rng = random.Random(seed); eta = 1 / Fr(N); eps = eta / q**2; ell = float(q / eta); n = int(cells * ell) & ~63; k = math.pi * (h + vr) / q
    A = 2 * s * math.sin(k); lam = A * math.sqrt(q * float(eps)); a = round((Fr(p, q) + eps) * M64) % M64
    th = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); d = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); o = (D * W)()
    L.rot(a, th, d, n, 2 * math.cos(k), lam, o); r = np.array(o[:]) / n; return -(r.mean() - k / math.pi) * ell, r.std(ddof=1) / 4 * ell, lam
for (p, q, h, vr, s, N) in ((25, 32, 12, .05, 10, 500), (25, 32, 12, .05, 10, 1000), (25, 32, 12, .05, 10, 2000), (25, 32, 12, .05, 2.6, 500), (25, 32, 12, .3, 10, 500), (0, 1, 0, .4, 10, 500), (7, 32, 12, .05, 10, 500), (25, 32, 20, -.05, 10, 500)):
    v, e, lam = diff(p, q, h, vr, s, N, 2000, 1); w, f, _ = diff(p, q, h, vr, s, N, 2000, 2)
    print("p/q = %d/%d  q kappa/pi = %.2f  s = %g  eta = %g  lambda = %.4f: (N_lambda - N_0) q/eta = %.3f(%.0f), %.3f(%.0f)  [%.0f s]" % (p, q, h + vr, s, 1 / N, lam, v, 1000 * e, w, 1000 * f, time.time() - t0), flush=True)
