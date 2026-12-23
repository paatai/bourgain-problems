"""Auditor A: as lemma1_discrete.py, but the second order diagonal terms of the non-resonant pairs inside of the windows (principal value of the integral of d_n over
the window) are added, half before and half after the window. They are O(T sqrt(eps)) and are part of the error term C_{1,T} sqrt(eps) of Lemma 1. What is left should be C_1/T."""
import sys, time
from lemma1_discrete_functions import *
random.seed(8); t0 = time.time(); Ts = (4, 8, 16, 32, 64, 128, 256)
def model2(C, tau, T):
    v = C.vr * C.ell; q = C.q; z = C.Gamma() + 1j * tau; ph = lambda j: cmath.phase(C.B[j % q])
    t1 = 2 * math.pi * frac(C.vr / q * C.c); t2 = 2 * math.pi * frac(C.vr**2 * C.ell / (2 * q))
    zp = z + ph(C.K - C.h) - ph(C.K) + t1 - t2; zm = z + ph(C.K + C.h) - ph(C.K) - t1 - t2
    a, b, l1, h1 = win(C, C.c - v, T, 1); d1, d2, l0, h0 = win(C, C.c, T, 0, z); a2, b2, l2, h2 = win(C, C.c + v, T, 1)
    R = lambda c: np.diag([cmath.exp(-1j * c), cmath.exp(1j * c)]); I = lambda lo, hi: dn_int(C, lo, hi)
    Up = np.array([[a, b * cmath.exp(-1j * zp)], [b.conjugate() * cmath.exp(1j * zp), a.conjugate()]]); Um = np.array([[a2.conjugate(), -b2.conjugate() * cmath.exp(1j * zm)], [-b2 * cmath.exp(-1j * zm), a2]])
    p, m, w0 = I(l1, h1) / 2, I(l2, h2) / 2, I(l0, h0) / 2
    return R(I(h2 + 1, C.hi) + m) @ Um @ R(I(h0 + 1, l2 - 1) + m + w0) @ np.diag([d1, d2]) @ R(I(h1 + 1, l0 - 1) + p + w0) @ Up @ R(I(C.lo, l1 - 1) + p)
print("  p/q   h  varrho   eps     A     s     tau | " + "".join("T=%-7d" % T for T in Ts))
par = [(0, 1, 0, .21, 6), (0, 1, 0, .37, 7), (1, 2, 1, .17, 6), (1, 3, 1, .27, 7), (2, 5, 3, .33, 6), (1, 4, 2, .12, 5), (5, 7, 6, .22, 6), (3, 8, 4, .41, 6)]
if len(sys.argv) > 1: par = [(2, 5, 3, .33, 6), (3, 7, 2, .24, 7)]
eps = 1e-10 if len(sys.argv) > 1 else 1e-8
for p, q, h, vr, A in par:
    C = Case(p, q, eps, h, Fr(vr).limit_denominator(10**6), A, random.random(), random.random(), K=random.randint(-9, 9))
    for tau in ((0.4,) if len(sys.argv) > 1 else (0.0, 0.4, 1.0)):
        X = C.exact(tau); out = []; out0 = []
        for T in Ts:
            if T / math.sqrt(eps) > 0.45 * min(vr, 1 - 2 * vr) * float(C.ell): out.append("   -    "); continue
            Y = model2(C, tau, T); out.append("%.2e" % (np.linalg.norm(X - Y, 2) / np.linalg.norm(Y, 2)))
            if len(sys.argv) > 1: Y = disc(C, tau, T); out0.append("%.2e" % (np.linalg.norm(X - Y, 2) / np.linalg.norm(Y, 2)))
        print("  %d/%d  %2d   %.2f   %.0e  %4.1f  %5.2f  %.1f | " % (p, q, h, vr, eps, A, C.s, tau), " ".join(out)); sys.stdout.flush()
        if out0: print("        without the correction:                | ", " ".join(out0)); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
