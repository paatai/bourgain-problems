"""Auditor A, place (9): near and at excluded energies (||2 q kappa/pi|| -> 0), fixed A and eps."""
import sys, time, random
from predict2 import *; from lyaplib import lyap, eps_generic
rng = random.Random(11); t0 = time.time()
ds = (0, 1e-4, 3e-4, 1e-3, 2e-3, 3e-3, 5e-3, 7e-3, .01, .015, .02, .03, .05, .1)
for q, p, th0, name, eps0, A in ((1, 0, .5, "E = 0", 1e-5, 8.0), (1, 0, .5, "E = 0", 1e-6, 8.0), (1, 0, .5, "E = 0", 1e-5, 16.0), (2, 1, .5, "E = 0", 1e-5, 8.0), (2, 1, .25, "E = sqrt2", 1e-5, 8.0), (3, 1, 1/3, "E = 1", 1e-5, 8.0), (3, 1, .5, "E = 0", 1e-5, 8.0), (3, 1, 1/6, "E = sqrt3", 1e-5, 8.0)):
    e0 = eps_generic(q, eps0); lam = A * math.sqrt(q * float(e0)); out = []
    for d in ds:
        kap = math.pi * (th0 - d / (2 * q)); E = 2 * math.cos(kap); L0 = lam**2 / (16 * math.sin(kap)**2); m, sd = lyap(p, q, e0, E, lam, 4 * 10**7 if eps0 > 5e-6 else 2 * 10**8, rng); out.append("%.0e: %.3f(%.3f)" % (d, m / L0, sd / L0))
    print("q=%d p=%d near %s  A=%.0f eps=%.0e s=%.2f sqrt(q eps)=%.4f   dist ||2q kappa/pi||: L/L_* (+-)\n   " % (q, p, name, A, eps0, A / (2 * math.sin(math.pi * th0)), math.sqrt(q * eps0)), "  ".join(out)); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
