#!/usr/bin/env python3
"""P257, second audit. Test 1: the pointwise inequalities of Sections 3 and 4, on random and on adversarial data.

W = sum 1/(z-zeta_j) + h with h linear or quadratic, normalised such that |h|+|h'| <= H on D_{3/2}.
Clusters of points on many scales (also multiple points), z near the points, near zeros of W, or random.
Checked: (3.6) |W|<=A, |W'|<=S<=A^2; (3.10) pointwise bound of Q; Lemma 10 (a), (b); (3.14) good/bad;
Lemma 11 (a) gradient of rho (finite differences), (c); the constants 10 sqrt S and 16/rho of Section 4.3.
Every ratio must be <= 1. The largest ratio and the place are printed.
"""
import numpy as np

rng = np.random.default_rng(20261222)
delta = 0.01
worst = {}

def rec(name, ratio, info):
    if name not in worst or ratio > worst[name][0]:
        worst[name] = (ratio, info)

def lam(x):
    return np.where(x <= 1, x, 2 - 1 / np.maximum(x, 1e-300))

def lamp_t(x):
    return np.minimum(x, 1 / np.maximum(x, 1e-300))

class Conf:
    def __init__(s, zeta, h, H):
        s.zeta, s.h, s.H = zeta, h, H
        s.D = np.abs(zeta[:, None] - zeta[None, :])
    def q(s, z):
        a = 1 / (z - s.zeta)
        m = np.abs(a)
        h = s.h[0] + s.h[1] * z + s.h[2] * z * z
        hp = s.h[1] + 2 * s.h[2] * z
        W = a.sum() + h
        Wp = -(a * a).sum() + hp
        A = m.sum() + s.H
        S = (m * m).sum() + s.H
        T = (s.D * np.outer(m * m, m * m)).sum()
        Q = (T + s.H * S) / A + s.H
        return a, W, Wp, A, S, T, Q
    def rho(s, z):
        a, W, Wp, A, S, T, Q = s.q(z)
        return 1 / (abs(W) + np.sqrt(S))

def make():
    kind = rng.integers(0, 6)
    n = int(rng.choice([1, 2, 3, 4, 6, 10, 20, 40]))
    if kind == 0:
        zeta = 2 * np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    elif kind == 1:
        c = 0.7 * np.exp(2j * np.pi * rng.random())
        zeta = c + 10 ** rng.uniform(-6, -0.3) * (rng.normal(size=n) + 1j * rng.normal(size=n))
    elif kind == 2:
        zeta = np.array([10 ** rng.uniform(-5, 0) * np.exp(2j * np.pi * rng.random()) for _ in range(n)])
    elif kind == 3:
        zeta = np.repeat(np.array([0.3, -0.2 + 0.1j]), [(n + 1) // 2, n - (n + 1) // 2])
    elif kind == 4:
        q = rng.choice([1e-3, 1e-1])
        zeta = q * np.exp(2j * np.pi * np.arange(n) / n)
    else:
        zeta = np.concatenate([1e-4 * (rng.normal(size=(n + 1) // 2) + 0j), 0.5 + 0.3 * (rng.normal(size=n // 2) + 1j * rng.normal(size=n // 2))])
    zeta = zeta * np.minimum(1, 1.999 / np.maximum(np.abs(zeta), 1e-300))
    H = max(1, n) * float(rng.choice([1, 1, 3, 30]))
    h = (rng.normal(size=3) + 1j * rng.normal(size=3)) * rng.choice([0, 1])
    sup = abs(h[0]) + 1.5 * abs(h[1]) + 2.25 * abs(h[2]) + abs(h[1]) + 3 * abs(h[2])
    if sup > 0:
        h = h * H / sup * rng.choice([1, 0.1])
    return Conf(zeta, h, H)

good = bad = tested = 0
for it in range(6000):
    c = make()
    pts = []
    for _ in range(6):
        pts.append(1.49 * np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random()))
        k = rng.integers(len(c.zeta))
        pts.append(c.zeta[k] + 10 ** rng.uniform(-7, -0.2) * np.exp(2j * np.pi * rng.random()))
    # Newton steps to zeros of W
    for z0 in list(pts[:4]):
        z = z0
        for _ in range(30):
            a, W, Wp, *_ = c.q(z)
            if Wp == 0:
                break
            dz = -W / Wp
            z = z + dz * min(1, 0.1 / max(abs(dz), 1e-300))
            if abs(z) > 1.5:
                break
        if abs(z) < 1.49:
            pts.append(z)
            pts.append(z + 10 ** rng.uniform(-6, -1) * np.exp(2j * np.pi * rng.random()))
    for z in pts:
        if abs(z) >= 1.5 or np.min(np.abs(z - c.zeta)) < 1e-9:
            continue
        a, W, Wp, A, S, T, Q = c.q(z)
        tested += 1
        info = (len(c.zeta), c.H, complex(z))
        rec("|W|/A", abs(W) / A, info)
        rec("|W'|/S", abs(Wp) / S, info)
        rec("S/A^2", S / A ** 2, info)
        t = 1 / np.abs(a)
        rhs = 2 * c.H
        for j in range(len(t)):
            d = c.D[j]
            x = np.where(d > 0, t[j] / np.where(d > 0, d, 1), np.inf)
            L = np.where(d > 0, lam(np.where(d > 0, x, 1)), 2).sum() + c.H * t[j]
            Lp = np.where(d > 0, lamp_t(np.where(d > 0, x, 1)), 0).sum() / t[j] + c.H
            rhs += 32 / t[j] * Lp / L
        rec("pointwise bound of Q", Q / rhs, info)
        if Q < delta * S:
            rec("Lemma 10(a) 0.93A/|W|", 0.93 * A / abs(W), info)
            rec("Lemma 10(a) .75S/|W|^2", 0.75 * S / abs(W) ** 2, info)
            Yp = -Wp / W ** 2
            rec("Lemma 10(a) |arg Y'|/(pi/2)", abs(np.angle(Yp)) / (np.pi / 2), info)
        if W != 0:
            Yp = -Wp / W ** 2
            rec("Lemma 10(b)", abs(W) ** 2 * abs(Yp.imag) / (100 * Q), info)
            isbad = Q >= delta * S and abs(W) ** 2 <= 2 * S
            if isbad:
                bad += 1
                rec("bad: S/(100Q)", S / (100 * Q), info)
            else:
                good += 1
                rec("good: .75S/|W|^2", 0.75 * S / abs(W) ** 2, info)
                rec("good: .5/(1+Re Y')", 0.5 / (1 + Yp.real) if 1 + Yp.real > 0 else np.inf, info)
        r = c.rho(z)
        eps = 1e-4 * r
        g = max(abs(c.rho(z + eps * np.exp(1j * th)) - r) / eps for th in np.arange(0, 2 * np.pi, 0.5))
        rec("Lemma 11(a) |grad rho|/2", g / 2, info)
        zp = z + 0.25 * r * np.exp(2j * np.pi * rng.random())
        if abs(z) < 1.25:
            Qp = c.q(zp)[-1]
            rec("Lemma 11(c) .25Q(z)/Q(z')", 0.25 * Q / Qp, info)
        x = abs(W) ** 2 / S
        if 0.25 <= x <= 0.5:
            gr = 4 * (2 * abs(W) * abs(Wp) / S + abs(W) ** 2 * 2 * (np.abs(a) ** 3).sum() / S ** 2)
            rec("grad chi/(10 sqrt S)", gr / (10 * np.sqrt(S)), info)
print("points tested:", tested, " good:", good, " bad:", bad)
for k, (r, i) in worst.items():
    print(f"{k:32s} max ratio {r:.4f}   n={i[0]} H={i[1]} z={i[2]:.4g}", "" if r <= 1 + 1e-6 else "   <-- VIOLATION")
print("5.5|W| + 5 pi sqrt(S) <= 16(|W|+sqrt S):", 5.5 <= 16 and 5 * np.pi <= 16)
