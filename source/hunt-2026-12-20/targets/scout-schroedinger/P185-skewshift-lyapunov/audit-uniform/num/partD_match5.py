"""Auditor A: spread of L/L_* over fractions with the same limit parameters (s, varrho, f1, f2, c) (see partD_match3.py), for decreasing eta.
Lemma C.6: the cells differ from the limit object by O(sqrt(eta) log(1/eta)) with a constant that does not depend on q. So the spread must go to 0 with eta for every fraction of the class."""
import sys, time
from partD_match3 import *
def partner(Q, f1, f2, c, vr, N, skip):
    best = None; H = np.arange(Q // 5, 4 * Q // 5 + 1)
    for PB in range(1, Q):
        if math.gcd(PB, Q) > 1: continue
        P = pow(PB, -1, Q)
        if M(P, Q) > 3 or P == skip: continue
        N2 = N + f1 - PB / Q; mm = np.maximum(dist(PB * H / Q - vr * N2 - f2), dist(PB * H * H / Q + vr * vr * N2 - c)); i = int(mm.argmin())
        if best is None or mm[i] < best[0]: best = (float(mm[i]), P, int(H[i]), N2)
    return best
if __name__ == "__main__":
    t0 = time.time()
    for s, vr, f1, f2, c in [(7.874, .0742, 0., .7654, .4403), (7.866, .0740, 0., .0571, .0497), (7.874, .0742, .618, .9637, .8223), (5., .3, .41, .2, .7)]:
        print("s = %.3f varrho = %.4f f1 = %.3f f2 = %.4f c = %.4f" % (s, vr, f1, f2, c))
        for N in (512, 2048, 8192):
            row = []
            for Q in (89, 144, 233, 377, 610, 1009, 1597):
                if Q * N > 5.1e6: continue
                m, P, h, N2 = partner(Q, f1, f2, c, vr, N, None); v, e = run(P, Q, 1 / N2, h, vr, s, 300, 8); row.append((v, e, m, "%d/%d" % (P, Q)))
            print("   1/eta about %5d: spread %.3f | %s | mismatch <= %.3f   [%.0f s]" % (N, max(r[0] for r in row) - min(r[0] for r in row), "  ".join("%s %.3f(%.0f)" % (r[3], r[0], 1000 * r[1]) for r in row), max(r[2] for r in row), time.time() - t0)); sys.stdout.flush()
