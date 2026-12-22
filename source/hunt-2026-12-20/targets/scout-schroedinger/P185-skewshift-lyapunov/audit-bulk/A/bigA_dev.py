"""Auditor A: the case p/q = 1/2, h = 0, varrho = 0.4, A = 70 of bigA.py (ell L - s^2/4 = 0.35 to 0.40, prediction 0.01): more cells, several eps, two seeds."""
import sys, time, random
import bigA_core as c
from predict2 import *; from lyaplib import eps_generic
t0 = time.time()
for seed in (1, 2):
    rng = random.Random(seed); c.rng = rng
    for eps, cells in ((1e-6, 1500), (1e-7, 250), (3e-8, 80)):
        for A in (70.,):
            e0 = eps_generic(2, eps); C = Case(1, 2, e0, 0, Fr(2, 5), A, rng.random(), rng.random()); m, sd = c.growth(1, 2, e0, C.E, C.lam, cells); P = predict2(C)[0] - C.s**2 / 4
            print("seed %d eps %.0e cells 16 x %4d: ell L - s^2/4 = %+.4f (%.4f)  predicted %+.4f   s^4 q eps = %.3f   s^2 q eps * s^2/4 = %.3f" % (seed, eps, cells, m - C.s**2 / 4, sd, P, C.s**4 * 2 * eps, C.s**4 * 2 * eps / 4)); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
