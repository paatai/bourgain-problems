# Check of one sentence in the working copy of the printed paper (3c299914): "for s = 10 and eta = 2e-3 there are values [of |N_lambda - N_0|] near 12 eta/q". Own program u3_lyap (Sturm count, exact phases).
import subprocess, random, math
random.seed(5)
def run(p, q, eta, s, h, vr, cells, seed):
    o = subprocess.run(["./u3_lyap", str(p), str(q), repr(eta), str(s), repr((h + vr) / q), repr(vr), str(cells), str(seed)], capture_output=True, text=True).stdout.split("|"); return float(o[2].split()[0]), float(o[3].split()[0])
for eta in (1e-3, 2e-3):
    for vr in (.05, .06, .08, .1, .15, .25):
        v = []
        for i in range(60):
            q = random.randint(3, 60); p = random.choice([a for a in range(1, q) if math.gcd(a, q) == 1]); h = random.randint(int(.15 * q) + 1, max(int(.15 * q) + 1, int(.85 * q) - 1))
            a, b = run(p, q, eta, 10, h, vr, 400, i); v.append((b, a, p, q, h))
        lo, hi = min(v), max(v); print("s = 10, eta = %.0e, varrho = %.2f: (N-N_0) q/eta from %.2f (p/q = %d/%d, h = %d) to %.2f (p/q = %d/%d, h = %d); L/L_* from %.2f to %.2f" % (eta, vr, lo[0], *lo[2:], hi[0], *hi[2:], min(x[1] for x in v), max(x[1] for x in v)), flush=True)
