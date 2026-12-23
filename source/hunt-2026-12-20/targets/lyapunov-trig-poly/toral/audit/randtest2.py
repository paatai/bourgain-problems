"""Attacks on (a), (b) where the theorem says: no zero (auditor's own program).

S1  sign patterns of the cat map example v: extreme coefficients +-1; only the pattern of +-v should have a zero.
S2  unequal moduli |c_ku| != |c_ks| at the couplings with |lambda c_ku| = 1 and with |lambda c_ks| = 1.
S3  random potentials with coefficients +-1 that violate exactly one group of conditions in (b), lambda = 1.
S4  complex phases, trace > 0: |lambda c_ku| = |lambda c_ks| = 1 but not real.
(S5, small coupling where the spectral density vanishes, is in small_coupling.py.)
"""
import random, sys, time, cmath, math
from fractions import Fraction as Fr
from itertools import product
import numpy as np
from crit import *
from critf import zeros_f
from randtest import minimum, show, MAPS
from numerics import lyap

t0 = time.time()
cat = (2, 1, 1, 1)
A = Aut(*cat)
print("S1: cat map, 2[s1 cos(x1)+s2 cos(x2)+s3 cos(2x1+x2)+cos(3x1+2x2)]")
for s in product((1, -1), repeat=3):
    f = cosines({(1, 0): s[0], (0, 1): s[1], (2, 1): s[2], (3, 2): 1})
    b = minimum(cat, f)
    print("  signs", s + (1,), " (b):", cond_b(A, f)["all"], " (c):", [(e, round(x, 4)) for e, x, _ in zeros(A, f)],
          " min L = %.6f at E = %.4f" % (b[1], b[0]), flush=True)

print("S2: unequal moduli")
for cu, cs in ((1, 2), (2, 1), (1, Fr(1, 2)), (Fr(1, 2), 1), (1, Fr(9, 10)), (Fr(9, 10), 1)):
    f = cosines({(1, 0): 1, (0, 1): cs, (2, 1): 1, (3, 2): cu})
    b = minimum(cat, f)
    print("  v with c_ku =", cu, " c_ks =", cs, " (c):", zeros(A, f), " min L = %.6f at E = %.4f" % (b[1], b[0]), flush=True)

print("S3: random potentials, coefficients +-1, (b) violated")
rng = random.Random(11)
cnt = {"ineq": 0, "latt": 0, "pos": 0}
low = []
while sum(cnt.values()) < 36 and time.time() - t0 < 1500:
    m = rng.choice(MAPS)
    B = Aut(*m)
    ks_ = [k for k in product(range(-3, 4), repeat=2) if k > (0, 0)]
    f = cosines({k: Fr(rng.choice((1, -1))) for k in rng.sample(ks_, rng.choice((1, 2, 2, 3)))})
    c = cond_b(B, f)
    if c["all"]:
        continue
    t = "ineq" if not (c["ineq1"] and c["ineq2"]) else ("latt" if not c["latt"] else "pos")
    if cnt[t] >= 12:
        continue
    cnt[t] += 1
    b = minimum(m, f)
    low.append(b[1])
    print("  %-4s A=%s f: %s  min L = %.6f at E = %.4f" % (t, m, show(f), b[1], b[0]), flush=True)
print("  number", cnt, " smallest minimum %.6f" % min(low), flush=True)

print("S4: cat map, phases")
for j in range(6):
    p = [cmath.exp(2j * math.pi * rng.random()) for _ in range(4)]
    if j >= 3:
        p[3] = p[1]          # equal, but not real
    f = {}
    for k, c in zip(((1, 0), (0, 1), (2, 1), (3, 2)), p):
        f[k] = c
        f[(-k[0], -k[1])] = c.conjugate()
    if j >= 3:               # c_ks is the coefficient at k_s = (0,-1)
        f[(0, -1)] = p[3]
        f[(0, 1)] = p[3].conjugate()
    b = minimum(cat, f)
    print("  phases", ["%.3f" % (cmath.phase(c) / 2 / math.pi) for c in p], " (c), floating point:", zeros_f(A, f),
          " min L = %.6f at E = %.4f" % (b[1], b[0]), flush=True)
print("time %.0f" % (time.time() - t0))
