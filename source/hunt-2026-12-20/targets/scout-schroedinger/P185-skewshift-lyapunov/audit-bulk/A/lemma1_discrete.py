"""Auditor A: Lemma 1, Steps 2 and 3 alone. Windows replaced by the exact discrete products with the resonant terms only (no continuum limit).
Then the claim is: error <= C_1/T + C_1 T sqrt(eps). Relative errors || T_ex - T_K^disc || / || T_K^disc ||."""
import sys, time, random, math
import numpy as np
from common import *
lib.window.argtypes = [D, D, D, LG, ctypes.c_int, D, D, ctypes.POINTER(D)]; lib.window.restype = None
def win(C, n0, T, which, z=0j):
    w = T / math.sqrt(float(C.eps)); lo = math.ceil(n0 - Fr(w)); hi = math.floor(n0 + Fr(w)); o = (D * 4)()
    lib.window(C.s, float(C.eps), float(lo - n0), hi - lo + 1, which, z.real, z.imag, o); return complex(o[0], o[1]), complex(o[2], o[3]), lo, hi
def dn_int(C, lo, hi):      # sum of d_n over n = lo..hi, by the integral over [lo-1, hi] in the variable u = n - 1/2 - c (midpoint rule)
    return C.dsum(float(lo - 1 - C.c), float(hi - C.c))
def disc(C, tau, T):
    v = C.vr * C.ell; q = C.q; z = C.Gamma() + 1j * tau; ph = lambda j: cmath.phase(C.B[j % q])
    t1 = 2 * math.pi * frac(C.vr / q * C.c); t2 = 2 * math.pi * frac(C.vr**2 * C.ell / (2 * q))
    zp = z + ph(C.K - C.h) - ph(C.K) + t1 - t2; zm = z + ph(C.K + C.h) - ph(C.K) - t1 - t2
    a, b, l1, h1 = win(C, C.c - v, T, 1); d1, d2, l0, h0 = win(C, C.c, T, 0, z); a2, b2, l2, h2 = win(C, C.c + v, T, 1)
    R = lambda c: np.diag([cmath.exp(-1j * c), cmath.exp(1j * c)])
    Up = np.array([[a, b * cmath.exp(-1j * zp)], [b.conjugate() * cmath.exp(1j * zp), a.conjugate()]]); Um = np.array([[a2.conjugate(), -b2.conjugate() * cmath.exp(1j * zm)], [-b2 * cmath.exp(-1j * zm), a2]])
    return R(dn_int(C, h2 + 1, C.hi)) @ Um @ R(dn_int(C, h0 + 1, l2 - 1)) @ np.diag([d1, d2]) @ R(dn_int(C, h1 + 1, l0 - 1)) @ Up @ R(dn_int(C, C.lo, l1 - 1))
random.seed(8); t0 = time.time(); Ts = (4, 8, 16, 32, 64, 128, 256)
print("  p/q   h  varrho   eps     A     s     tau | " + "".join("T=%-7d" % T for T in Ts))
par = [(0, 1, 0, .21, 6), (0, 1, 0, .37, 7), (1, 2, 1, .17, 6), (1, 3, 1, .27, 7), (2, 3, 0, .27, 9), (2, 5, 3, .33, 6), (1, 4, 2, .12, 5), (5, 7, 6, .22, 6), (3, 8, 4, .41, 6)]
for eps in (1e-8,):
    for p, q, h, vr, A in par:
        C = Case(p, q, eps, h, Fr(vr).limit_denominator(10**6), A, random.random(), random.random(), K=random.randint(-9, 9))
        for tau in (0.0, 0.4, 1.0):
            X = C.exact(tau); out = []
            for T in Ts:
                if T / math.sqrt(eps) > 0.45 * min(vr, 1 - 2 * vr) * float(C.ell): out.append("   -    "); continue
                Y = disc(C, tau, T); out.append("%.2e" % (np.linalg.norm(X - Y, 2) / np.linalg.norm(Y, 2)))
            print("  %d/%d  %2d   %.2f   %.0e  %4.1f  %5.2f  %.1f | " % (p, q, h, vr, eps, A, C.s, tau), " ".join(out)); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
