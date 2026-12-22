# Check of one sentence in Section 11 of the printed paper (version 1): "for q = 1 and the same s, varrho, chi' we found the same value within the statistical error" (p/q = 10946/17711, A = 8, varrho = 0.12, eta = 3e-3).
# Own program u3_lyap. The number chi_0/(2 pi) = -c, c = r h/q mod 1 (p r = h mod q), is 0 for q = 1. All lines have the same s, varrho and the same chi'/(2 pi) = -c - varrho^2/eta mod 1; eta is adjusted (2.6e-3 to 3.1e-3).
import subprocess, math
def run(p, q, eta, s, h, vr, cells, seed):
    o = subprocess.run(["./u3_lyap", str(p), str(q), repr(eta), str(s), repr((h + vr) / q), repr(vr), str(cells), str(seed)], capture_output=True, text=True).stdout.split("|"); return float(o[2].split()[0]), float(o[2].split()[1])
def cc(p, q, h): return (h * pow(p, -1, q) % q) * h % q / q if q > 1 else 0.0
vr = .12; P, Q = 10946, 17711; h0 = int(.42 * Q); s = 8 / (2 * math.sin(math.pi * (h0 + vr) / Q)); x0 = (-cc(P, Q, h0) - vr**2 / 3e-3) % 1
print("s = %.4f, varrho = 0.12, chi'/(2 pi) = %.4f mod 1" % (s, x0))
for p, q, h, cells in ((0, 1, 0, 40000), (89, 144, 60, 8000), (8, 13, 5, 20000), (377, 610, 250, 3000), (377, 610, 251, 3000), (377, 610, 252, 3000), (377, 610, 253, 3000), (377, 610, 254, 3000), (P, Q, h0, 200)):
    c = cc(p, q, h); d = (-c - vr**2 / 3e-3 - x0 + .5) % 1 - .5; eta = vr**2 / (vr**2 / 3e-3 + d); a = run(p, q, eta, s, h, vr, cells, 11)
    print("p/q = %5d/%-5d h = %-5d eta = %.5f  c = %.3f  chi'/(2 pi) = %.4f:  L/L_* = %.4f (%.0f)" % (p, q, h, eta, c, (-c - vr**2 / eta) % 1, a[0], 1e4 * a[1]), flush=True)
