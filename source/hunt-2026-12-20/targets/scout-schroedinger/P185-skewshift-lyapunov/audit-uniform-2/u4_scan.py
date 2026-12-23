# Second audit of Theorem U: search for bad fractions.  Random p/q of the class C_14 (q in [qa,qb]), random energies with rho <= varrho mod 1/2, random eta in [0.8,1.2]*eta0;
# distribution of L/L_* and of (N_lam-N_0) q/eta, compared with the same for q = 1.  Uses u3_lyap.c.
import subprocess, sys, random, math, time, numpy as np
from fractions import Fraction
from u1_weyl_sup import cf, digits_of, Mclass
eta0 = float(sys.argv[1]); s = float(sys.argv[2]); rho = float(sys.argv[3]); num = int(sys.argv[4]); cells = int(sys.argv[5]); seed = int(sys.argv[6]); random.seed(seed); c0 = .3
def one(p, q, c0=c0):
    eta = eta0 * random.uniform(.8, 1.2)
    while True:
        vr = random.uniform(rho / 2, .5 - rho / 2); vr = vr if random.random() < .5 else 1 - vr; h = random.randrange(q); kap = math.pi * (h + vr) / q
        if math.sin(kap) >= c0: break
    out = subprocess.run(["./u3_lyap", str(p), str(q), repr(eta), str(s), repr((h + vr) / q), repr(vr), str(cells), str(random.randrange(10**6))], capture_output=True, text=True).stdout.split("|")
    return float(out[2].split()[0]), float(out[2].split()[1]), float(out[3].split()[0]), kap / math.pi, vr
def show(name, R):
    a = np.array([r[0] for r in R]); d = np.array([r[2] for r in R]); print("%-26s n = %3d | L/L_*: min %.3f  5%% %.3f  median %.3f  95%% %.3f  max %.3f | (N-N_0)q/eta: min %.3f  max %.3f | median statistical error of L/L_* %.4f" % (name, len(R), a.min(), np.quantile(a, .05), np.median(a), np.quantile(a, .95), a.max(), d.min(), d.max(), np.median([r[1] for r in R])), flush=True)
print("eta about %g, s = %g, rho = %g, sin kappa >= %g (0.1 for q = 1, so that the same varrho occur; s is fixed), cells %d" % (eta0, s, rho, c0, cells))
R = [one(0, 1, .1) for _ in range(num)]; show("q = 1", R)
for qa, qb in ((2, 9), (10, 49), (50, 199), (200, 499)):
    R = []; worst = None
    while len(R) < num:
        q = random.randint(qa, qb); p = random.randrange(1, q)
        if math.gcd(p, q) > 1 or Mclass(digits_of(p, q)) > 14: continue
        r = one(p, q); R.append(r)
        if worst is None or abs(r[0] - 1) > abs(worst[0][0] - 1): worst = (r, p, q)
    show("q in [%d,%d]" % (qa, qb), R); print("      largest deviation: p/q = %d/%d = %s, kappa/pi = %.4f, varrho = %.3f, L/L_* = %.3f" % (worst[1], worst[2], digits_of(worst[1], worst[2]), worst[0][3], worst[0][4], worst[0][0]), flush=True)
