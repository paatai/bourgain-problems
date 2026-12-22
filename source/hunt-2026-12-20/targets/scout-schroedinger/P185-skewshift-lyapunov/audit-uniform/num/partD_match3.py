"""Auditor A, Theorem U: the outlier L/L_* = 0.372 of partD_lyap.py explained, and a sharp test of the independence of q at finite eta.
By Lemmas C.3 and C.6 the product of the cells depends on p/q only through s, varrho, eta and three numbers mod 1:
   f1 = 1/eta + pb/q        (minus the second difference of z_K/2pi in K; pb = inverse of p mod q),
   f2 = pb h/q - varrho/eta (the slope in K of (z_K^+ - z_K)/2pi),      c = pb h^2/q + varrho^2/eta = -chi'/2pi.
For a reference (p, q, h, eta) and another denominator Q we take P in the class C_3 and H such that f2 and c agree (small mismatch), and
1/eta' = 1/eta + pb/q - PB/Q, so that f1 agrees and eta' = eta up to a relative error 1/500. Then L/L_* must be the same up to small corrections."""
import sys, math, time
import numpy as np
from fractions import Fraction as Fr
from partD_match_guarded import run, GG, W
def cf(p, q):
    a = []
    while q: a.append(p // q); p, q = q, p % q
    return a[1:]
def M(p, q): a = cf(p, q); k = len(a); return max([a[k - 1 - j] / (1 + j)**2 for j in range(k)] + [0])
def par(p, q, h, vr, N): pb = pow(p, -1, q) if q > 1 else 0; return pb / q, (pb * h / q - vr * N) % 1, (pb * h * h / q + vr * vr * N) % 1
dist = lambda u: np.abs((u + .5) % 1 - .5)
if __name__ == "__main__":
    t0 = time.time()
    refs = [(0, 1, 0, .0742, 7.874), (377, 610, 133, .0742, 7.874), (987, 1597, None, None, None)]
    import random
    def outlier():                                      # the fifth energy of partD_lyap.py for A = 6, 1/eta = 512.6, 987/1597 (same stream of random numbers; one call of lyap uses 2W numbers of 64 bits)
        rng = random.Random(3)
        for A in (6, 12):
            for N in (64, 512, 4096):
                for p, q in ((0, 1), (5, 8), (21, 34), (89, 144), (377, 610), (987, 1597), (83, 1337), (1, 610)):
                    if int(max(60 * q * (N + GG), 2e6)) * 16 * 12 > 4e9 * 3: continue
                    done = 0
                    while done < 12:
                        k = rng.uniform(0, math.pi); u = 2 * q * k / math.pi
                        if math.sin(k) < .3 or abs(u - round(u)) < .1: continue
                        done += 1; [rng.getrandbits(64) for _ in range(2 * W)]; x = q * k / math.pi
                        if (A, N, q, done) == (6, 512, 1597, 5): return round(x), x - round(x), A / (2 * math.sin(k))
    for p, q, h, vr, s in refs:
        N = 512 + GG
        if h is None: h, vr, s = outlier()
        f1, f2, c = par(p, q, h, vr, N); v, e = run(p, q, 1 / N, h, vr, s, 1500, 5)
        print("reference %d/%d h = %d s = %.3f varrho = %.4f 1/eta = %.3f: f1 = %.4f f2 = %.4f c = %.4f   L/L_* = %.3f(%.0f)" % (p, q, h, s, vr, N, (N + f1) % 1, f2, c, v, 1000 * e)); sys.stdout.flush()
        for Q in (89, 233, 610, 1009, 1597, 2003):
            best = None; H = np.arange(Q // 5, 4 * Q // 5 + 1)
            for PB in range(1, Q):
                if math.gcd(PB, Q) > 1: continue
                P = pow(PB, -1, Q)
                if M(P, Q) > 3 or (P, Q) == (p, q): continue
                N2 = N + f1 - PB / Q; m = np.maximum(dist(PB * H / Q - vr * N2 - f2), dist(PB * H * H / Q + vr * vr * N2 - c)); i = int(m.argmin())
                if best is None or m[i] < best[0]: best = (float(m[i]), P, int(H[i]), N2)
            m, P, hh, N2 = best; v, e = run(P, Q, 1 / N2, hh, vr, s, 400, 6)
            print("     %5d/%-5d M = %.2f h = %4d 1/eta = %.3f mismatch %.4f   L/L_* = %.3f(%.0f)   [%.0f s]" % (P, Q, M(P, Q), hh, N2, m, v, 1000 * e, time.time() - t0)); sys.stdout.flush()
