#!/usr/bin/env python3
"""Numbers for my second proof of Theorem F (AUDIT.md, 4.8), one thread.

w_k = prod_{l<=k} (1 + eps cos(theta_l)), theta_l independent and uniform (the limit N -> infinity of cos(N^l x)).
A block has m0 = eps^-2 factors, k_a = a m0.  Set A_a = {w_{k_a} >= delta max_{b<=a} w_{k_b}}.
Printed: the constant m_{1/2}^{m0} (claim <= exp(-1/16)), m_{p'}^{m0} for p' = 2 and 4, the Lebesgue measure of A_a (must decay geometrically),
and the mass of A_a for the measure w dx (must stay above 1/2 for small delta).  The w-mass is computed by sampling theta from the
density (1 + eps cos theta)/(2 pi).
"""
import numpy as np

rng = np.random.default_rng(1)


def moments(eps):
    t = (np.arange(4096) + 0.5) * 2 * np.pi / 4096
    f = 1 + eps * np.cos(t)
    m0 = round(eps ** -2)
    return m0, np.mean(np.sqrt(f)) ** m0, np.mean(f ** 2) ** m0, np.mean(f ** 4) ** m0


def tilted(eps, shape):
    th = rng.uniform(0, 2 * np.pi, shape)
    flip = rng.uniform(0, 1, shape) > (1 + eps * np.cos(th)) / (1 + eps)
    while flip.any():
        n = int(flip.sum())
        new = rng.uniform(0, 2 * np.pi, n)
        ok = rng.uniform(0, 1, n) <= (1 + eps * np.cos(new)) / (1 + eps)
        idx = np.flatnonzero(flip.ravel())
        th.ravel()[idx[ok]] = new[ok]
        flip.ravel()[idx[ok]] = False
    return th


def sets(eps, A, delta, samples, tilt):
    m0 = round(eps ** -2)
    logw = np.zeros(samples); mx = np.zeros(samples); out = []
    for a in range(1, A + 1):
        for _ in range(m0):
            th = tilted(eps, samples) if tilt else rng.uniform(0, 2 * np.pi, samples)
            logw += np.log1p(eps * np.cos(th))
        mx = np.maximum(mx, logw)
        out.append(float(np.mean(logw >= np.log(delta) + mx)))
    return out


for eps in (0.5, 0.25, 0.125):
    m0, h, m2, m4 = moments(eps)
    print(f"eps={eps}: m0={m0}  m_1/2^m0={h:.5f} (exp(-1/16)={np.exp(-1/16):.5f})  m_2^m0={m2:.4f}  m_4^m0={m4:.4f}")
for eps in (0.5, 0.25):
    for delta in (0.25, 0.05, 0.01):
        A = 60 if eps == 0.5 else 24
        L = sets(eps, A, delta, 40000, False); W = sets(eps, A, delta, 40000, True)
        pick = [0, A // 4, A // 2, A - 1]
        print(f"eps={eps} delta={delta}: |A_a| at a={[i + 1 for i in pick]}: {[round(L[i], 4) for i in pick]}   w-mass: {[round(W[i], 4) for i in pick]}   min w-mass {min(W):.3f}")
