"""Auditor A, Lemma C.6: the column eta = 2^-12, T = 5 of partC_fixed.py with 48 instead of 12 values of Gamma_K (is the value 3.9 for q = 4181 a trend or a fluctuation?)."""
import sys, random, time, math
from partC_cell import *
random.seed(8); t0 = time.time(); s = 2.0; vr = Fr(27, 100); tau = .5; eta = 2**-12; T = 5; print("s = 2, varrho = 0.27, tau = 0.5, eta = 2^-12, T = 5, 48 values of Gamma: maximum, mean of || T_ex - T_K ||")
for p, q in [(0, 1), (5, 8), (21, 34), (89, 144), (377, 610), (987, 1597), (2584, 4181), (6765, 10946), (83, 1337), (1, 1597), (1, 4001)]:
    r = []
    for g in range(48):
        h = random.randrange(q // 5, max(q // 5 + 1, 4 * q // 5)) if q > 1 else 0; th = (h + float(vr)) / q
        C = Case2(p, q, Fr(eta) / q**2, h, vr, 2 * s * math.sin(math.pi * th), random.random(), 0, K=random.randint(-q, q)); C.setGamma(2 * math.pi * (g + random.random()) / 48)
        X = C.exact(tau); Y = model2(C, tau, T); r.append(np.linalg.norm(X - Y, 2))
    print("  %5d/%-6d %.3f  %.3f   [%.0f s]" % (p, q, max(r), sum(r) / len(r), time.time() - t0)); sys.stdout.flush()
