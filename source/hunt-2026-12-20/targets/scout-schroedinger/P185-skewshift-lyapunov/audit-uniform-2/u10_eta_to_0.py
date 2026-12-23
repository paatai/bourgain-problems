# Second audit of Theorem U: the largest deviations found by u4_scan.py at s = 10, eta = 1e-3 (varrho close to rho/2 = 0.05), followed for eta -> 0.
# If eta_0 is independent of q, the deviation must go to 0 at the same rate for q = 1 and for large q.  Uses u3_lyap.c.  usage: u10_eta_to_0.py cells cap
import subprocess, sys
cells = int(sys.argv[1]); cap = float(sys.argv[2]); etas = [2.1e-3, 1.03e-3, 3.1e-4, 1.03e-4, 3.1e-5, 1.03e-5]
def run(p, q, eta, s, kap, vr, seed=5):
    c = max(160, min(cells, int(cap * eta / q))); o = subprocess.run(["./u3_lyap", str(p), str(q), repr(eta), str(s), repr(kap), repr(vr), str(c), str(seed)], capture_output=True, text=True).stdout.split("|"); return float(o[2].split()[0]), float(o[2].split()[1]), float(o[3].split()[0])
print("(a) s = 10; L/L_* (error in 1e-4), then (N-N_0)q/eta; eta = " + ", ".join("%.3g" % e for e in etas))
for p, q, h, vr in ((0, 1, 0, .064), (0, 1, 0, .056), (3, 8, 2, .064), (1, 10, 8, .063), (15, 52, 36, .056), (173, 426, 374, .060), (610, 987, 300, .060), (46, 741, 260, .057)):
    r = [run(p, q, e, 10, (h + vr) / q, vr) for e in etas]; print("  %4d/%-4d kappa/pi %.4f varrho %.3f | " % (p, q, (h + vr) / q, vr) + "  ".join("%.4f(%.0f)" % (a, 1e4 * b) for a, b, _ in r) + " | " + " ".join("%6.2f" % c for _, _, c in r), flush=True)
print("(b) s = 5, varrho = 0.071, eta near 1e-3: 5/47 (kappa/pi = %.4f) against q = 1; L/L_* and (N-N_0)q/eta" % ((39 + .071) / 47))
for e in (.8e-3, .9e-3, 1e-3, 1.1e-3, 1.2e-3):
    a = run(5, 47, e, 5, (39 + .071) / 47, .071); b = run(0, 1, e, 5, .071, .071); print("  eta = %.1e   %.4f(%.0f)  %.4f(%.0f) | %.3f  %.3f" % (e, a[0], 1e4 * a[1], b[0], 1e4 * b[1], a[2], b[2]), flush=True)
