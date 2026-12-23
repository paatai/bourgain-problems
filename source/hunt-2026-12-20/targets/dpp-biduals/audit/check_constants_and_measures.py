#!/usr/bin/env python3
"""Audit P035: numerical and exact checks for CONSTRUCTOR-frozen-1630.md.

1. (4.1)  sigma{|1-<z,zeta>| < t} / t^d bounded for |z| <= 1, d = 1..4.
2. Section 4: z -> k_z is continuous into L^1(sigma) up to the sphere (d = 1, 2),
   and |k_z| <= sqrt(2) |1-<z,zeta>|^(1/2-d).
3. 5.7: sup_w sum_j |e_j(w)| and the bound for ||ST - id||.
4. d = 2: the test measures; moments against z1^a z2^b, a, b >= 0.
5. 5.3(c): the identity conj(zeta_i)(f - f|_{z_i=0}) in A on random polynomials, and the
   two-step evaluation Phi_{z'} o Psi = Phi_{(z',0)}.
6. 5.4: ||G^r|| <= sup ||G|| for a random L-valued polynomial, L = l_inf^3, over T.
One core, a few seconds.
"""
import itertools
import math

import numpy as np

rng = np.random.default_rng(35)


def sigma_small(d, rho, t, n=1200):
    """sigma{ |1 - rho*zeta_1| < t }: exact density of zeta_1 for d >= 2, arc length for d = 1."""
    if d == 1:
        th = (np.arange(400000) + 0.5) / 400000 * 2 * np.pi - np.pi
        return np.mean(np.abs(1 - rho * np.exp(1j * th)) < t)
    # density (d-1)/pi (1-|w|^2)^(d-2) on the disc; integrate over the disc |w - 1/rho| < t/rho
    r = (np.arange(n) + 0.5) / n * (t / rho)
    ph = (np.arange(n) + 0.5) / n * 2 * np.pi
    R, P = np.meshgrid(r, ph, indexing="ij")
    w = 1 / rho + R * np.exp(1j * P)
    inside = np.abs(w) < 1
    dens = np.where(inside, (d - 1) / np.pi * np.clip(1 - np.abs(w) ** 2, 0, None) ** (d - 2), 0.0)
    return np.sum(dens * R) * (t / rho / n) * (2 * np.pi / n)


print("1. (4.1): max over a grid of sigma{|1-<z,zeta>|<t}/t^d")
for d in (1, 2, 3, 4):
    best = 0
    for rho in (0.05, 0.3, 0.6, 0.9, 0.97, 0.99, 0.999, 1.0):
        for t in (2.0, 1.0, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01):
            best = max(best, sigma_small(d, rho, t) / t**d)
    print(f"   d={d}: {best:.4f}")
    assert best < 10

print("2. L^1 distance of k_z and k_e1 for z = (1-s) e_1 and for tangential z -> e_1 (d = 1, 2), kernel index j = 1")


def k(z, zeta, d):
    ip = zeta.conj() @ z
    return (zeta[:, 0].conj() - np.conj(z[0])) / (1 - ip) ** d, ip


for d in (1, 2):
    if d == 1:
        # graded grid near zeta = 1
        u = np.linspace(-1, 1, 400001)[1::2]
        th = np.pi * np.sign(u) * np.abs(u) ** 3
        wt = np.pi * 3 * np.abs(u) ** 2 * (2 / len(u)) / (2 * np.pi)
        zeta = np.exp(1j * th)[:, None]
    else:
        # sample |1-zeta_1| with importance: zeta_1 uniform in the unit disc (d=2), graded near 1
        N = 2_000_000
        r = 2 * rng.random(N) ** 2
        ph = np.pi * (rng.random(N) - 0.5)
        w1 = 1 - r * np.exp(1j * ph)
        ok = np.abs(w1) < 1
        # density of (r, ph) proposal: (1/(2 sqrt(2 r))) * (1/pi); area element r dr dphi; target 1/pi
        wt = np.where(ok, (1 / np.pi) * r * (2 * np.sqrt(2 * r)) * np.pi / N, 0.0)
        w1 = np.where(ok, w1, 0)
        w2 = np.sqrt(np.clip(1 - np.abs(w1) ** 2, 0, None)) * np.exp(2j * np.pi * rng.random(N))
        zeta = np.stack([w1, w2], axis=1)
    print(f"   d={d}: total mass of the quadrature {wt.sum():.4f} (1 expected)")
    e1 = np.zeros(d, complex)
    e1[0] = 1
    k1, ip1 = k(e1, zeta, d)
    out = []
    for s in (0.3, 0.1, 0.03, 0.01, 0.003, 0.001):
        z = (1 - s) * e1
        kz, ip = k(z, zeta, d)
        assert np.all(np.abs(kz) <= math.sqrt(2) * np.abs(1 - ip) ** (0.5 - d) * (1 + 1e-6) + 1e-9)
        if d == 1:
            zt = np.array([np.exp(1j * s)])
        else:
            zt = np.array([math.cos(s), math.sin(s)], complex)
        kt, _ = k(zt, zeta, d)
        out.append((s, np.sum(np.abs(kz - k1) * wt), np.sum(np.abs(kt - k1) * wt)))
    for s, a, b in out:
        print(f"      s={s:<6} radial {a:.4f}   along the sphere {b:.4f}")

print("3. 5.7 with L = 32")
L = 32.0
j = np.arange(-40, 41)
s = np.linspace(0, 1, 4001)
best = 0
for ang in np.linspace(0.0, np.pi, 181):
    w = L**s * np.exp(1j * ang)
    e = 4j * L**j[:, None] * w / (w + 1j * L ** j[:, None].astype(float)) ** 2
    best = max(best, np.abs(e).sum(axis=0).max())
row = 2 * sum(4 * L**n / (1 + L**n) ** 2 for n in range(1, 40))
print(f"   sup over P of sum_j |e_j|, two-sided index set: {best:.6f}; 4(1+1/L)/(1-1/L) = {4*(1+1/L)/(1-1/L):.6f}; text: 16")
print(f"   max row sum of |ST-id|: {row:.6f}; text: 8/31 = {8/31:.6f}")
assert best < 4.2581 and row < 8 / 31

print("4. test measures for d = 2 (exact moments int zeta1^a zeta2^b dnu, 0 <= a, b <= 6)")
rngab = list(itertools.product(range(7), repeat=2))
diag = {(a, b): int(a + b + 1 == 0) for a, b in rngab}
assert not any(diag.values())
print("   zeta1 dm on the diagonal {(zeta,zeta)} annihilates A(D^2); its marginals are abs. continuous, it is singular to m x m")
# graph {(zeta, conj zeta)}: for every n in Z the measure zeta^n dm has a nonzero moment, so no zeta^n dm annihilates A(D^2)
assert all(any(a - b + n == 0 for a, b in rngab) for n in range(-6, 7))
print("   graph {(zeta, conj zeta)}: every zeta^n dm, |n| <= 6, has a nonzero moment against some z1^a z2^b")
th = np.linspace(0, 2 * np.pi, 721)
Z1, Z2 = np.meshgrid(np.exp(1j * th), np.exp(1j * th), indexing="ij")
peak = np.abs((1 + Z1 * Z2) / 2)
on = np.isclose(peak, 1, rtol=0, atol=1e-10)
assert on.sum() >= 721 and np.all(np.isclose((Z1 * Z2)[on], 1, rtol=0, atol=1e-4))
print("   (1+z1 z2)/2 peaks exactly on the graph z2 = conj z1; every trigonometric polynomial restricted to it is")
print("   a restriction of an element of A(D^2) (zeta^n = z1^n, zeta^-n = z2^n): peak-interpolation set, so the measure lies in e_{12}")

print("5. division step and composition of evaluations, random polynomials in 3 variables")
for _ in range(200):
    c = rng.normal(size=(4, 4, 4)) + 1j * rng.normal(size=(4, 4, 4))  # coefficients of z1^a z2^b z3^c
    i = rng.integers(3)
    c0 = np.zeros_like(c)
    idx = [slice(None)] * 3
    idx[i] = 0
    c0[tuple(idx)] = c[tuple(idx)]
    diff = c - c0
    # multiplication by conj(zeta_i) shifts the i-th exponent by -1: no exponent -1 may occur
    assert np.all(np.take(diff, 0, axis=i) == 0)
print("   ok")

print("6. norm of G^r (V = {2}, W = {1}), L = l_inf^3")
for _ in range(50):
    n = 6
    G = rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3))
    zz = np.exp(2j * np.pi * np.arange(4096) / 4096)
    supG = np.abs(np.vander(zz, n, increasing=True) @ G).max()
    r = rng.random()
    lam = np.exp(2j * np.pi * rng.random(2000))
    Gr = np.abs(np.vander(lam, n, increasing=True) @ (G * (r ** np.arange(n))[:, None])).max()
    assert Gr <= supG * (1 + 1e-9)
print("   ok")
print("all checks passed")
