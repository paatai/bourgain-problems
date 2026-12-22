"""Auditor A, Theorem U and Lemma C.6: L/L_* for different q at the SAME eta, s, varrho and (nearly) the same chi' mod 2 pi.
For q = 1 chi'/2pi = -varrho^2/eta. For q > 1 it is -r h/q - varrho^2/eta, p r = h mod q; we take the h in [q/5, 4q/5] for which r h/q is closest to an integer.
Then the limit objects of Lemma C.6 agree for all q, and the difference of L/L_* between q and 1 is a pure finite-eta correction. Lemma C.6 says that it vanishes with eta uniformly in q."""
import sys, math, time, random
from fractions import Fraction as Fr
from partD_match_guarded import run, GG
if __name__ == "__main__":
    t0 = time.time(); R = random.Random(21); fr = [(0, 1), (34, 55), (89, 144), (377, 610), (987, 1597), (83, 1337), (1, 610)]
    def besth(p, q):
        if q == 1: return 0, 0.
        ip = pow(p, -1, q); return min(((lambda d: (abs(d), h, d))(((ip * h * h) % q / q + .5) % 1 - .5) for h in range(q // 5, 4 * q // 5 + 1)), key=lambda t: t[0])[1:]
    H = {(p, q): besth(p, q) for p, q in fr}; print("h and the mismatch of chi'/2pi: " + "  ".join("%d/%d: h=%d, %.4f" % (p, q, H[p, q][0], H[p, q][1]) for p, q in fr))
    print("L/L_* (statistical error in units of 0.001) for p/q = " + ", ".join("%d/%d" % f for f in fr))
    for s, vr in [(7.874, .0742)] + [(R.uniform(3, 8), R.uniform(.06, .44)) for _ in range(4)]:
        for N in (512, 2048, 8192):
            row = []
            for p, q in fr:
                if q * N > 3.4e6: row.append("    -   "); continue
                v, e = run(p, q, 1 / (N + GG), H[p, q][0], vr, s, 300 if q * N < 1e6 else 120, 9); row.append("%.3f(%.0f)" % (v, 1000 * e))
            print("  s = %.2f varrho = %.3f 1/eta = %5d.6 varrho/sqrt(eta) = %4.1f s sqrt(eta) = %.2f | %s   [%.0f s]" % (s, vr, N, vr * math.sqrt(N), s / math.sqrt(N), "  ".join(row), time.time() - t0)); sys.stdout.flush()
