"""Auditor A, place (9): L(E)/L_*(E) by direct iteration (own program, 16 random orbits), against 1 and against the sharper prediction."""
import sys, time, random
from predict2 import *; from lyaplib import lyap, eps_generic
rng = random.Random(20261222); t0 = time.time(); q = int(sys.argv[1]); mill = float(sys.argv[2])
print("  p/q  h  varrho  ||2q k/pi||    E        A      eps        s     s^2/4 |  L/L_*  (+-)    | pred/L_*   | ell*(L-pred)  (+-)   phase spread"); allr = {}
for A in (6.0, 8.0, 12.0):
    for eps0 in (1e-4, 1e-5):
        for i in range(10):
            h = rng.randrange(q); vr = Fr(rng.randint(500, 4500), 10000) if q > 1 else Fr(500 + 440 * i, 10000); p = 0 if q == 1 else rng.choice([r for r in range(1, q) if math.gcd(r, q) == 1])
            e0 = eps_generic(q, eps0); C = Case(p, q, e0, h, vr, A, rng.random(), rng.random()); L0 = C.s**2 / 4 / float(C.ell)
            n = int(mill * 1e6); m, sd = lyap(p, q, e0, C.E, C.lam, n, rng); P, k1, d = predict2(C); l = float(C.ell); allr.setdefault((A, eps0), []).append(m / L0)
            print("  %d/%d  %d  %.3f   %.3f     %+.4f  %4.1f  %.3e  %6.2f %7.2f | %.4f (%.4f) | %.4f     | %+.3f (%.3f)   %.3f" % (p, q, h, float(vr), min(2 * float(vr), 1 - 2 * float(vr)), C.E, A, float(C.eps), C.s, C.s**2 / 4, m / L0, sd / L0, P / (C.s**2 / 4), m * l - P, sd * l, d)); sys.stdout.flush()
for k, v in allr.items(): print("A = %4.1f, eps = %.0e: L/L_* between %.3f and %.3f" % (k[0], k[1], min(v), max(v)))
print("time %.0f s" % (time.time() - t0))
