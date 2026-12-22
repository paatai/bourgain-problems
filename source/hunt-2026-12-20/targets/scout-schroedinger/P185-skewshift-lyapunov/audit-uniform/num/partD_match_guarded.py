"""Auditor A, Theorem U and Lemma C.6: is the deviation of L/L_* from 1 at finite eta an effect of q?
(1) The 12 energies of partD_lyap.py for A = 6, 1/eta = 512.6, p/q = 987/1597 (minimum 0.372): list s, varrho, L/L_*.
(2) For the outlier and for 5 random pairs (s, varrho): the same s, varrho and chi' mod 2 pi for q = 1, 8, 34, 144, 610, 1597 and nearly the same eta.
By Lemma C.6 and the phase identity the law of the cell matrix depends only on (s, varrho, chi', eta), up to errors that are uniform in q and vanish with eta."""
import sys, os, math, random, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "audit-bulk", "A"))
from fractions import Fraction as Fr
from lyaplib import *
t0 = time.time(); GG = Fr(GOLD)
def run(p, q, eta, h, vr, s, cells, seed):          # returns L/L_* and its statistical error
    rng = random.Random(seed); kap = math.pi * (h + vr) / q; lam = 2 * s * math.sin(kap) * math.sqrt(float(eta) / q)
    eps = Fr(eta) / q**2; n = int(max(cells * q / float(eta), 2e6)); L, e = lyap(p, q, eps, 2 * math.cos(kap), lam, n, rng)
    Ls = lam**2 / (16 * math.sin(kap)**2); return L / Ls, e / Ls
def chi(p, q, h, vr, eta):                          # chi'/(2 pi) mod 1:  -r h/q - varrho^2/eta, p r = h mod q
    r = (h * pow(p, -1, q)) % q if q > 1 else 0; return float((-Fr(r * h % q, q) - Fr(vr)**2 / Fr(eta)) % 1)
if __name__ == "__main__":
    print("(1) A = 6, 1/eta = 512.6, 987/1597, the energies of partD_lyap.py"); rng = random.Random(3); out = None
    for A in (6, 12):                                   # same stream of random numbers as in partD_lyap.py
        for N in (64, 512, 4096):
            for p, q in ((0, 1), (5, 8), (21, 34), (89, 144), (377, 610), (987, 1597), (83, 1337), (1, 610)):
                eta = 1 / (N + GG); eps = eta / q**2; n = int(max(60 * q / float(eta), 2e6)); ne = 12; done = 0
                if n * 16 * ne > 4e9 * 3: continue
                if out: break
                target = (A, N, q) == (6, 512, 1597)
                while done < ne:
                    k = rng.uniform(0, math.pi); u = 2 * q * k / math.pi
                    if math.sin(k) < .3 or abs(u - round(u)) < .1: continue
                    done += 1; lam = A * math.sqrt(q * float(eps))
                    if target:
                        L, e = lyap(p, q, eps, 2 * math.cos(k), lam, n, rng); r = L * 16 * math.sin(k)**2 / lam**2; x = q * k / math.pi; h = round(x); vr = x - h
                        print("   sin kappa = %.3f  s = %.2f  delta = s sqrt(eta) = %.2f  varrho = %+.3f  chi'/2pi = %.3f  L/L_* = %.3f (%.3f)" % (math.sin(k), A / (2 * math.sin(k)), A / (2 * math.sin(k)) * math.sqrt(float(eta)), vr, chi(p, q, h, vr, eta), r, e * 16 * math.sin(k)**2 / lam**2)); sys.stdout.flush()
                        if out is None or r < out[0]: best = (r, h, vr, A / (2 * math.sin(k))); out = best
                    else: lyap(p, q, eps, 2 * math.cos(k), lam, 64, rng)      # consumes the same random numbers
    print("   [%.0f s]" % (time.time() - t0)); r, h0, vr0, s0 = out; P, Q = 987, 1597
    fr = [(0, 1), (5, 8), (21, 34), (89, 144), (377, 610), (987, 1597)]; R = random.Random(11)
    cases = [("outlier", s0, vr0, None)] + [("random", R.uniform(3, 8), R.uniform(.06, .44), None) for _ in range(5)]
    print("(2) L/L_* (statistical error) for q = 1, 8, 34, 144, 610, 1597 at the same s, varrho, chi'")
    for name, s, vr, _ in cases:
        for N in (512, 4096):
            eta0 = 1 / (N + GG); c0 = chi(P, Q, h0 if name == "outlier" else int(.37 * Q), vr, eta0); row = []
            for p, q in fr:
                h = (h0 if name == "outlier" else int(.37 * Q)) if q == Q else (round(.37 * q) if q > 1 else 0)
                d = (chi(p, q, h, vr, eta0) - c0 + .5) % 1 - .5; inv = Fr(1) / eta0 + Fr(d) / Fr(vr)**2; eta = 1 / inv; cells = 240 if q * N < 3e6 else 120
                assert abs((chi(p, q, h, vr, eta) - c0 + .5) % 1 - .5) < 1e-6
                v, e = run(p, q, eta, h, vr, s, cells, 5); row.append("%.3f(%.0f)" % (v, 1000 * e))
            print("   %-8s s = %.2f varrho = %+.3f chi'/2pi = %.3f 1/eta about %d: %s   [%.0f s]" % (name, s, vr, c0, N, "  ".join(row), time.time() - t0)); sys.stdout.flush()
