"""Auditor A: numerical test INSIDE the range A >= 70 of the explicit version (report, Section 7).
Blocks of exactly one cell length ell = 1/(q eps), so the growth per block is s^2/4 + O(1).
Printed: ell L - s^2/4 with error bar; the proof gives [-3.88, +1.40] for eps -> 0; own sharper prediction in the last column (its size is O(s^{-1/2}); finite eps adds about 1.2 s^4 q eps)."""
import sys, time, random, ctypes
from predict2 import *; from lyaplib import L8, W, D, M64, eps_generic
rng = random.Random(79); t0 = time.time()
def growth(p, q, eps, E, lam, cells):
    a = round((Fr(p, q) + Fr(eps)) * M64) % M64; th = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); d = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); ell = 1 / (q * float(eps)); per = round(ell / 64) * 64
    buf = np.zeros((cells + 1) * W); L8.lyap8(a, th, d, per * (cells + 1), E, lam, cells + 1, buf.ctypes.data_as(ctypes.POINTER(D))); B = buf.reshape(cells + 1, W)[1:] * ell
    return B.mean(), B.mean(axis=0).std(ddof=1) / math.sqrt(W)
print("  p/q  h  varrho     E       A       s      eps   | ell L - s^2/4   (+-)   | L/L_*      (+-)    | allowed for L/L_*: [1 - 63/A^2, 1 + 23/A^2] | predicted ell L - s^2/4   1.2 s^4 q eps")
for A, eps, cells in ((70., 1e-7, 40), (70., 1e-8, 10), (110., 1e-8, 10)):
    for p, q, h, vr in ((0, 1, 0, .25), (0, 1, 0, .35), (0, 1, 0, .45), (1, 2, 1, .2), (1, 2, 0, .4), (1, 3, 1, .2), (2, 3, 1, .33)):
        e0 = eps_generic(q, eps); C = Case(p, q, e0, h, Fr(vr).limit_denominator(1000), A, rng.random(), rng.random()); s = C.s; m, sd = growth(p, q, e0, C.E, C.lam, cells); P = predict2(C)[0] - s * s / 4
        print("  %d/%d  %d  %.3f   %+.4f  %5.0f  %7.2f  %.0e | %+.4f  (%.4f)      | %.5f  (%.5f)  | [%.5f, %.5f]                          | %+.4f                   %.3f" % (p, q, h, vr, C.E, A, s, eps, m - s * s / 4, sd, m / (s * s / 4), sd / (s * s / 4), 1 - 63 / A**2, 1 + 23 / A**2, P, 1.2 * s**4 * q * eps)); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
