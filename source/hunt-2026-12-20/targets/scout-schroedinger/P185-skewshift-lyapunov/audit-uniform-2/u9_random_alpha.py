# Second audit of Corollary V: "typical" frequencies.  Random alpha; first k with p_k/q_k in C_14, a_{k+1} >= K0, 5 <= q_k <= 300; lambda = A sqrt(q_k |alpha - p_k/q_k|); random energies with
# sin kappa >= 0.2, ||2 q kappa/pi|| >= 0.2.  L/L_* and (N_lam - N_0) q/eta (true alpha, exact phases mod 2^64; alpha < p/q is reduced to (q-p)/q + |..| as in 5.1).
import random, subprocess, math, sys, numpy as np
from fractions import Fraction as Fr
from u1_weyl_sup import digits_of, Mclass
random.seed(int(sys.argv[1])); K0 = int(sys.argv[2]); num = int(sys.argv[3]); As = [float(a) for a in sys.argv[4].split(',')]; cells = int(sys.argv[5]); cap = float(sys.argv[6]) if len(sys.argv) > 6 else 1e30; res = {A: [] for A in As}; dos = {A: [] for A in As}; seen = 0
print("K0 = %d" % K0); print("  alpha (12 digits)  k  p_k/q_k        a_{k+1}   eta      | A: L/L_* (error in 1e-4) ...")
while len(res[As[0]]) < num:
    al = Fr(random.getrandbits(200), 2**200); x = al; p0, q0, p1, q1 = 1, 0, 0, 1; k = 0; hit = None; seen += 1
    while x and q1 <= 300:
        a = int(1 / x)
        if a >= K0 and q1 >= 5 and Mclass(digits_of(p1, q1)) <= 14: hit = (k, p1, q1, a); break
        x = 1 / x - a; p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0; k += 1
    if not hit: continue
    k, p, q, a = hit; eps = al - Fr(p, q); eta = float(abs(eps) * q * q); P = p if eps > 0 else q - p
    if a > 40 * K0: continue
    while True:
        kap = random.uniform(0, 1); t = 2 * q * kap
        if math.sin(math.pi * kap) >= .2 and abs(t - round(t)) >= .2: break
    h = math.floor(q * kap); vr = q * kap - h; line = "  %.12f  %2d  %4d/%-4d  %8d  %.2e | kappa/pi = %.4f " % (float(al), k, p, q, a, eta, kap)
    for A in As:
        s = A / 2 / math.sin(math.pi * kap); o = subprocess.run(["./u3_lyap", str(P), str(q), repr(eta), repr(s), repr(kap), repr(vr), str(max(150, min(cells, int(cap * eta / q)))), str(random.randrange(10**6))], capture_output=True, text=True).stdout.split("|"); r = float(o[2].split()[0]); res[A].append(r); dos[A].append(float(o[3].split()[0])); line += "  %g: %.4f(%.0f)" % (A, r, 1e4 * float(o[2].split()[1]))
    print(line, flush=True)
for A in As: r = np.array(res[A]); print("A = %g: L/L_* between %.4f and %.4f, rms deviation from 1: %.4f, times A/log A: %.3f;  (N-N_0)q/eta between %.3f and %.3f" % (A, r.min(), r.max(), math.sqrt(((r - 1)**2).mean()), math.sqrt(((r - 1)**2).mean()) * A / math.log(A), min(dos[A]), max(dos[A])))
print("%d random alpha were drawn to find %d with such a convergent with q_k in [5,300]" % (seen, num))
