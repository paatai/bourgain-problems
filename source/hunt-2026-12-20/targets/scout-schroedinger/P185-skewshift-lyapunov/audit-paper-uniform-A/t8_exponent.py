# The values of L/(q eps) that are printed in Section 11 of the final text: 5.28(9) for 10946/17711, 5.29(2) for q = 1, 4.43(3) for 8/13, 5.47(3) for 89/144, limit formula 4.19.
# Own iteration with exact phases (lyaplib of audit-bulk/A), other seeds. L/(q eps) = (L/L_*) s^2/4. eta is chosen near 0.003 such that chi' is the same as for 10946/17711.
import sys, os, time, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit-uniform", "num")); sys.dont_write_bytecode = True
from partD_match_guarded import run, chi
t0 = time.time(); P, Q, vr, eta0 = 10946, 17711, Fr(12, 100), Fr(3, 1000); h0 = int(.42 * Q); s = 8 / (2 * math.sin(math.pi * (h0 + .12) / Q)); c0 = chi(P, Q, h0, vr, eta0)
print("s = %.4f  chi'/2pi = %.4f" % (s, c0))
for p, q, h, cells in ((0, 1, 0, 40000), (8, 13, 5, 12000), (89, 144, 60, 6000), (P, Q, h0, 250)):
    d = (chi(p, q, h, vr, eta0) - c0 + .5) % 1 - .5; eta = 1 / (1 / eta0 + Fr(d) / vr**2); b = pow(p, -1, q) if q > 1 else 0
    v, e = run(p, q, eta, h, .12, s, cells, 77)
    print("%5d/%-5d h = %5d eta = %.6f chi_0/2pi = %.4f  chi'/2pi = %.4f:  L/(q eps) = %.4f(%.4f)  L/L_* = %.4f   [%.0f s]" % (p, q, h, float(eta), -(b * h * h % q) / q, chi(p, q, h, vr, eta), v * s * s / 4, e * s * s / 4, v, time.time() - t0), flush=True)
