#!/usr/bin/env python3
"""Proposition 1(a) of v03 (l. 310-365): numerical tests.
(1) the change of variables V_x = F(E) in Lemma ef, as an identity on [-V_*,V_*];
(2) the bound (fm) for the Green's functions and (Loc) with mu_* = log(1/q), C_loc = D_0 (2V_*+4d|eps|)
    for the uniform law on [-1,1] close to the limit 32 d^2 D_0 |eps| = 1, d = 1, 2."""
import numpy as np
rng = np.random.default_rng(7)


def lap(sites):
    n = len(sites); A = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if sum(abs(a - b) for a, b in zip(sites[i], sites[j])) == 1:
                A[i, j] = 1
    return A


def test_identity():
    sites = [(0,), (1,), (2,), (3,)]
    A = lap(sites); eps = 0.7; x, y = 1, 3
    V = rng.uniform(-1, 1, 4)
    idx = [i for i in range(4) if i != x]
    Hp = np.diag(V[idx]) + eps * A[np.ix_(idx, idx)]
    chi = A[idx, x]
    # left: integral over V_x in [-1,1]
    M = 400001
    vs = np.linspace(-1, 1, M)
    H = np.repeat((np.diag(V) + eps * A)[None], 2000, axis=0)
    left = 0.0
    mid = (vs[:-1] + vs[1:]) / 2
    for s in range(0, len(mid), 2000):
        c = mid[s:s + 2000]
        HH = H[:len(c)].copy(); HH[:, x, x] = c
        w, U = np.linalg.eigh(HH)
        left += np.sum(np.abs(U[:, x, :])**1.5 * np.abs(U[:, y, :])**0.5) * (2 / (M - 1))
    # right: integral over E with F(E) in [-1,1]
    lam, W = np.linalg.eigh(Hp)
    Es = np.linspace(-4, 4, 8000001); Es = (Es[:-1] + Es[1:]) / 2
    c1 = (W.T @ chi)
    res = 1.0 / (lam[None, :] - Es[:, None])
    F = Es + eps**2 * np.sum(c1[None, :]**2 * res, axis=1)
    g = np.abs(eps * np.sum((W[idx.index(y), :] * c1)[None, :] * res, axis=1))**0.5
    right = np.sum(g[np.abs(F) <= 1]) * (8 / 8000000)
    print('identity of Lemma ef: left %.6f right %.6f' % (left, right))


def test_loc(d, side, eps, nsamp):
    D0 = 0.5; Vs = 1.0
    if d == 1:
        sites = [(i,) for i in range(side)]
    else:
        sites = [(i, j) for i in range(side) for j in range(side)]
    A = lap(sites); n = len(sites)
    q = 2 * d * np.sqrt(8 * D0) * np.sqrt(eps)
    Cl = D0 * (2 * Vs + 4 * d * eps)
    S = np.zeros((n, n)); G = np.zeros((n, n)); G0 = 0.13
    for _ in range(nsamp):
        H = np.diag(rng.uniform(-1, 1, n)) + eps * A
        w, U = np.linalg.eigh(H)
        S += np.abs(U) @ np.abs(U).T
        G += np.sqrt(np.abs((U / (w - G0)) @ U.T))
    S /= nsamp; G /= nsamp
    dist = np.array([[sum(abs(a - b) for a, b in zip(s, t)) for t in sites] for s in sites])
    r1 = np.max(S / (Cl * q**dist)); r2 = np.max(G / (np.sqrt(8 * D0) * q**dist))
    off = dist > 0
    r3 = np.max((S / (Cl * q**dist))[off]); r4 = np.max((G / (np.sqrt(8 * D0) * q**dist))[off])
    print('d=%d side=%d eps=%.4f: 32d^2D0eps=%.3f q=%.3f C_loc=%.3f  max ratio (Loc) %.3f (x!=y %.3f), (fm) %.3f (x!=y %.3f)' % (
        d, side, eps, 32 * d * d * D0 * eps, q, Cl, r1, r3, r2, r4))


test_identity()
test_loc(1, 12, 0.99 / 16, 20000)
test_loc(1, 12, 0.5 / 16, 20000)
test_loc(2, 5, 0.99 / 64, 8000)
