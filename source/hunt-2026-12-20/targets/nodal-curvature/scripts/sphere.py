"""Round sphere: K_phi = int_{Z\\Sing} |k_g| ds_g and the growth N(x) for spherical harmonics of degree l, E = l(l+1). Evidence only.

Y(theta,phi) = sum_m (a_m cos m phi + b_m sin m phi) Pbar_l^m(cos theta), Pbar normalised; downward recursion in m.
K_phi is the length of the dual curve nu(Z) in S^2, nu = tangential gradient/|.| (see contour_tv.py).
"""
import sys, time
import numpy as np
from math import lgamma, pi
from contour_tv import zero_set_tv

rng = np.random.default_rng(20261223)


class Y:
    def __init__(self, l, a, b):
        self.l = l; self.a = np.asarray(a, float); self.b = np.asarray(b, float)
        self.b[0] = 0.0

    def legendre(self, th):
        """array (l+2, npts): Pbar_l^m(cos th), m = 0..l+1, without Condon-Shortley phase, int over the sphere of (Pbar cos m phi)^2 ~ const"""
        l = self.l
        P = np.zeros((l + 2, len(th)))
        ls = np.log(np.sin(th))
        c = 0.5 * (np.log(2 * l + 1) + lgamma(2 * l + 1) - 2 * l * np.log(2) - 2 * lgamma(l + 1))
        P[l] = np.exp(c + l * ls)
        cot = np.cos(th) / np.sin(th)
        for m in range(l, 0, -1):
            P[m - 1] = (2 * m * cot * P[m] - np.sqrt((l - m) * (l + m + 1.0)) * P[m + 1]) / np.sqrt((l + m) * (l - m + 1.0))
        return P

    def __call__(self, th, ph):
        P = self.legendre(th)
        s = np.zeros_like(th)
        for m in range(self.l + 1):
            if self.a[m] != 0 or self.b[m] != 0:
                s += P[m] * (self.a[m] * np.cos(m * ph) + self.b[m] * np.sin(m * ph))
        return s

    def normal(self, th, ph):
        l = self.l
        P = self.legendre(th)
        yt = np.zeros_like(th); yp = np.zeros_like(th)
        st, ct = np.sin(th), np.cos(th)
        for m in range(l + 1):
            if self.a[m] == 0 and self.b[m] == 0:
                continue
            c, s = np.cos(m * ph), np.sin(m * ph)
            up = np.sqrt((l - m) * (l + m + 1.0)) * P[m + 1]
            dP = -up if m == 0 else 0.5 * (np.sqrt((l + m) * (l - m + 1.0)) * P[m - 1] - up)
            yt += dP * (self.a[m] * c + self.b[m] * s)
            yp += P[m] * m * (-self.a[m] * s + self.b[m] * c) / st
        n = np.hypot(yt, yp)
        yt /= n; yp /= n
        cp, sp = np.cos(ph), np.sin(ph)
        return np.stack([yt * ct * cp - yp * sp, yt * ct * sp + yp * cp, -yt * st], 1)


def xyz(P):
    th, ph = P[:, 0], P[:, 1]
    return np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], 1)


def mlen(P, Q):
    return np.linalg.norm(xyz(P) - xyz(Q), axis=1)


def growth(y, eps, npts, rng):
    E = y.l * (y.l + 1); r = eps / np.sqrt(E)
    v = rng.normal(size=(npts, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    e = np.cross(v, np.where(np.abs(v[:, :1]) < 0.7, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]])))
    e /= np.linalg.norm(e, axis=1)[:, None]
    f = np.cross(v, e)
    def ev(p):
        th = np.arctan2(np.hypot(p[:, 0], p[:, 1]), p[:, 2]); ph = np.arctan2(p[:, 1], p[:, 0])
        return np.abs(y(np.clip(th, 1e-12, pi - 1e-12), ph))
    def sup(rad):
        m = ev(v)
        for g in (1.0, 0.6):
            for t in 2 * pi * np.arange(32) / 32:
                m = np.maximum(m, ev(np.cos(g * rad) * v + np.sin(g * rad) * (np.cos(t) * e + np.sin(t) * f)))
        return m
    return 1 + np.log(sup(r) / sup(r / 8))


def run(name, y, eps=1.0, npts=20000, per=14):
    t0 = time.time()
    l = y.l; E = l * (l + 1)
    res = []
    for mult in (1, 2):
        nt = max(300, per * l * mult); nph = 2 * nt
        d = 1e-5
        o = 0.12345 * 2 * pi / nph
        ths = d + (pi - 2 * d) / nt * np.arange(nt + 1); phs = o + 2 * pi / nph * np.arange(nph + 1)
        m = np.arange(l + 1)[:, None]
        Cm = y.a[:, None] * np.cos(m * phs) + y.b[:, None] * np.sin(m * phs)
        def gv(i0, i1):
            return y.legendre(ths[i0:i1 + 1])[:l + 1].T @ Cm
        res.append(zero_set_tv(y, y.normal, d, pi - d, o, o + 2 * pi, nt, nph, metric_len=mlen, gridvals=gv, maxdepth=4))
    N = growth(y, eps, npts, rng)
    A = 4 * pi
    I1 = A * N.mean(); I2 = A * (N ** 2).mean()
    K1, K2 = res[0][0], res[1][0]
    print(f"{name:34s} l={l:3d} K={K1:9.2f} {K2:9.2f}  K/E={K2/E:6.3f} len/sqrtE={res[1][1]/np.sqrt(E):6.3f} intN={I1:6.2f} intN2={I2:7.2f} maxN={N.max():6.2f} K/(E intN2)={K2/(E*I2):8.5f} amb={res[1][2]} t={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    print("round sphere, E = l(l+1), r = 1/sqrt(E); K on two meshes (second = finer)")
    for l in (4, 8, 12, 16, 24, 32):
        for rep in range(2):
            run("random", Y(l, rng.normal(size=l + 1), rng.normal(size=l + 1)))
    for l in (8, 16, 32, 64):
        a = np.zeros(l + 1); a[l] = 1
        run("Re(x+iy)^l", Y(l, a, np.zeros(l + 1)))
    for l in (8, 16, 32):
        a = np.zeros(l + 1); a[0] = 1
        run("zonal P_l", Y(l, a, np.zeros(l + 1)))
    for l in (8, 16, 32):
        a = 1e-3 * rng.normal(size=l + 1); b = 1e-3 * rng.normal(size=l + 1); a[l] = 1
        run("Re(x+iy)^l + 1e-3 random", Y(l, a, b))
