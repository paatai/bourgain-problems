"""Own check of Lemma 1 (P185, Theorem D). Referee B, 22 December 2026. Floating point, not a proof.

The exact cell matrix  T_ex = prod_{n in C_K} (1+W_n)  is compared with
 (a) the product of three matrices of Lemma 1 for finite T (Landau-Zener matrices from the ODE, phases chi_i from the sums of d_n),
 (b) my closed formula for its limit T -> infinity  (nu = s^2/(8 pi), u-independent phases):
       a = exp(pi nu),  b' = -(s/2pi) e^{pi nu/2} sinh(pi nu) Gamma(i nu) e^{-i pi/4} exp(i nu log(pi q^2 eps/(2 sin^2(2 pi varrho)))),
       zeta = s cos(z + pi/4),
       T_inf = [[a, -conj(b') e^{i z-}],[-b' e^{-i z-}, a]] diag(e^{i zeta}, e^{-i zeta}) [[a, b' e^{-i z+}],[conj(b') e^{i z+}, a]].
All phases theta_n are exact integers mod 2^64 (alpha, x, y are dyadic numbers).
usage: python3 own_cell.py [part]      parts: T, eps, q, all"""
import sys
from fractions import Fraction as Fr
from math import gcd, pi

import numba as nb
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import fresnel, loggamma

M64 = 1 << 64


@nb.njit(cache=True)
def product(n0, n1, a, X, Y, lam, kap, tau):
    """prod_{n0<=n<=n1} (1+W_n), larger n on the left. The phases are recomputed from the exact integers
    every 128 steps and continued by multiplication in between (error about 1e-14)."""
    sk = 2 * np.sin(kap)
    m11, m12, m21, m22 = 1 + 0j, 0j, 0j, 1 + 0j
    e1, e2 = 0.5 * lam * np.exp(-tau) / sk, 0.5 * lam * np.exp(tau) / sk
    c = 2 * np.pi / 18446744073709551616.0
    g = np.exp(1j * c * np.float64(np.uint64(a)))
    st = np.exp(-2j * kap)
    n = n0
    while n <= n1:
        nn = np.int64(n)
        tri = (nn // 2) * (nn - 1) if nn % 2 == 0 else nn * ((nn - 1) // 2)   # wraps mod 2^64
        th = np.uint64(Y) + np.uint64(nn) * np.uint64(X) + np.uint64(tri) * np.uint64(a)
        w = np.exp(1j * c * np.float64(th))
        r = np.exp(1j * c * np.float64(np.uint64(X) + np.uint64(nn) * np.uint64(a)))
        ph = np.exp(-2j * kap * n)
        top = min(n1, n + 127)
        while n <= top:
            iv = 1j * (e1 * w + e2 * np.conj(w))
            h1, h2 = m11 + ph * m21, m12 + ph * m22
            q = np.conj(ph)
            m11, m12, m21, m22 = m11 + iv * h1, m12 + iv * h2, m21 - iv * q * h1, m22 - iv * q * h2
            w *= r; r *= g; ph *= st
            n += 1
    return m11, m12, m21, m22


def lz(s, T):
    """solution operator of u' = B_+(t) u from -T to T for z+ = 0"""
    def rhs(t, w):
        e = np.exp(-1j * pi * t * t)
        return np.array([0.5j * s * e * w[1], -0.5j * s * np.conj(e) * w[0]])
    r = solve_ivp(rhs, (-T, T), np.array([1 + 0j, 0j]), method="DOP853", rtol=1e-11, atol=1e-13)
    a, bb = r.y[0, -1], r.y[1, -1]
    return a, np.conj(bb)


class Case:
    def __init__(self, p, q, eps, A, kap=None, E=None):
        self.p, self.q, self.A = p, q, A
        self.a = int(round((Fr(p, q) + Fr(eps)) * M64))
        self.eps = float(Fr(self.a, M64) - Fr(p, q))
        self.kap = kap if kap is not None else np.arccos(E / 2)
        t = q * self.kap / pi
        self.h = int(np.floor(t))
        self.rho = t - self.h                              # varrho in (0,1/2)
        assert 0 < self.rho < 0.5, "take kappa with varrho in (0,1/2)"
        self.lam = A * np.sqrt(q * self.eps)
        self.s = A / (2 * np.sin(self.kap))
        self.ell = 1 / (q * self.eps)
        n = np.arange(q, dtype=object)
        ph = np.array([float(Fr(p * int(k) * (int(k) - q), 2 * q) % 1) for k in n])
        beta = np.fft.fft(np.exp(2j * pi * ph)) / q        # beta_j = (1/q) sum e(ph - n j/q)
        assert np.allclose(abs(beta), q ** -0.5)
        self.b = np.angle(beta)

    def random(self, rng, tau, Krange=3):
        self.X = int(rng.integers(0, M64, dtype=np.uint64)); self.Y = int(rng.integers(0, M64, dtype=np.uint64))
        p, q, eps = self.p, self.q, self.eps
        x, y = Fr(self.X, M64), Fr(self.Y, M64)
        xi = q * x + Fr((q - 1) * p, 2)
        self.K = K = int(rng.integers(-Krange, Krange + 1)) - round(xi)      # cells near n = 0
        self.tau = tau
        e_ex = Fr(self.a, M64) - Fr(p, q)
        c = Fr(1, 2) - (xi + K) / (q * e_ex)
        self.c = float(c)
        self.gam = 2 * pi * float((y - e_ex / 2 * c * c) % 1) + self.b[K % q]
        self.z = self.gam + 1j * tau
        r = self.rho
        jp, jm = (-self.h) % q, self.h % q
        d = r * r * self.ell / (2 * q)
        self.zp = self.z + self.b[(K + jp) % q] - self.b[K % q] + 2 * pi * (r / q * self.c - d)
        self.zm = self.z + self.b[(K + jm) % q] - self.b[K % q] - 2 * pi * (r / q * self.c + d)
        lo = int(np.floor(c - Fr(1, 2) / (q * e_ex))) + 1
        hi = int(np.floor(c + Fr(1, 2) / (q * e_ex)))
        m = product(lo, hi, np.uint64(self.a), np.uint64(self.X), np.uint64(self.Y), self.lam, self.kap, tau)
        self.lo, self.hi = lo, hi
        self.Tex = np.array([[m[0], m[1]], [m[2], m[3]]])
        return self

    def dsum(self, lo, hi):
        """sum of d_n over lo < n - c <= hi, my form of the paired second order term: d_n = s^2/(8 ell) (cot pi(r-u)+cot pi(r+u))"""
        n = np.arange(int(np.floor(self.c + lo)) + 1, int(np.floor(self.c + hi)) + 1)
        u = (n - 0.5 - self.c) / self.ell
        return self.s ** 2 / (8 * self.ell) * np.sum(1 / np.tan(pi * (self.rho - u)) + 1 / np.tan(pi * (self.rho + u)))

    def model(self, T, ab=None):
        s, r, L = self.s, self.rho, self.ell
        a, b = ab if ab is not None else lz(s, T)
        w = T / np.sqrt(self.eps)
        assert w < min(r, 0.5 - r) * L / 1.01, "windows overlap"
        c1 = -self.dsum(-L / 2, -r * L - w); c2 = -self.dsum(-r * L + w, -w)
        c3 = -self.dsum(w, r * L - w); c4 = -self.dsum(r * L + w, L / 2)
        S, C = fresnel(np.sqrt(2) * T)
        F = np.sqrt(2) * (C + 1j * S)
        z, zp, zm = self.z, self.zp, self.zm
        zeta = s / 2 * (np.exp(1j * z) * F + np.exp(-1j * z) * np.conj(F))
        D = lambda t: np.diag([np.exp(1j * t), np.exp(-1j * t)])
        Up = np.array([[a, b * np.exp(-1j * zp)], [np.conj(b) * np.exp(1j * zp), np.conj(a)]])
        Um = np.array([[np.conj(a), -np.conj(b) * np.exp(1j * zm)], [-b * np.exp(-1j * zm), a]])
        return D(c4) @ Um @ D(c3) @ D(zeta) @ D(c2) @ Up @ D(c1)

    def limit(self):
        s, r = self.s, self.rho
        nu = s * s / (8 * pi)
        a = np.exp(pi * nu)
        lb = np.log(s / (2 * pi)) + pi * nu / 2 + np.log(np.sinh(pi * nu)) + loggamma(1j * nu)
        b = -np.exp(lb) * np.exp(-1j * pi / 4) * np.exp(1j * nu * np.log(pi * self.q ** 2 * self.eps / (2 * np.sin(2 * pi * r) ** 2)))
        z, zp, zm = self.z, self.zp, self.zm
        zeta = s * np.cos(z + pi / 4)
        Up = np.array([[a, b * np.exp(-1j * zp)], [np.conj(b) * np.exp(1j * zp), a]])
        Um = np.array([[a, -np.conj(b) * np.exp(1j * zm)], [-b * np.exp(-1j * zm), a]])
        return Um @ np.diag([np.exp(1j * zeta), np.exp(-1j * zeta)]) @ Up


nrm = lambda M: np.linalg.norm(M, 2)


def partT(rng):
    print("\n(a) finite T: relative error ||T_ex - T_K(T)|| / ||T_ex|| (norm) and max entry error / ||T_ex||; mean over 8 random (x,y,K); rows q^2 eps, columns T")
    T0 = [2.5, 5, 10, 20, 40, 80]
    for p, q, A, kap in ((0, 1, 4, 0.3 * pi), (1, 2, 4, 1.2 * pi / 2), (1, 3, 4, 1.32 * pi / 3), (2, 5, 4, 2.21 * pi / 5)):
        s = A / (2 * np.sin(kap))
        ab = {T: lz(s, T) for T in T0}
        for tau in (0.0, 0.4):
            print(f" q={q} p={p} s={s:.3f} varrho={q * kap / pi % 1:.3f} tau={tau}:  |a_T| e^(-s^2/8) = " + " ".join("%.4f" % (abs(ab[T][0]) * np.exp(-s * s / 8)) for T in T0) + f"   for T = {T0}")
            for q2e in (1e-4, 1e-5, 1e-6, 1e-7):
                line = []
                r2 = np.random.default_rng(7)
                cs = [Case(p, q, q2e / q ** 2, A, kap=kap).random(r2, tau) for _ in range(8)]
                for T in T0:
                    if T * np.sqrt(q2e) * 1.01 > min(cs[0].rho, 0.5 - cs[0].rho):
                        line.append("   overlap   "); continue
                    e = [(nrm(c.Tex - m) / nrm(c.Tex), abs(c.Tex - m).max() / nrm(c.Tex)) for c in cs for m in [c.model(T, ab[T])]]
                    line.append("%.4f/%.4f" % tuple(np.mean(e, 0)))
                print(f"    q^2 eps = {q2e:.0e}:  " + "  ".join(line), flush=True)


def partE(rng):
    print("\n(b) limit T -> infinity (closed formula with Gamma(i nu)): relative error as eps -> 0; maximum over 8 random (x,y,K)")
    for p, q, A, kap in ((0, 1, 4, 0.3 * pi), (1, 2, 4, 1.2 * pi / 2), (1, 3, 5, 1.32 * pi / 3), (2, 5, 5, 2.21 * pi / 5), (3, 5, 3, 0.15 * pi / 5)):
        for tau in (0.0, 0.5):
            out = []
            for k in range(4):
                eps = 1e-3 / q ** 2 / 10 ** k
                r2 = np.random.default_rng(11)
                e = []
                for _ in range(8):
                    c = Case(p, q, eps, A, kap=kap).random(r2, tau)
                    e.append(nrm(c.Tex - c.limit()) / nrm(c.Tex))
                out.append(max(e))
            print(f" q={q} p={p} A={A} s={c.s:.3f} varrho={c.rho:.3f} tau={tau}: q^2 eps = 1e-3..1e-6: " + "  ".join("%.5f" % v for v in out)
                  + "   last ratio %.2f" % (out[-2] / out[-1]), flush=True)


def partQ(rng):
    print("\n(c) uniformity in q: q^2 eps fixed, s = 2.5 fixed, varrho = 0.3 fixed, kappa near pi/2; maximum over 6 random (x,y,K)")
    for q2e in (1e-2, 1e-3, 1e-4):
        for q in (1, 2, 3, 5, 8, 13, 34, 89, 233, 610, 1597):
            if q / q2e > 2.1e7:
                continue
            h = int(0.45 * q)
            kap = (h + 0.3) * pi / q
            A = 5.0 * np.sin(kap)
            line = []
            ps = sorted({1 % q, *(k for k in (int(round(q * 0.6180339887)), q // 2 - 1, q // 3, q - 1) if 0 < k < q and gcd(k, q) == 1)}) if q > 1 else [0]
            for p in ps:
                r2 = np.random.default_rng(5)
                e = []
                for _ in range(6):
                    c = Case(p, q, q2e / q ** 2, A, kap=kap).random(r2, 0.3)
                    e.append(nrm(c.Tex - c.limit()) / nrm(c.Tex))
                line.append(f"p={p}: {max(e):.4f}")
            print(f" q^2 eps={q2e:.0e} q={q:5d}: " + "  ".join(line), flush=True)


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    rng = np.random.default_rng(1)
    if part in ("T", "all"): partT(rng)
    if part in ("eps", "all"): partE(rng)
    if part in ("q", "all"): partQ(rng)
