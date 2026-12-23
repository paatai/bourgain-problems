# Second audit of Theorem U: end-to-end test of "the block cocycle is the case q = 1 with eps replaced by eta".
# In the limit eta -> 0 the sequence of cell matrices depends on p/q only through  alpha' = 1/eta + pbar/q,  omega' = pbar h/q - varrho/eta  (frequencies of z_K and z_K^+ - z_K in K)  and
# chi'/(2 pi) = -pbar h^2/q - varrho^2/eta, all mod 1.  For a random p/q of the class C_14, random h, varrho, eta we look for a partner with q = 1 (integer shift j of 1/eta, small change of varrho)
# with the same three numbers (and eta equal up to 2 per cent, because the drift between the windows depends on log eta) and compare L/L_* and (N_lam-N_0)q/eta.  Theorem U says that the differences are O(sqrt(eta) log), whatever q is.
import subprocess, sys, random, math, numpy as np
from u1_weyl_sup import digits_of, Mclass
eta0 = float(sys.argv[1]); s = float(sys.argv[2]); num = int(sys.argv[3]); cells = int(sys.argv[4]); qa, qb = int(sys.argv[5]), int(sys.argv[6]); random.seed(int(sys.argv[7]))
def run(p, q, eta, h, vr, cells):
    o = subprocess.run(["./u3_lyap", str(p), str(q), repr(eta), str(s), repr((h + vr) / q), repr(vr), str(cells), str(random.randrange(10**6))], capture_output=True, text=True).stdout.split("|"); return float(o[2].split()[0]), float(o[2].split()[1]), float(o[3].split()[0])
A = []; B = []; D = []; F = []
print("eta0 = %g, s = %g, cells = %d\n  p/q        kappa/pi varrho  mismatch | L/L_*  (q)   (q=1)  | (N-N_0)q/eta (q)  (q=1)" % (eta0, s, cells))
while len(A) < num:
    q = random.randint(qa, qb); p = random.randrange(1, q)
    if math.gcd(p, q) > 1 or Mclass(digits_of(p, q)) > 14: continue
    h = random.randrange(q); vr = random.uniform(.08, .42)
    if math.sin(math.pi * (h + vr) / q) < .3: continue
    eta = eta0 * random.uniform(.8, 1.2); pb = pow(p, -1, q); J = np.arange(-int(.02 / eta), int(.02 / eta)); v1 = vr + np.linspace(-.004, .004, 81)[:, None]
    H = 1 / eta + pb / q + J; w = (pb * h / q - vr / eta) + v1 * H; c = (pb * h * h / q + vr**2 / eta) - v1**2 * H; w -= np.round(w); c -= np.round(c); m = np.hypot(w, c); i = np.unravel_index(np.argmin(m), m.shape)
    r = run(p, q, eta, h, vr, cells); t = run(0, 1, float(1 / H[i[1]]), 0, float(v1[i[0], 0]), 4 * cells); A.append(r[0]); B.append(t[0]); D.append(r[2]); F.append(t[2])
    print("%4d/%-5d    %.4f  %.4f  %.4f   | %.4f(%2.0f)  %.4f(%2.0f)  | %7.4f  %7.4f" % (p, q, (h + vr) / q, vr, m[i], r[0], 1e4 * r[1], t[0], 1e4 * t[1], r[2], t[2]), flush=True)
A, B, D, F = map(np.array, (A, B, D, F)); print("L/L_*: standard deviation over the instances %.4f, rms difference to the partner %.4f, largest %.4f, correlation %.3f" % (A.std(), np.sqrt(((A - B)**2).mean()), abs(A - B).max(), np.corrcoef(A, B)[0, 1]))
print("(N-N_0)q/eta: standard deviation %.4f, rms difference %.4f, largest %.4f, correlation %.3f" % (D.std(), np.sqrt(((D - F)**2).mean()), abs(D - F).max(), np.corrcoef(D, F)[0, 1]))
