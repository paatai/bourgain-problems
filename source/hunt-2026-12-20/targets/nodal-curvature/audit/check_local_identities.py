"""Audit check (AI-generated): the identities of Section 4 of CONSTRUCTOR.md on solutions of Delta f + q f = 0 with a NON-constant potential q.

Independent of the constructor's scripts. f is built from the Goursat recursion 4 j k u_{jk} = -(q*u)_{j-1,k-1} in null coordinates (w,w'),
so f, f_0, all derivatives and the holomorphic extension are explicit power series.
Checked: (9) bound of the extension; Lemma 2; (11) with its sign; |k_0| = |d_T arg v| on Gamma; the similarity principle F = e^{-s} v holomorphic
with s from (13); zeros of F; (14): sup |R| on D_{5/8}; Lemma 9; all quantities divided by N.
"""
import numpy as np

rng = np.random.default_rng(11)
D = 90   # truncation degree in each null variable


def q_coeffs(eps):
    # q(x,y) = eps*(0.45 + 0.2 x - 0.15 y + 0.1 x y + 0.05 (x^2 - y^2)), written in w = x+iy, w' = x-iy
    X = {(1, 0): 0.5, (0, 1): 0.5}
    Y = {(1, 0): -0.5j, (0, 1): 0.5j}
    def mul(a, b):
        r = {}
        for k1, v1 in a.items():
            for k2, v2 in b.items():
                k = (k1[0] + k2[0], k1[1] + k2[1]); r[k] = r.get(k, 0) + v1 * v2
        return r
    def add(*ts):
        r = {}
        for c, t in ts:
            for k, v in t.items():
                r[k] = r.get(k, 0) + c * v
        return r
    XX, YY, XY = mul(X, X), mul(Y, Y), mul(X, Y)
    return add((0.45 * eps, {(0, 0): 1}), (0.2 * eps, X), (-0.15 * eps, Y), (0.1 * eps, XY), (0.05 * eps, XX), (-0.05 * eps, YY))


def goursat(g, q):
    """g[0] real; returns u_{jk}, 0<=j,k<=D, with u_{j0}=g_j, u_{0k}=conj g_k"""
    u = np.zeros((D + 1, D + 1), complex)
    n = min(len(g), D + 1)
    u[:n, 0] = g[:n]; u[0, :n] = np.conj(g[:n]); u[0, 0] = g[0].real
    for j in range(1, D + 1):
        for k in range(1, D + 1):
            t = 0
            for (a, b), c in q.items():
                if j - 1 - a >= 0 and k - 1 - b >= 0:
                    t += c * u[j - 1 - a, k - 1 - b]
            u[j, k] = -t / (4 * j * k)
    return u


def ev(u, w, wp):
    r = np.zeros(np.shape(w), complex)
    for j in range(u.shape[0] - 1, -1, -1):
        c = np.zeros(np.shape(w), complex)
        for k in range(u.shape[1] - 1, -1, -1):
            c = c * wp + u[j, k]
        r = r * w + c
    return r


def dw(u):
    r = np.zeros_like(u); r[:-1, :] = u[1:, :] * np.arange(1, u.shape[0])[:, None]; return r


def dwp(u):
    r = np.zeros_like(u); r[:, :-1] = u[:, 1:] * np.arange(1, u.shape[1])[None, :]; return r


def trim(u, tol=1e-18):
    m = np.abs(u).max(); jj, kk = np.nonzero(np.abs(u) > tol * m)
    return u[:jj.max() + 1, :kk.max() + 1]


class Sol:
    def __init__(self, g, eps):
        self.q = q_coeffs(eps)
        self.u = trim(goursat(np.asarray(g, complex), self.q)); self.u0 = trim(goursat(np.array([1.0 + 0j]), self.q))
        pad = lambda a: np.pad(a, ((0, 1), (0, 1)))
        U, U0 = pad(self.u), pad(self.u0)
        self.d = {'f': U, 'fz': dw(U), 'fb': dwp(U), 'fzz': dw(dw(U)), 'fzb': dw(dwp(U)), 'fbb': dwp(dwp(U))}
        self.d0 = {'f': U0, 'fz': dw(U0), 'fb': dwp(U0), 'fzz': dw(dw(U0)), 'fzb': dw(dwp(U0)), 'fbb': dwp(dwp(U0))}

    def qv(self, z):
        return sum(c * z ** a * np.conj(z) ** b for (a, b), c in self.q.items())

    def val(self, name, z, zero=False):
        return ev((self.d0 if zero else self.d)[name], z, np.conj(z))

    def fields(self, z):
        F = {k: self.val(k, z) for k in self.d}; G = {k: self.val(k, z, True) for k in self.d0}
        f, f0 = F['f'], G['f']
        a = G['fz'] / f0
        v = 2 * (F['fz'] / f0 - f * G['fz'] / f0 ** 2)
        vb = 2 * (F['fzb'] / f0 - F['fz'] * G['fb'] / f0 ** 2 - F['fb'] * G['fz'] / f0 ** 2 - f * G['fzb'] / f0 ** 2 + 2 * f * G['fz'] * G['fb'] / f0 ** 3)
        vz = 2 * (F['fzz'] / f0 - 2 * F['fz'] * G['fz'] / f0 ** 2 - f * G['fzz'] / f0 ** 2 + 2 * f * G['fz'] ** 2 / f0 ** 3)
        return F, G, a, v, vz, vb


def similarity(sol, R=15 / 16, nr=1500, nt=1024):
    """s on a polar grid from the Fourier form of the Cauchy transform; returns r, theta, s, v, F, h"""
    r = (np.arange(nr) + 0.5) * R / nr; th = 2 * np.pi * np.arange(nt) / nt
    Z = r[:, None] * np.exp(1j * th)[None, :]
    a = np.zeros(Z.shape, complex); v = np.zeros(Z.shape, complex)
    for i in range(0, nr, 100):
        _, _, a[i:i + 100], v[i:i + 100], _, _ = sol.fields(Z[i:i + 100])
    ok = np.abs(v) > 1e-17 * np.abs(v).max()
    h = np.where(ok, -(np.conj(a) + a * np.conj(v) / np.where(ok, v, 1)), 0)   # below rounding level v is noise; there |a| is small as well
    H = np.fft.fft(h, axis=1) / nt     # H[:,m] = h_m(r)
    dr = R / nr
    S = np.zeros(Z.shape, complex)
    lr = np.log(r)
    M = nt // 2 - 2
    for k in range(M):
        hm = H[:, (-k) % nt]; hp = H[:, (k + 1) % nt]
        # inner: r^{-k-1} int_0^r rho^{k+1} h_{-k} d rho  (midpoint rule, half cell at the end), scaled to avoid overflow
        inn = np.zeros(nr, complex); acc = 0j
        rat = np.exp((k + 1) * (lr[:-1] - lr[1:]))
        c = hm * dr
        inn[0] = 0.5 * c[0]; acc = c[0]
        for i in range(1, nr):
            acc = acc * rat[i - 1]
            inn[i] = acc + 0.5 * c[i]
            acc = acc + c[i]
        out = np.zeros(nr, complex); acc = 0j
        c2 = hp * dr
        rat2 = np.exp(k * (lr[:-1] - lr[1:]))
        for i in range(nr - 1, -1, -1):
            out[i] = acc + 0.5 * c2[i]
            acc = acc + c2[i]
            if i > 0:
                acc = acc * rat2[i - 1]
        S += 2 * (inn[:, None] * np.exp(-1j * (k + 1) * th)[None, :] - out[:, None] * np.exp(1j * k * th)[None, :])
    return r, th, S, v, np.exp(-S) * v, h, a


def crossings(fun, lo, hi, y, vertical, npts=2500):
    """zeros of the real function fun on the lines Im z = y (or Re z = y), refined by bisection"""
    t = np.linspace(lo, hi, npts)
    Z = (y[:, None] + 1j * t[None, :]) if vertical else (t[None, :] + 1j * y[:, None])
    V = np.zeros(Z.shape)
    for i in range(0, len(y), 50):
        V[i:i + 50] = fun(Z[i:i + 50])
    I, J = np.nonzero(np.sign(V[:, :-1]) * np.sign(V[:, 1:]) < 0)
    a, b = t[J].copy(), t[J + 1].copy(); fa = V[I, J]
    mk = (lambda s: y[I] + 1j * s) if vertical else (lambda s: s + 1j * y[I])
    for _ in range(45):
        c = 0.5 * (a + b); fc = fun(mk(c)); left = np.sign(fc) == np.sign(fa)
        a = np.where(left, c, a); b = np.where(left, b, c)
    return mk(0.5 * (a + b))


def run(name, g, eps, lines=400):
    sol = Sol(g, eps)
    th = np.exp(2j * np.pi * np.arange(4096) / 4096)
    f = lambda z: sol.val('f', z).real
    M0 = np.abs(f(th)).max(); M4 = max(np.abs(f(r * th)).max() for r in (0.25, 0.2, 0.1, 0.0))
    N = 1 + np.log(M0 / M4)
    # PDE and (11)
    z = 0.93 * np.sqrt(rng.uniform(size=400)) * np.exp(2j * np.pi * rng.uniform(size=400))
    F, G, a, v, vz, vb = sol.fields(z)
    e1 = np.abs(4 * F['fzb'] + sol.qv(z) * F['f']).max() / np.abs(F['f']).max()
    e2 = np.abs(vb + np.conj(a) * v + a * np.conj(v)).max() / np.abs(v).max()
    e2wrong = np.abs(vb - np.conj(a) * v - a * np.conj(v)).max() / np.abs(v).max()
    # (9): sup |f_C| (1-m)^{1/2} / M0 on random points of the bidisc
    m = 0.999 * rng.uniform(size=4000) ** 0.3; ang = np.exp(2j * np.pi * rng.uniform(size=(2, 4000)))
    fac = rng.uniform(size=4000) ** 0.5; sw = rng.uniform(size=4000) < 0.5
    w = np.where(sw, m, m * fac) * ang[0]; wp = np.where(sw, m * fac, m) * ang[1]
    ext = (np.abs(ev(sol.d['f'], w, wp)) * np.sqrt(1 - m)).max() / M0
    # Gamma by line crossings
    h = 1.0 / lines; off = -0.5 + h * (np.arange(lines) + rng.uniform())
    K = L = Kv = Gs = 0.0; err = 0.0
    r, tt, S, V, FF, hh, aa = similarity(sol)
    # holomorphy of F: Fourier coefficients on circles
    Fh = np.fft.fft(FF, axis=1) / FF.shape[1]
    neg = np.abs(Fh[:, -200:]).max() / np.abs(Fh).max()
    i1, i2 = int(0.5 * len(r)), int(0.95 * len(r))
    mm = np.arange(0, 40); keep = np.abs(Fh[i2, mm]) > 1e-6 * np.abs(Fh[i2]).max()
    cons = np.abs(Fh[i1, mm] / r[i1] ** mm - Fh[i2, mm] / r[i2] ** mm)[keep] * r[i2] ** mm[keep]
    cons = cons.max() / np.abs(Fh[i2]).max()
    Vh = np.fft.fft(V, axis=1) / V.shape[1]; negv = np.abs(Vh[:, -200:]).max() / np.abs(Vh).max()
    # zeros of F from Taylor coefficients on the circle r[i2]
    c = Fh[i2, :200] / r[i2] ** np.arange(200); kk = np.nonzero(np.abs(Fh[i2, :200]) > 1e-9 * np.abs(Fh[i2]).max())[0].max()
    rt = np.roots(c[:kk + 1][::-1]) if kk > 0 else np.array([])
    b = rt[np.abs(rt) <= 0.75]
    zz = 0.625 * np.sqrt(rng.uniform(size=5000)) * np.exp(2j * np.pi * rng.uniform(size=5000))
    P = np.polyval(c[:kk + 1][::-1], zz); dP = np.polyval(np.polyder(c[:kk + 1][::-1]), zz)
    Rsup = np.abs(dP / P - (1 / (zz[:, None] - b[None, :])).sum(1)).max() if len(b) else np.abs(dP / P).max()
    for vert in (False, True):
        p = crossings(f, -0.5, 0.5, off, vert); p = p[np.abs(p) < 0.5]
        if len(p) == 0:
            continue
        F1, G1, a1, v1, vz1, vb1 = sol.fields(p)
        fx = 2 * F1['fz'].real; fy = -2 * F1['fz'].imag
        fxx = (F1['fzz'] + 2 * F1['fzb'] + F1['fbb']).real; fyy = (2 * F1['fzb'] - F1['fzz'] - F1['fbb']).real; fxy = (1j * (F1['fzz'] - F1['fbb'])).real
        n = np.hypot(fx, fy); k0 = np.abs(fxx * fy ** 2 - 2 * fxy * fx * fy + fyy * fx ** 2) / n ** 3
        T = 1j * (fx + 1j * fy) / n
        kv = np.abs(((vz1 * T + vb1 * np.conj(T)) / v1).imag)
        err = max(err, np.abs(k0 - kv).max() / (1 + k0.max()))
        wgt = np.abs(fy / n) if vert else np.abs(fx / n)
        # |grad s| from s = log v - log F: d_z s = v_z/v - F'/F, d_zbar s = h
        Fp = np.polyval(np.polyder(c[:kk + 1][::-1]), p) / np.polyval(c[:kk + 1][::-1], p)
        gs = np.abs(vz1 / v1 - Fp) + np.abs(vb1 / v1)
        K += h * (k0 * wgt).sum(); L += h * wgt.sum(); Gs += h * (gs * wgt).sum()
    print(f"{name:34s} eps={eps:5.2f} N={N:6.2f} | PDE {e1:.0e} (11) {e2:.0e} [wrong sign {e2wrong:.1e}] |k0|-|d_T arg v| {err:.0e} | ext/M0 {ext:5.2f} (<=12)"
          f" | sup|s| {np.abs(S).max():.3f} (<=2) neg.freq F {neg:.0e} (v: {negv:.0e}) cons {cons:.0e} | m={len(b)} m/N={len(b)/N:.2f} supR/N={Rsup/N:.2f} |"
          f" H1/N={L/N:.3f} K={K:7.2f} K/N^2={K/N**2:.3f} int|grad s|/N={Gs/N:.4f}", flush=True)


if __name__ == "__main__":
    for eps in (0.01, 1.0):
        g = np.zeros(13, complex); g[12] = 1; g[0] = 2 * 0.45 ** 12
        run("w^12 + small constant", g, eps)
        k = np.arange(16); g = (rng.normal(size=16) + 1j * rng.normal(size=16)) * 2.0 ** (k - 15.0); g[0] = g[0].real
        run("random, 16 coefficients, rate 2", g, eps)
        k = np.arange(31); g = (rng.normal(size=31) + 1j * rng.normal(size=31)) * 3.0 ** (k - 30.0); g[0] = g[0].real
        run("random, 31 coefficients, rate 3", g, eps)
        from math import factorial
        g = np.array([8.0 ** j / factorial(j) for j in range(40)], complex); g[0] = 1.3
        run("exp(8w)-type", g, eps)
