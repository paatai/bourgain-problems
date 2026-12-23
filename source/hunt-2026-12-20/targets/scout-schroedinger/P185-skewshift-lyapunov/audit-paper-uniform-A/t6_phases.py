# Sentence of the working copy (21:19): "It also depends on the phases b_j, in particular on chi_0".
# For fixed s, varrho, chi' the number chi_0/2pi = chi'/2pi + varrho^2/eta mod 1 is a function of eta. Here chi_0 and the two other numbers mod 1,
# c1 = 1/eta + pbar/q and c2 = pbar h/q - varrho/eta, are varied separately (own programs of audit-uniform/num, L/L_* from a direct iteration).
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit-uniform", "num")); sys.dont_write_bytecode = True
from partD_match3 import *
from partD_match5 import partner
s, vr, c = 4.1298, .12, 1 - .1408; t0 = time.time()
for N, name in ((337, "chi_0/2pi about 0"), (364, "chi_0/2pi about -0.62")):
    for (f1, f2) in ((.44, .51), (.06, .59), (.95, .94), (.54, .22), (.06, .22), (.54, .59)):
        row = []
        for Q in (144, 233):
            m, P, h, N2 = partner(Q, f1, f2, c, vr, N, None); v, e = run(P, Q, 1 / N2, h, vr, s, 300, 8); pb = pow(P, -1, Q)
            row.append("%d/%d h=%d 1/eta=%.1f chi_0/2pi=%.2f L/L_*=%.3f(%.0f) mismatch %.3f" % (P, Q, h, N2, -((pb * h * h) % Q) / Q, v, 1000 * e, m))
        print("%-22s c1=%.2f c2=%.2f | %s  [%.0f s]" % (name, f1, f2, " | ".join(row), time.time() - t0)); sys.stdout.flush()
