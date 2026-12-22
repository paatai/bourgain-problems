# Second audit of Theorem U: overlapping resonances (s = 10, varrho/sqrt(eta) about 2 to 4; L/L_* far from 1).  By Lemma C.3 the phases of the three resonant waves are tied by
# b_{K+h} + b_{K-h} - 2 b_K = -2 pi c, c = r h/q mod 1 (p r = h mod q).  For q = 1: c = 0.  At fixed (s, eta, varrho) the six-wave model depends on p/q and h only through c (and through the frequencies of the phases in K,
# which should matter little).  So L/L_* and (N-N_0)q/eta must be functions of c alone, up to O(sqrt(eta)), for all q.  We fit a trigonometric polynomial in c to small q (2 to 40) and look at the residuals for large q.
import subprocess, math, random, sys, numpy as np
from u1_weyl_sup import digits_of, Mclass
random.seed(4); s = float(sys.argv[1]); vr = float(sys.argv[2]); n = int(sys.argv[3]); cells = int(sys.argv[4]); etas = [float(e) for e in sys.argv[5].split(',')]
def run(p, q, eta, h, cells):
    o = subprocess.run(["./u3_lyap", str(p), str(q), repr(eta), str(s), repr((h + vr) / q), repr(vr), str(cells), str(random.randrange(10**6))], capture_output=True, text=True).stdout.split("|"); return float(o[2].split()[0]), float(o[2].split()[1]), float(o[3].split()[0])
def sample(qa, qb, num, eta):
    R = []
    while len(R) < num:
        q = random.randint(qa, qb); p = random.randrange(1, q); h = random.randrange(q)
        if math.gcd(p, q) > 1 or Mclass(digits_of(p, q)) > 14 or math.sin(math.pi * (h + vr) / q) < .3: continue
        c = h * pow(p, -1, q) * h % q / q; R.append((c,) + run(p, q, eta, h, cells) + (p, q, h))
    return R
def basis(c, D=5): c = np.asarray(c)[:, None]; k = np.arange(1, D + 1); return np.hstack([np.ones_like(c), np.cos(2 * np.pi * c * k), np.sin(2 * np.pi * c * k)])
for eta in etas:
    print("s = %g, varrho = %g, eta = %g, cells %d" % (s, vr, eta, cells)); z = run(0, 1, eta, 0, 20000); print("  q = 1 (c = 0): L/L_* = %.4f, (N-N_0)q/eta = %.3f" % (z[0], z[2]))
    S = sample(2, 40, 3 * n, eta); B = basis([r[0] for r in S]); f1 = np.linalg.lstsq(B, np.array([r[1] for r in S]), rcond=None)[0]; f2 = np.linalg.lstsq(B, np.array([r[3] for r in S]), rcond=None)[0]
    t = np.linspace(0, .9, 10); print("  fit for q in [2,40]: c = 0, 0.1, ..., 0.9: L/L_* = " + " ".join("%.3f" % v for v in basis(t) @ f1) + "; (N-N_0)q/eta = " + " ".join("%.2f" % v for v in basis(t) @ f2))
    for name, R in (("[2,40]", S), ("[100,300]", sample(100, 300, n, eta)), ("[500,1000]", sample(500, 1000, n, eta))):
        A = basis([r[0] for r in R]); a = np.array([r[1] for r in R]); d = np.array([r[3] for r in R]); ra = a - A @ f1; rd = d - A @ f2
        print("  q in %-11s n = %3d: L/L_* from %.3f to %.3f, rms residual %.4f, largest %.4f (statistical error %.4f) | (N-N_0)q/eta from %.2f to %.2f, rms residual %.3f, largest %.3f" % (name, len(R), a.min(), a.max(), np.sqrt((ra**2).mean()), abs(ra).max(), np.median([r[2] for r in R]), d.min(), d.max(), np.sqrt((rd**2).mean()), abs(rd).max()), flush=True)
