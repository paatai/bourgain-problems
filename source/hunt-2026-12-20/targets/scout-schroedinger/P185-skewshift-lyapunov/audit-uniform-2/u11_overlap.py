# Second audit of Theorem U: strong coupling and overlapping resonances (s = 10, varrho/sqrt(eta) about 2 to 4), where L/L_* is far from 1.  The product formula of the theorem is not accurate there, but the statement
# "the block cocycle is the case q = 1 with eps replaced by eta" must still hold up to O(sqrt(eta)).  Partner with q = 1: same s, eta, and varrho' next to varrho with the same chi'/(2 pi) = -r h/q - varrho^2/eta mod 1 (r = h/p mod q).
# varrho mod 1 > 1/2 is reflected by E -> -E: h -> q-h-1, varrho -> 1-varrho.
import subprocess, math
def run(p, q, eta, s, kap, vr, cells, seed):
    o = subprocess.run(["./u3_lyap", str(p), str(q), repr(eta), str(s), repr(kap), repr(vr), str(cells), str(seed)], capture_output=True, text=True).stdout.split("|"); return float(o[2].split()[0]), float(o[2].split()[1]), float(o[3].split()[0])
s = 10
for eta in (1.03e-3, 3.1e-4):
    print("s = 10, eta = %g:   p/q  kappa/pi  varrho | chi'/(2 pi) mod 1 | varrho' of the partner | L/L_*: q, partner | (N-N_0)q/eta: q, partner" % eta)
    for p, q, h, vr in ((3, 8, 2, .064), (1, 10, 8, .063), (15, 52, 36, .056), (173, 426, 374, .060), (610, 987, 300, .060), (46, 741, 260, .057), (377, 610, 100, .062), (377, 610, 101, .062), (377, 610, 102, .062), (377, 610, 103, .062), (14, 785, 300, .075), (14, 785, 301, .075), (14, 785, 302, .075), (14, 785, 303, .075)):
        r = h * pow(p, -1, q) % q; c = r * h % q / q; best = min((abs(math.sqrt(eta * (vr * vr / eta + c + j)) - vr), math.sqrt(eta * (vr * vr / eta + c + j))) for j in range(-3, 4) if vr * vr / eta + c + j > 0)
        a = run(p, q, eta, s, (h + vr) / q, vr, 1200, 5); b = [run(0, 1, eta, s, best[1], best[1], 20000, sd) for sd in (1, 2, 3)]; bL = sum(x[0] for x in b) / 3; bN = sum(x[2] for x in b) / 3
        print("  %4d/%-4d %.4f  %.3f | %.3f | %.4f | %.4f(%.0f)  %.4f | %6.2f  %6.2f" % (p, q, (h + vr) / q, vr, (-c - vr * vr / eta) % 1, best[1], a[0], 1e4 * a[1], bL, a[2], bN), flush=True)
