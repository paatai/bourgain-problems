"""Auditor A, Lemma C.6: exact product over one cell against the three-factor formula, for q up to about 1300 at fixed eta = q^2 eps.
Tools: audit-bulk/A/common.py (exact phases, own constants), audit-bulk/A/lemma1_discrete_functions.py. In sites the windows are |n - n_.| <= T/sqrt(eps), the same as in [D],
because q T/sqrt(eta) = T/sqrt(eps).  Relative errors || T_ex - T_K || / || T_K ||, maximum over the samples."""
import sys, os, math, time, random, cmath
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "audit-bulk", "A"))
import numpy as np
import common
from common import *
from lemma1_discrete_functions import win, dn_int
class Case2(Case):
    def __init__(self, p, q, eps, h, vr, A, x, y, K=0):
        self.p, self.q, self.h, self.A = p, q, h, A
        self.a = round((Fr(p, q) + Fr(eps)) * M64); self.al = Fr(self.a, M64); self.eps = self.al - Fr(p, q); assert self.eps > 0
        self.ell = 1 / (q * self.eps); self.vr = Fr(vr); self.th = (h + self.vr) / q
        self.kap = math.pi * float(self.th); self.E = 2 * math.cos(self.kap); self.lam = A * math.sqrt(q * float(self.eps)); self.s = A / (2 * math.sin(self.kap))
        self.X = round(Fr(x) * M64) % M64; self.x = Fr(self.X, M64); self.setK(K); self.sety(y)
        n = np.arange(q, dtype=np.int64); self.B = list(np.fft.fft(np.exp(2j * np.pi * ((p * n * (n - q)) % (2 * q)) / (2 * q))) / q)
        self.r = pow(p, -1, q) * h % q if q > 1 else 0; self.chi = -2 * math.pi * frac(Fr(self.r * h, q) + self.vr**2 * self.ell / q)
    def dsum(self, u0, u1):     # block form: q * sum_j cot pi(f + j/q) = cot pi q f; integral of (s^2 eta/8)[cot pi(vr - eta v) + cot pi(vr + eta v)] dv with eta v = q eps u
        vr = float(self.vr); k = self.q * float(self.eps); f = lambda u: -math.log(abs(math.sin(math.pi * (vr - k * u)))) + math.log(abs(math.sin(math.pi * (vr + k * u)))); return self.s**2 / (8 * math.pi) * (f(u1) - f(u0))
def model2(C, tau, T):          # with the second-order diagonal terms inside of the windows (they are O(T sqrt eta))
    v = C.vr * C.ell; q = C.q; z = C.Gamma() + 1j * tau; ph = lambda j: cmath.phase(C.B[j % q])
    t1 = 2 * math.pi * frac(C.vr / q * C.c); t2 = 2 * math.pi * frac(C.vr**2 * C.ell / (2 * q))
    zp = z + ph(C.K - C.h) - ph(C.K) + t1 - t2; zm = z + ph(C.K + C.h) - ph(C.K) - t1 - t2
    a, b, l1, h1 = win(C, C.c - v, T, 1); d1, d2, l0, h0 = win(C, C.c, T, 0, z); a2, b2, l2, h2 = win(C, C.c + v, T, 1)
    R = lambda c: np.diag([cmath.exp(-1j * c), cmath.exp(1j * c)]); I = lambda lo, hi: dn_int(C, lo, hi)
    Up = np.array([[a, b * cmath.exp(-1j * zp)], [b.conjugate() * cmath.exp(1j * zp), a.conjugate()]]); Um = np.array([[a2.conjugate(), -b2.conjugate() * cmath.exp(1j * zm)], [-b2 * cmath.exp(-1j * zm), a2]])
    p, m, w0 = I(l1, h1) / 2, I(l2, h2) / 2, I(l0, h0) / 2
    return R(I(h2 + 1, C.hi) + m) @ Um @ R(I(h0 + 1, l2 - 1) + m + w0) @ np.diag([d1, d2]) @ R(I(h1 + 1, l0 - 1) + p + w0) @ Up @ R(I(C.lo, l1 - 1) + p)
if __name__ == "__main__":
    random.seed(11); t0 = time.time()
    fr = [("golden", 5, 8), ("golden", 21, 34), ("golden", 89, 144), ("golden", 377, 610), ("golden", 987, 1597), ("sqrt2", 5, 12), ("sqrt2", 169, 408), ("digits", 9, 83), ("digits", 83, 1337), ("p=1", 1, 13), ("p=1", 1, 144), ("p=1", 1, 610), ("p=1", 1, 1597)]
    etas = [2**-10, 2**-12, 2**-14, 2**-16]; Ts = {2**-10: (2, 4), 2**-12: (2, 4, 8), 2**-14: (4, 8, 16), 2**-16: (4, 8, 16, 32)}
    for tau in (0.0, 1.0):
        print("tau = %.0f; columns: eta = 2^-10 (T=2,4) | 2^-12 (T=2,4,8) | 2^-14 (T=4,8,16) | 2^-16 (T=4,8,16,32); 4 samples (x,y,K,kappa), A = 3..4" % tau)
        for name, p, q in fr:
            row = []
            for eta in etas:
                m = {T: 0 for T in Ts[eta]}
                for i in range(4 if q * 65536 < 5e7 or eta > 2**-15 else 2):
                    h = random.randrange(max(1, q // 5), max(2, 4 * q // 5)); vr = Fr(random.uniform(.2, .3)).limit_denominator(10**6)
                    C = Case2(p, q, eta / q**2, h, vr, random.uniform(3, 4), random.random(), random.random(), K=random.randint(-q, q)); X = C.exact(tau)
                    for T in Ts[eta]:
                        Y = model2(C, tau, T); m[T] = max(m[T], np.linalg.norm(X - Y, 2) / np.linalg.norm(Y, 2))
                row.append(" ".join("%.1e" % m[T] for T in Ts[eta]))
            print("  %-7s %4d/%-5d | %s   [%.0f s]" % (name, p, q, " | ".join(row), time.time() - t0)); sys.stdout.flush()
