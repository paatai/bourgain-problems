"""Auditor A, Lemma C.6, uniformity in q: s, varrho, tau and the cut-off T are the same for all q; Gamma_K runs over 12 values; x and K are random.
Then T_K depends on q only through chi' and the b_j.  Absolute errors as in the lemma, maximum over the 12 values of Gamma, and the norm of T_K."""
import sys, random, time, math
from partC_cell import *
random.seed(5); t0 = time.time(); s = 2.0; vr = Fr(27, 100); tau = .5
fr = [(0, 1), (5, 8), (21, 34), (89, 144), (377, 610), (987, 1597), (2584, 4181), (169, 408), (9, 83), (83, 1337), (1, 144), (1, 1597), (305, 611)]
et = [(2**-8, 1.5), (2**-10, 2.5), (2**-12, 2.5), (2**-12, 5), (2**-14, 2.5), (2**-14, 5), (2**-14, 10), (2**-16, 5), (2**-16, 20)]
print("s = 2, varrho = 0.27, tau = 0.5: max over Gamma of || T_ex - T_K ||   (max || T_K || about %.0f)" % 0); print("   p/q       | " + " ".join("eta=2^%d,T=%-4g" % (round(math.log2(a)), b) for a, b in et))
for p, q in fr:
    row = []; nm = 0
    for eta, T in et:
        if q / eta * 12 > 8e8: row.append("      -      "); continue
        m = 0
        for g in range(12):
            h = random.randrange(q // 5, max(q // 5 + 1, 4 * q // 5)) if q > 1 else 0; th = (h + float(vr)) / q
            C = Case2(p, q, Fr(eta) / q**2, h, vr, 2 * s * math.sin(math.pi * th), random.random(), 0, K=random.randint(-q, q)); C.setGamma(2 * math.pi * (g + random.random()) / 12)
            X = C.exact(tau); Y = model2(C, tau, T); m = max(m, np.linalg.norm(X - Y, 2)); nm = max(nm, np.linalg.norm(Y, 2))
        row.append("    %.3f    " % m)
    print("  %4d/%-5d | %s | ||T_K|| <= %.1f  [%.0f s]" % (p, q, " ".join(row), nm, time.time() - t0)); sys.stdout.flush()
