"""Auditor A, place (9): (i) fixed (q, varrho, A), eps -> 0, in cases where the ratio is far from 1 at eps = 1e-4; (ii) near excluded energies; (iii) alpha = p/q - eps."""
import sys, time, random
from predict2 import *; from lyaplib import lyap, eps_generic
rng = random.Random(7); t0 = time.time()
print("(i) eps -> 0:   p/q h varrho A s | eps: L/L_* (+-) [prediction]")
for p, q, h, vr, A in ((0, 1, 0, .05, 12.0), (0, 1, 0, .094, 12.0), (0, 1, 0, .446, 6.0), (1, 2, 0, .1, 12.0), (1, 2, 1, .136, 6.0), (1, 3, 0, .1, 6.0), (2, 3, 2, .072, 12.0), (1, 3, 1, .45, 8.0)):
    out = []
    for eps0 in (1e-4, 1e-5, 1e-6, 1e-7):
        e0 = eps_generic(q, eps0); C = Case(p, q, e0, h, Fr(vr).limit_denominator(10**6), A, rng.random(), rng.random()); L0 = C.s**2 / 4 / float(C.ell)
        n = int(max(3e7, 300 * float(C.ell) / (1 + C.s**2 / 40))); n = min(n, 4 * 10**8); m, sd = lyap(p, q, e0, C.E, C.lam, n, rng); P = predict2(C)[0]; out.append("%.0e: %.4f (%.4f) [%.4f]" % (eps0, m / L0, sd / L0, P / (C.s**2 / 4)))
    print("  %d/%d %d %.3f %4.1f %6.2f | " % (p, q, h, vr, A, C.s), "   ".join(out)); sys.stdout.flush()
print("(iii) alpha = p/q - eps (reduction in 2.1):")
for p, q, th, A in ((0, 1, .3, 8.0), (1, 3, .55, 8.0), (2, 5, .33, 10.0)):
    e0 = eps_generic(q, 1e-5); E = 2 * math.cos(math.pi * th); lam = A * math.sqrt(q * float(e0)); L0 = lam**2 / (4 * (4 - E * E)); r = [lyap(p, q, s * e0, E * s2, lam, 5 * 10**7, rng) for s, s2 in ((1, 1), (-1, 1), (1, -1))]
    print("  %d/%d theta=%.2f A=%.0f:  alpha=p/q+eps %.4f (%.4f)   p/q-eps %.4f (%.4f)   -E %.4f (%.4f)" % ((p, q, th, A) + tuple(v / L0 for x in r for v in x)))
print("time %.0f s" % (time.time() - t0))
