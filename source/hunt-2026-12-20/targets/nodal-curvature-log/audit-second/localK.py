"""Total curvature in the disc |z|<1 of the zero set of u = Re f, f' = F = prod (z - zeta_j), f(zstar) = 0 for a chosen
point zstar of the zero set.  Adaptive squares of size eta*rho, rho = 1/(|W| + sqrt S).
K = int_Z |d arg F| = int_Z |Im(W tau)| d ell with tau the unit tangent of Z.  Returns K, length, N = log(max_{D_8}|u| / max_{D_1}|u|).
"""
import numpy as np

class Loc:
    def __init__(s, zeta, zstar, phase=0.0, npan=None):
        s.z = np.asarray(zeta, complex)
        s.n = len(s.z)
        s.zstar, s.ph = zstar, np.exp(1j * phase)
        # polynomial antiderivative by local Gauss-Legendre: f(z) = int_{zstar}^{z} F, exact for deg F <= 2m-1
        m = s.n // 2 + 2
        x, w = np.polynomial.legendre.leggauss(m)
        s.gx, s.gw = (x + 1) / 2, w / 2
    def F(s, z):
        r = np.ones_like(z) * s.ph
        for q in s.z:
            r = r * (z - q)
        return r
    def u(s, z):
        d = z - s.zstar
        tot = np.zeros_like(z)
        for x, w in zip(s.gx, s.gw):
            tot = tot + w * s.F(s.zstar + x * d)
        return (tot * d).real
    def WS(s, z):
        W = np.zeros_like(z); S = np.zeros(z.shape)
        for q in s.z:
            a = 1 / (z - q)
            W += a; S += np.abs(a) ** 2
        return W, S
    def N(s):
        t = np.exp(2j * np.pi * np.arange(720) / 720)
        return np.log(np.abs(s.u(8 * t)).max() / np.abs(s.u(t)).max())

def totalK(L, eta=0.15, minsize=1e-10, R=1.0, maxcells=4_000_000):
    m = 16
    g = (np.arange(m) + 0.5) / m * 2 * R - R
    X, Y = np.meshgrid(g, g)
    z = (X + 1j * Y).ravel()
    h = R / m                      # half side
    K = Len = 0.0
    lost = 0
    ncell = 0
    while len(z):
        z = z[np.abs(z) < R + 1.5 * h]
        u, F = L.u(z), L.F(z)
        W, S = L.WS(z)
        rho = 1 / (np.abs(W) + np.sqrt(S))
        d = h * np.sqrt(2)
        small = d <= 0.25 * rho
        big = np.ones(len(z))
        for q in L.z:
            big *= np.abs(z - q) + d
        out = (small & (np.abs(u) > 1.75 * np.abs(F) * d)) | (np.abs(u) > d * big)
        fine = (d <= eta * rho) & ~out
        if h < minsize:
            lost += (~out).sum()
            break
        # contribution of the fine squares: line u + Re(F (w - z)) = 0 in the square of half side h
        zz, uu, FF, WW = z[fine], u[fine], F[fine], W[fine]
        ncell += len(zz)
        if len(zz):
            nx, ny = FF.real, -FF.imag           # grad u = conj(F)
            a = np.abs(FF)
            np.seterr(all='ignore')
            foot = -uu * np.conj(FF) / a ** 2     # nearest point of the line
            tau = 1j * np.conj(FF) / a
            with np.errstate(divide="ignore", invalid="ignore"):
                t1x, t2x = (-h - foot.real) / tau.real, (h - foot.real) / tau.real
                t1y, t2y = (-h - foot.imag) / tau.imag, (h - foot.imag) / tau.imag
            lox, hix = np.minimum(t1x, t2x), np.maximum(t1x, t2x)
            loy, hiy = np.minimum(t1y, t2y), np.maximum(t1y, t2y)
            lo, hi = np.fmax(lox, loy), np.fmin(hix, hiy)
            ln = np.where(np.isfinite(hi - lo), np.maximum(hi - lo, 0), 0)
            mid = zz + foot + tau * (lo + hi) / 2
            ins = np.abs(mid) < R
            ins &= ln > 0
            w = mid[ins]
            for _ in range(3):                    # Newton projection of the midpoint to Z, then the exact curvature there
                Fw = L.F(w)
                st = L.u(w) / Fw
                st = np.where(np.isfinite(st), st, 0)
                w = w - st * np.minimum(1, h / np.maximum(np.abs(st), 1e-300))
            Fw = L.F(w)
            Ww, _ = L.WS(w)
            K += np.nansum(ln[ins] * np.abs((Ww * 1j * np.conj(Fw) / np.abs(Fw)).imag))
            Len += ln[ins].sum()
        zs = z[~out & ~fine]
        if len(zs) * 4 > maxcells:
            return np.nan, np.nan, ncell, -1
        h /= 2
        z = np.concatenate([zs + h * (sx + 1j * sy) for sx in (-1, 1) for sy in (-1, 1)]) if len(zs) else zs
    return K, Len, ncell, lost

if __name__ == "__main__":
    import time
    # checks with known values: u = Re z^{m+1} + const
    for m, zst in [(1, 0.5), (2, 0.3), (5, 0.5), (9, 0.6)]:
        L = Loc(np.zeros(m), zst * np.exp(0.7j / (m + 1) + 0j))
        t = time.time()
        k = totalK(L, eta=0.1)
        # exact: branches of {Re(z^{m+1}) = c}, |z| < 1; on each branch arg z runs through 2*alpha0/(m+1), alpha0 = arccos|c|; |d arg F| = m |d arg z|
        c = (L.zstar ** (m + 1)).real
        exact = (m + 1) * m * 2 * np.arccos(min(1, abs(c))) / (m + 1)
        print(m, "K", k[0], "exact", exact, "len", k[1], "cells", k[2], "lost", k[3], "N", L.N(), "time", round(time.time() - t, 2))
