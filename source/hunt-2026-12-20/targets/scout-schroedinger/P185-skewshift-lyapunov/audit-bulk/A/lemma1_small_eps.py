"""Auditor A: Lemma 1 for very small eps (cells of up to 10^9 sites). || T_ex - T_K || / || T_K ||; claim: <= C_1/T + C_{1,T} sqrt(eps)."""
import sys, time, random, math
import numpy as np
from common import *
random.seed(8); t0 = time.time(); Ts = (4, 8, 16, 32, 64, 128)
print("  p/q   h  varrho   eps     A     s     tau | " + "".join("T=%-7d" % T for T in Ts) + " |f_1|-like: ||T_K|| e^{-s^2/4}")
par = [(0, 1, 0, .21, 6), (0, 1, 0, .37, 7), (1, 2, 1, .17, 6), (1, 3, 1, .27, 7), (2, 5, 3, .33, 6), (1, 4, 2, .12, 5)]
for eps in (1e-8, 1e-9):
    for p, q, h, vr, A in par:
        C = Case(p, q, eps, h, Fr(vr).limit_denominator(10**6), A, random.random(), random.random(), K=random.randint(-2, 2))
        fac = {T: C.factors(T, lz(C.s, T, 0.03)) for T in Ts if T / math.sqrt(eps) < 0.45 * min(vr, 1 - 2 * vr) * float(C.ell)}
        for tau in ((0.0, 0.4) if eps > 5e-9 else (0.4,)):
            X = C.exact(tau); out = []
            for T in Ts:
                if T not in fac: out.append("   -    "); continue
                Y = C.model(tau, T, fac[T]); out.append("%.2e" % (np.linalg.norm(X - Y, 2) / np.linalg.norm(Y, 2)))
            print("  %d/%d  %2d   %.2f   %.0e  %4.1f  %5.2f  %.1f | " % (p, q, h, vr, eps, A, C.s, tau), " ".join(out), "   %.3f" % (np.linalg.norm(X, 2) * math.exp(-C.s**2 / 4))); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
