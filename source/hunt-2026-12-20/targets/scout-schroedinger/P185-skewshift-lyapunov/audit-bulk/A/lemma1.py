"""Auditor A: Lemma 1. Exact matrix of a cell against the product formula, relative error || T_ex - T_K || / || T_K ||, for complex phases. No fitted constant:
a_T, b_T from an own integration of the system in Lemma 2, F_T Fresnel integral, chi_i = - integral of d_n (closed form)."""
import sys, time, random, math
import numpy as np
from common import *
random.seed(3); t0 = time.time()
print("LZ factor |a_T| e^{-s^2/8} and 1 - (|a|^2 - |b|^2):")
for s in (2.0, 3.0, 4.0, 6.0):
    print("  s = %.0f:" % s, "  ".join("T=%g: %.4f (%.0e)" % (T, abs(ab[0]) * math.exp(-s * s / 8), 1 - (abs(ab[0])**2 - abs(ab[1])**2)) for T in (3, 10, 30, 60) for ab in [lz(s, T)]))
print("\n(1) one cell each, random x, y, K; relative error of the formula")
print("  p/q   h  varrho   eps     A     s     tau |   T=4      T=8      T=16     T=32")
for p, q, h, vr, eps, A in [(0, 1, 0, .21, 1e-6, 6), (0, 1, 0, .21, 1e-7, 6), (0, 1, 0, .35, 1e-7, 8), (1, 2, 0, .30, 1e-7, 6), (1, 2, 1, .17, 1e-7, 6), (1, 3, 1, .27, 1e-7, 7), (2, 3, 2, .22, 1e-7, 6), (2, 5, 3, .33, 1e-7, 6), (3, 8, 4, .25, 3e-8, 6)]:
    C = Case(p, q, eps, h, Fr(vr).limit_denominator(10**6), A, random.random(), random.random(), K=random.randint(-2, 2))
    fac = {T: C.factors(T) for T in (4, 8, 16, 32) if T / math.sqrt(eps) < 0.45 * min(vr, 1 - 2 * vr) * float(C.ell)}
    for tau in (0.0, 0.4, 1.0):
        X = C.exact(tau); out = []
        for T in (4, 8, 16, 32):
            if T not in fac: out.append("   -    "); continue
            Y = C.model(tau, T, fac[T]); out.append("%.2e" % (np.linalg.norm(X - Y, 2) / np.linalg.norm(Y, 2)))
        print("  %d/%d  %2d   %.2f   %.0e  %4.1f  %5.2f  %.1f | " % (p, q, h, vr, eps, A, C.s, tau), " ".join(out)); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
