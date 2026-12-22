"""Audit (AI-generated): global checks that do not use the constructor's code.

Sphere: Mercator coordinates (phi, t), metric sech(t)^2 (d phi^2 + d t^2), sigma = log sech t.  K_phi is computed as int |k_0 - d_nu sigma| ds
(formula (20) of CONSTRUCTOR.md); the version with the wrong sign, int |k_0 + d_nu sigma| ds, is printed as a control.
Exact values: zonal 2 pi sum |x_j|; Re (x+iy)^l: 0; Gaussian mean sqrt(2) sqrt(E(E-2)).
Flat torus (2 pi)^2: K = int |k_0| ds; Gaussian mean sqrt(2) pi E (1 + O(1/E)) if the 4th Fourier coefficient of the lattice points vanishes.
Quadrature: h * sum over crossings with the lines of a square grid (see local_examples.py), second derivatives exact.
"""
import sys
import numpy as np
from numpy.polynomial import legendre as Leg

rng = np.random.default_rng(77)


def norm_leg(l, x):
    """normalised associated Legendre functions Pbar_l^m(x), m = 0..l, and Pbar_{l+1}^m-free derivative (1-x^2) d/dx Pbar_l^m; shapes (l+1, len(x))"""
    x = np.asarray(x); s = np.sqrt(1 - x * x)
    P = np.zeros((l + 1, len(x))); Pm1 = np.zeros((l + 1, len(x)))
    pmm = np.full(len(x), np.sqrt(0.5))
    for m in range(l + 1):
        if m > 0:
            pmm = pmm * s * np.sqrt((2 * m + 1) / (2 * m))
        a, b = np.zeros(len(x)), pmm
        for n in range(m + 1, l + 1):
            A = np.sqrt((4 * n * n - 1) / (n * n - m * m)); B = np.sqrt((2 * n + 1) * ((n - 1) ** 2 - m * m) / ((2 * n - 3) * (n * n - m * m))) if n > 1 else 0.0
            a, b = b, A * x * b - B * a
        P[m] = b; Pm1[m] = a if l > m else 0
    # (1-x^2) P_l^m' = -l x P_l^m + (l+m) P_{l-1}^m   ->  normalised: factor sqrt((2l+1)(l^2-m^2)/(2l-1))
    m = np.arange(l + 1)[:, None]
    D = -l * x * P + np.sqrt((2 * l + 1) * (l * l - m * m) / (2 * l - 1)) * Pm1
    return P, D


def sphere(l, a, b, per=24, T=None):
    """f = sum_m Pbar_l^m(tanh t) (a_m cos m phi + b_m sin m phi)"""
    T = T or np.log(4 * l) + 3.0
    h = 1.0 / (per * l)
    nphi = int(np.ceil(2 * np.pi / h)); hp = 2 * np.pi / nphi; nt = int(np.ceil(2 * T / hp)); ht = 2 * T / nt
    ph = (np.arange(nphi) + 0.5) * hp; t = -T + (np.arange(nt) + 0.5) * ht
    m = np.arange(l + 1)
    P, D = norm_leg(l, np.tanh(t))
    C = np.cos(np.outer(m, ph)); S = np.sin(np.outer(m, ph))
    F = P.T @ (a[:, None] * C + b[:, None] * S)          # (nt, nphi)

    def full(tt, pp):
        P, D = norm_leg(l, np.tanh(tt)); c = np.cos(m[:, None] * pp); s = np.sin(m[:, None] * pp)
        U = a[:, None] * c + b[:, None] * s; V = m[:, None] * (-a[:, None] * s + b[:, None] * c); q = l * (l + 1) / np.cosh(tt) ** 2
        f = (P * U).sum(0); fp = (P * V).sum(0); ft = (D * U).sum(0)
        fpp = -(m[:, None] ** 2 * P * U).sum(0); fpt = (D * V).sum(0); ftt = -fpp - q * f
        return f, fp, ft, fpp, fpt, ftt
    K = Kw = Len = 0.0
    for direction in ('row', 'col'):
        if direction == 'row':
            G = np.concatenate([F, F[:, :1]], axis=1); I, J = np.nonzero(np.sign(G[:, :-1]) * np.sign(G[:, 1:]) < 0)
            u = ph[J] + hp * G[I, J] / (G[I, J] - G[I, J + 1]); tt = t[I]; pp = u; lo, hi = ph[J], ph[J] + hp
        else:
            I, J = np.nonzero(np.sign(F[:-1]) * np.sign(F[1:]) < 0)
            tt = t[I] + ht * F[I, J] / (F[I, J] - F[I + 1, J]); pp = ph[J]; lo, hi = t[I], t[I] + ht
        for _ in range(4):
            f, fp, ft, *_ = full(tt, pp)
            if direction == 'row':
                pp = np.clip(pp - f / np.where(fp == 0, 1e-300, fp), lo, hi)
            else:
                tt = np.clip(tt - f / np.where(ft == 0, 1e-300, ft), lo, hi)
        f, fp, ft, fpp, fpt, ftt = full(tt, pp)
        g = np.hypot(fp, ft); Tp, Tt = -ft / g, fp / g
        k0 = -(fpp * Tp ** 2 + 2 * fpt * Tp * Tt + ftt * Tt ** 2) / g          # <D_T T, nu>, nu = grad f/|grad f|
        ds = -np.tanh(tt) * ft / g                                             # d_nu sigma
        w = (hp if direction == 'col' else ht) * (np.abs(fp / g) if direction == 'row' else np.abs(ft / g))
        K += (np.abs(k0 - ds) * w).sum(); Kw += (np.abs(k0 + ds) * w).sum(); Len += (w / np.cosh(tt)).sum()
    return K, Kw, Len


def torus(E, per=30):
    n = int(np.sqrt(E)) + 1
    xi = [(p, q) for p in range(-n, n + 1) for q in range(-n, n + 1) if p * p + q * q == E and (p > 0 or (p == 0 and q > 0))]
    xi = np.array(xi, float); a = rng.normal(size=len(xi)); b = rng.normal(size=len(xi))
    M = int(np.ceil(2 * np.pi * per * np.sqrt(E))); h = 2 * np.pi / M; g = (np.arange(M) + 0.5) * h
    F = np.zeros((M, M))
    for (p, q), c, d in zip(xi, a, b):
        F += np.real((c - 1j * d) * np.exp(1j * q * g)[:, None] * np.exp(1j * p * g)[None, :])

    def full(x, y):
        th = np.outer(xi[:, 0], x) + np.outer(xi[:, 1], y); u = a[:, None] * np.cos(th) + b[:, None] * np.sin(th); v = -a[:, None] * np.sin(th) + b[:, None] * np.cos(th)
        p, q = xi[:, 0][:, None], xi[:, 1][:, None]
        return u.sum(0), (p * v).sum(0), (q * v).sum(0), -(p * p * u).sum(0), -(p * q * u).sum(0), -(q * q * u).sum(0)
    K = 0.0
    for row in (True, False):
        G = np.concatenate([F, F[:, :1]], 1) if row else np.concatenate([F, F[:1]], 0)
        if row:
            I, J = np.nonzero(G[:, :-1] * G[:, 1:] < 0); x = g[J] + h * G[I, J] / (G[I, J] - G[I, J + 1]); y = g[I]; lo = g[J]
        else:
            I, J = np.nonzero(G[:-1] * G[1:] < 0); y = g[I] + h * G[I, J] / (G[I, J] - G[I + 1, J]); x = g[J]; lo = g[I]
        for _ in range(4):
            f, fx, fy, *_ = full(x, y)
            if row:
                x = np.clip(x - f / np.where(fx == 0, 1e-300, fx), lo, lo + h)
            else:
                y = np.clip(y - f / np.where(fy == 0, 1e-300, fy), lo, lo + h)
        f, fx, fy, fxx, fxy, fyy = full(x, y); n2 = np.hypot(fx, fy)
        k = np.abs(fxx * fy ** 2 - 2 * fxy * fx * fy + fyy * fx ** 2) / n2 ** 3
        K += h * (k * np.abs((fx if row else fy) / n2)).sum()
    ang = 2 * np.arctan2(xi[:, 1], xi[:, 0]) * 2
    return K, np.cos(ang).mean()


if __name__ == "__main__":
    # test of the Legendre functions
    x = np.linspace(-0.9, 0.9, 7); P, D = norm_leg(5, x)
    c5 = np.zeros(6); c5[5] = 1
    print("Legendre test:", np.abs(P[0] - np.sqrt(11 / 2) * Leg.legval(x, c5)).max(), np.abs(D[0] - np.sqrt(11 / 2) * (1 - x * x) * Leg.legval(x, Leg.legder(c5))).max())
    for l in (4, 8, 16):
        a = np.zeros(l + 1); a[0] = 1; b = 0 * a
        c = np.zeros(l + 1); c[l] = 1; ex = 2 * np.pi * np.abs(Leg.legroots(c)).sum()
        K, Kw, L = sphere(l, a, b); print(f"sphere zonal l={l}: K = {K:.3f}, exact {ex:.3f}; wrong sign gives {Kw:.3f}")
    for l in (4, 8, 16):
        a = np.zeros(l + 1); a[l] = 1; K, Kw, L = sphere(l, a, 0 * a); print(f"sphere Re(x+iy)^{l}: K = {K:.2e} (exact 0); wrong sign gives {Kw:.2e}; length {L:.3f}, exact {2*np.pi*l:.3f}")
    for l in (8, 16, 32):
        a = np.zeros(l + 1); a[0] = 1; a[l] = 1; K, Kw, L = sphere(l, a, 0 * a); print(f"sphere P_l + sectoral, l={l}: K = {K:.2f}, K/E = {K/(l*(l+1)):.3f}; wrong sign {Kw:.2f}")
    for l, ns in ((3, 60), (6, 40), (10, 30), (16, 12), (32, 3)):
        E = l * (l + 1); v = []; vw = []; le = []
        for _ in range(ns):
            a = rng.normal(size=l + 1); b = rng.normal(size=l + 1); a[0] *= 1 / np.sqrt(2)
            K, Kw, L = sphere(l, a * np.sqrt(2), b * np.sqrt(2)); v.append(K); vw.append(Kw); le.append(L)
        v = np.array(v); print(f"sphere random l={l} ({ns} samples): mean K = {v.mean():.2f} +- {v.std()/np.sqrt(ns):.2f}, exact mean {np.sqrt(2*E*(E-2)):.2f}; wrong sign {np.mean(vw):.2f}; "
                               f"mean length {np.mean(le):.2f}, exact {np.sqrt(2*E)*np.pi:.2f}; max K/E = {v.max()/E:.3f}", flush=True)
    for E in (5, 25, 65, 325):
        r = [torus(E) for _ in range(12 if E < 100 else 5)]; v = np.array([q[0] for q in r]); mu = r[0][1]
        th = np.linspace(0, np.pi, 20001)[:-1]; ex = np.sqrt(2) * E * np.pi * np.mean(np.sqrt(np.maximum(1 + mu * np.cos(4 * th), 0)))
        print(f"torus E={E}: mean K = {v.mean():.2f} +- {v.std()/np.sqrt(len(v)):.2f}, Gaussian mean {ex:.2f} (mu(4) = {mu:.3f}), max K/E = {v.max()/E:.3f}, bound 8 pi = {8*np.pi:.2f}", flush=True)
