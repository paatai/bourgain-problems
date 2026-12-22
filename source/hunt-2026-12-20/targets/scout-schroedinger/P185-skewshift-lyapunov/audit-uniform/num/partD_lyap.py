"""Auditor A, Theorem U: L / L_* at fixed eta = q^2 eps for growing q, random energies with sin kappa >= 0.3, || 2 q kappa/pi || >= 0.1.  Exact phases, 16 orbits."""
import sys, os, math, random, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "audit-bulk", "A"))
import numpy as np
from fractions import Fraction as Fr
from lyaplib import *
rng = random.Random(3); t0 = time.time(); GG = Fr(GOLD)
print("eta = q^2 eps = 1/(N + golden mean); L/L_*: min, mean, max over the energies; largest statistical error (one standard deviation)")
for A in (6, 12):
    for N in (64, 512, 4096):
        for p, q in ((0, 1), (5, 8), (21, 34), (89, 144), (377, 610), (987, 1597), (83, 1337), (1, 610)):
            eta = 1 / (N + GG); eps = eta / q**2; ell = q / float(eta); n = int(max(60 * ell, 2e6)); ne = 12
            if n * 16 * ne > 4e9 * 3: continue
            r = []; er = []
            while len(r) < ne:
                k = rng.uniform(0, math.pi); u = 2 * q * k / math.pi
                if math.sin(k) < .3 or abs(u - round(u)) < .1: continue
                lam = A * math.sqrt(q * float(eps)); Ls = lam**2 / (16 * math.sin(k)**2); L, e_ = lyap(p, q, eps, 2 * math.cos(k), lam, n, rng); r.append(L / Ls); er.append(e_ / Ls)
            print("  A = %2d  1/eta = %4d.6  p/q = %4d/%-5d lambda = %.1e | %.3f %.3f %.3f | %.3f   [%.0f s]" % (A, N, p, q, lam, min(r), sum(r) / ne, max(r), max(er), time.time() - t0)); sys.stdout.flush()
