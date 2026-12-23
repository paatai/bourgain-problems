"""Auditor A: p/q = 1/2, h = 0, varrho = 0.4, A = 70 (s = 59.55) at eps = 1e-9, where s^2 sqrt(q eps) = 0.16."""
import time, random
import bigA_core as c
from predict2 import *; from lyaplib import eps_generic
t0 = time.time(); rng = random.Random(5); c.rng = rng
e0 = eps_generic(2, 1e-9); C = Case(1, 2, e0, 0, Fr(2, 5), 70., rng.random(), rng.random()); m, sd = c.growth(1, 2, e0, C.E, C.lam, 9); P = predict2(C)[0] - C.s**2 / 4
print("eps 1e-09 cells 16 x 9: ell L - s^2/4 = %+.4f (%.4f)  predicted %+.4f   x = s^2 sqrt(q eps) = %.3f   time %.0f s" % (m - C.s**2 / 4, sd, P, C.s**2 * math.sqrt(2e-9), time.time() - t0))
