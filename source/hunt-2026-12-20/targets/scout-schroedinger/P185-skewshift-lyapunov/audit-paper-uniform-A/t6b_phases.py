# As t6_phases.py, but 1/eta is moved by multiples of 1/varrho^2 = 69.44. Then chi' and chi_0 are both unchanged, and only the size of eta changes.
# This separates the influence of chi_0 from that of the size of eta.
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit-uniform", "num")); sys.dont_write_bytecode = True
from partD_match3 import *
from partD_match5 import partner
s, vr, c = 4.1298, .12, 1 - .1408; t0 = time.time()
for x0, name in ((0., "chi_0/2pi =  0   "), (.615, "chi_0/2pi = -0.62"), (.3, "chi_0/2pi = -0.30"), (.8, "chi_0/2pi = -0.80")):
    base = (c - x0) % 1 / vr**2                    # vr^2/eta = c - x0 mod 1, x0 = -chi_0/2pi
    for n in range(3, 7):
        N = base + n / vr**2
        if not 260 <= N <= 480: continue
        v0 = []
        for (f1, f2) in ((.2, .1), (.5, .6), (.8, .35)):
            for Q in (144, 233):
                best = partner(Q, f1, f2, c, vr, round(N), None); m, P, h, N2 = best; v, e = run(P, Q, 1 / N2, h, vr, s, 300, 8); pb = pow(P, -1, Q); v0.append((v, e, m, (-(pb * h * h) % Q) / Q))
        print("%s 1/eta about %.1f: L/L_* = %s | mean %.3f  mismatch <= %.3f  [%.0f s]" % (name, N, " ".join("%.3f" % a[0] for a in v0), sum(a[0] for a in v0) / len(v0), max(a[2] for a in v0), time.time() - t0)); sys.stdout.flush()
