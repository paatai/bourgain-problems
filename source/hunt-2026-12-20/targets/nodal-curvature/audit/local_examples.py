"""Audit (AI-generated): attempts to break int_Gamma |k_0| ds <= C N^2 with explicit harmonic functions f = Re P (q = 0), Gamma = {f = 0} in |z| < 1/2,
N = 1 + log( max_{|z|<=1} |f| / max_{|z|<=1/4} |f| ).  Method independent of scripts/contour_tv.py:

  int_Gamma g ds = h * sum over crossings with horizontal lines of g |nu_x|  +  h * sum over crossings with vertical lines of g |nu_y|,

with the exact curvature k = |P'| Re(P''/P'^2).  P is given through log|P|, P/|P|, L = P'/P, L' (so large growth is no problem); on {Re P = 0}
the curvature is |L| |Im(L'/L^2)|, because arg P is constant there and arg P' = arg P + arg L.
"""
import sys
import numpy as np
from math import lgamma

rng = np.random.default_rng(5)


class Zeros:
    """P = exp(i beta + c1 z + c2 z^2/2) * prod (z - b_j)"""
    def __init__(self, b, c1=0, c2=0, beta=0.0):
        self.b = np.asarray(b, complex); self.c1, self.c2, self.beta = c1, c2, beta

    def ev(self, z):
        z = np.asarray(z, complex); s = z.shape; z = z.ravel()
        la = np.zeros(z.size); ph = np.zeros(z.size); L = np.zeros(z.size, complex); Lp = np.zeros(z.size, complex)
        for i in range(0, z.size, 200000):
            zz = z[i:i + 200000]
            g = 1j * self.beta + self.c1 * zz + self.c2 * zz ** 2 / 2
            d = zz[:, None] - self.b[None, :]; ab = np.abs(d); ab[ab == 0] = 1e-300
            la[i:i + 200000] = g.real + np.log(ab).sum(1)
            ph[i:i + 200000] = g.imag + np.angle(d).sum(1)
            inv = np.conj(d) / ab ** 2
            L[i:i + 200000] = self.c1 + self.c2 * zz + inv.sum(1)
            Lp[i:i + 200000] = self.c2 - (inv ** 2).sum(1)
        return la.reshape(s), np.exp(1j * ph).reshape(s), L.reshape(s), Lp.reshape(s)

    def sign(self, z):
        z = np.asarray(z, complex); s = z.shape; z = z.ravel(); out = np.zeros(z.size)
        for i in range(0, z.size, 200000):
            zz = z[i:i + 200000]
            g = 1j * self.beta + self.c1 * zz + self.c2 * zz ** 2 / 2
            u = np.exp(1j * g.imag)
            for bj in self.b:
                d = zz - bj; u = u * d / np.maximum(np.abs(d), 1e-300)
            out[i:i + 200000] = u.real
        return out.reshape(s)


class Poly:
    """P given by coefficients c_0,...,c_n (increasing powers)"""
    def __init__(self, c):
        c = np.asarray(c, complex)
        self.p = c[::-1]; self.p1 = np.polyder(self.p); self.p2 = np.polyder(self.p1) if len(self.p1) > 1 else np.array([0j])

    def ev(self, z):
        P, P1, P2 = np.polyval(self.p, z), np.polyval(self.p1, z), np.polyval(self.p2, z)
        a = np.abs(P); return np.log(a), P / a, P1 / P, (P2 * P - P1 ** 2) / P ** 2

    def sign(self, z):
        return np.polyval(self.p, z).real


class Fun:
    """P given by callables P, P', P''"""
    def __init__(self, f0, f1, f2):
        self.f = (f0, f1, f2)

    def ev(self, z):
        P, P1, P2 = (g(z) for g in self.f)
        a = np.abs(P); return np.log(a), P / a, P1 / P, (P2 * P - P1 ** 2) / P ** 2

    def sign(self, z):
        return self.f[0](z).real


def growth(P):
    out = []
    for r in (1.0, 0.25):
        z = r * np.exp(2j * np.pi * (np.arange(16384) + 0.5) / 16384)
        la, u, _, _ = P.ev(z)
        with np.errstate(divide='ignore'):
            out.append(np.max(la + np.log(np.abs(u.real))))
    return 1 + out[0] - out[1]


def curvature(P, lines, over=3):
    """returns K, length of Gamma"""
    h = 1.0 / lines; off = -0.5 + h * (np.arange(lines) + 0.5)
    t = np.linspace(-0.5, 0.5, over * lines + 1)
    K = Len = 0.0
    for vert in (False, True):
        for i in range(0, lines, 64):
            y = off[i:i + 64]
            Z = (y[:, None] + 1j * t[None, :]) if vert else (t[None, :] + 1j * y[:, None])
            S = np.sign(P.sign(Z)); I, J = np.nonzero(S[:, :-1] * S[:, 1:] < 0)
            if len(I) == 0:
                continue
            a, b, sa = t[J].copy(), t[J + 1].copy(), S[I, J]
            mk = (lambda s: y[I] + 1j * s) if vert else (lambda s: s + 1j * y[I])
            for _ in range(22):
                c = 0.5 * (a + b); left = np.sign(P.sign(mk(c))) == sa
                a = np.where(left, c, a); b = np.where(left, b, c)
            p = mk(0.5 * (a + b)); p = p[np.abs(p) < 0.5]
            if len(p) == 0:
                continue
            _, u, L, Lp = P.ev(p)
            k = np.abs(L) * np.abs((Lp / L ** 2).imag)
            nu = np.conj(u * L); nu = nu / np.abs(nu)
            w = np.abs(nu.imag) if vert else np.abs(nu.real)
            K += h * (k * w).sum(); Len += h * w.sum()
    return K, Len


def mean_curvature_over_phase(P, n=1500):
    """(1/pi) int_0^pi K(Re(e^{i beta} P)) d beta = (1/pi) int_{D_{1/2}} |L|^2 |Im(L'/L^2)| dA   (coarea formula for arg P)"""
    h = 1.0 / n; x = -0.5 + h * (np.arange(n) + 0.5); tot = 0.0
    for i in range(0, n, 100):
        z = x[None, :] + 1j * x[i:i + 100, None]; z = z[np.abs(z) < 0.5]
        _, _, L, Lp = P.ev(z)
        tot += (np.abs((Lp * np.conj(L) ** 2 / np.abs(L) ** 2).imag)).sum() * h * h
    return tot / np.pi


def show(name, P, lines=1200):
    N = growth(P); K1, _ = curvature(P, lines // 2); K, Le = curvature(P, lines)
    print(f"{name:58s} N={N:7.2f}  K={K:8.2f} (coarser mesh {K1:8.2f})  length={Le:6.2f}  len/N={Le/N:5.3f}  K/N={K/N:6.3f}  K/(N log N)={K/(N*np.log(N)):6.3f}  K/N^2={K/N**2:6.4f}", flush=True)
    return N, K


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if part in ('all', 'exact'):
        print("# closed forms: z^n + c^n has K = 2(n-1) arccos((2c)^n); 1 + exp(Lz) has K = L * |{y: ...}|")
        for n in (5, 10, 20, 40, 80):
            c = np.zeros(n + 1); c[0] = 0.45 ** n; c[n] = 1
            show(f"z^{n} + 0.45^{n}   [exact K = {2*(n-1)*np.arccos(0.9**n):.2f}]", Poly(c))
        for L in (10, 20, 40, 80, 160):
            y = np.linspace(-0.5, 0.5, 4000001)
            with np.errstate(divide='ignore', invalid='ignore'):
                x = -np.log(-np.cos(L * y)) / L
            ex = L * np.mean(np.nan_to_num(x, nan=9) ** 2 + y ** 2 < 0.25)
            show(f"1 + exp({L}z)   [exact K = {ex:.2f}]", Fun(lambda z: 1 + np.exp(L * z), lambda z: L * np.exp(L * z), lambda z: L * L * np.exp(L * z)))
    if part in ('all', 'powers'):
        print("# powers with small perturbations")
        for n in (6, 12, 24, 48):
            for dl in (0.499, 0.49, 0.4, 0.3, 0.1):
                c = np.zeros(n + 1); c[0] = dl ** n; c[n] = 1
                show(f"z^{n} + {dl}^{n}", Poly(c))
        for n in (12, 24, 48):
            c = np.zeros(n + 1, complex); c[n] = 1; m = n // 2
            c[m] = 0.35 ** (n - m); c[m // 2] = c[m] * 0.25 ** (m - m // 2); c[0] = c[m // 2] * 0.15 ** (m // 2)
            show(f"z^{n} + z^{m}, z^{m//2}, 1 with transitions at .35, .25, .15", Poly(c))
            c = np.zeros(n + 1, complex); c[n] = 1; c[0] = 0.45 ** n * 1.0; c[1] = 1j * 0.4 ** (n - 1); c[2] = 0.35 ** (n - 2); c[3] = 1j * 0.3 ** (n - 3)
            show(f"z^{n} + small cubic polynomial", Poly(c))
    if part in ('all', 'cheb'):
        print("# Chebyshev: f = Re( e^{i beta} (T_n(a z) + c) )")
        for n in (8, 16, 32, 64):
            for a, be, cc in ((2.0, np.pi / 2, 0.0), (2.0, 0.3, 0.0), (2.0, 0.0, 0.999), (2.2, 1.0, 0.5), (4.0, 0.0, 0.9)):
                T = np.polynomial.chebyshev.Chebyshev.basis(n)
                T1, T2 = T.deriv(), T.deriv(2); e = np.exp(1j * be)
                w = lambda z, a=a: np.arccos(np.asarray(a * z, complex))
                f0 = lambda z, a=a, e=e, cc=cc, n=n: e * (np.cos(n * w(z)) + cc)
                f1 = lambda z, a=a, e=e, n=n: e * a * n * np.sin(n * w(z)) / np.sin(w(z))
                f2 = lambda z, a=a, e=e, n=n: e * a * a * (n * np.sin(n * w(z)) * np.cos(w(z)) / np.sin(w(z)) ** 3 - n * n * np.cos(n * w(z)) / np.sin(w(z)) ** 2)
                show(f"Chebyshev n={n}, a={a}, beta={be:.2f}, c={cc}", Fun(f0, f1, f2))
    if part in ('all', 'exp'):
        print("# sums of exponentials exp(L w^j z), w = e^{2 pi i/k} (k = 3, 4, 5, 6), and exp(z^2)-type")
        for L in (10, 20, 40, 80):
            for k in (3, 5, 6):
                om = np.exp(2j * np.pi * np.arange(k) / k); ph = np.exp(1j * np.arange(k) ** 2)
                show(f"sum of {k} exponentials, L={L}", Fun(lambda z: sum(p * np.exp(L * o * z) for o, p in zip(om, ph)), lambda z: sum(p * L * o * np.exp(L * o * z) for o, p in zip(om, ph)),
                                                            lambda z: sum(p * (L * o) ** 2 * np.exp(L * o * z) for o, p in zip(om, ph))))
    if part in ('all', 'lattice'):
        print("# P = e^{i beta} e^{-i n z} prod (z - b_j), b_j on a lattice with about n/(4 A^2) * pi points in |z| < 1/2 (spacing A n^{-1/2}); beta = 0.3 and the mean over beta")
        for A in (1.0, 2.0):
            for n in (25, 50, 100, 200, 400):
                d = A / np.sqrt(n); g = np.arange(-60, 61) * d
                b = (g[None, :] + 0.37 * d + 1j * (g[:, None] + 0.21 * d)).ravel(); b = b[np.abs(b) < 0.55]
                P = Zeros(b, c1=-1j * n, beta=0.3)
                mk = mean_curvature_over_phase(P, 1000 if n < 100 else 2000)
                N, K = show(f"lattice A={A}, n={n}, {np.sum(np.abs(b)<.5)} zeros in |z|<1/2", P, lines=800 if n < 100 else (1600 if n < 300 else 2400))
                print(f"      mean over beta: K = {mk:.2f},  K/N = {mk/N:.3f},  K per zero = {mk/np.sum(np.abs(b)<.5):.3f},  (4/pi) log(n d) = {4/np.pi*np.log(n*d):.3f}", flush=True)
