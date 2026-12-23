#!/usr/bin/env python3
"""Numerical check of the two scalar statements in Section 6.4 of CONSTRUCTOR.md (v3), one thread.

At a fixed point x the recursion is  G' = f + (1 - wbar) G,  |f| <= w,  S' = 2^-delta (S + w),
wbar = 2 zeta(w / (eps1 S)) w,  eps1 = (1 - 2^-delta)/5,  delta = s/2,  0 <= w <= eta.
(1) Claim: |G| + S/4 <= 1.  The worst sign is f = +w (the map is increasing in G).  The largest reachable G for given S is
    computed by value iteration on a grid of S (bins, G rounded up to the bin), so the search is over ALL sequences w.
    For comparison: the same with the cut-off at a wrong place (factor 1 instead of 2 in wbar, or no damping).
(2) Activity estimate: sum_k (2^{ks} w_k 1{w_k >= lam S_k})^q)^{1/q} <= C (1 + log(1/lam)) sup_k 2^{ks} w_k; the ratio is
    maximised by hill climbing over sequences, q = 1.
"""
import numpy as np


def zeta(t):
    u = np.clip(2 * np.asarray(t, float) - 1, 0, 1)
    return u ** 3 * (10 - 15 * u + 6 * u * u)


def sup_G(s, eta, factor=2.0, nS=1500, nw=250, iters=4000):
    d = s / 2
    q = 2.0 ** (-d)
    eps1 = (1 - q) / 5
    Smax = eta * q / (1 - q)
    Sg = np.linspace(0, Smax, nS + 1)
    w = np.concatenate([[0], eta * np.geomspace(1e-5, 1, nw)])
    SS, WW = np.meshgrid(Sg, w, indexing="ij")
    with np.errstate(divide="ignore", invalid="ignore"):
        z = np.where(SS > 0, zeta(WW / (eps1 * np.maximum(SS, 1e-300))), 1.0)
    wb = factor * z * WW
    tgt = np.rint(q * (SS + WW) / Smax * nS).astype(int).clip(0, nS)
    G = np.full(nS + 1, -np.inf)
    G[0] = 0.0
    best = 0.0
    for it in range(iters):
        new = WW + (1 - wb) * G[:, None]
        cand = np.full(nS + 1, -np.inf)
        np.maximum.at(cand, tgt.ravel(), new.ravel())
        G2 = np.maximum(G, cand)
        ok = np.isfinite(G2)
        b = float((G2[ok] + Sg[ok] / 4).max())
        if it > 50 and np.allclose(G2[ok], np.where(np.isfinite(G), G, 0)[ok], atol=1e-10):
            best = b
            break
        G, best = G2, b
        if best > 5:
            break
    return best, it


def ratio(w, s, lam, q=1.0):
    d = s / 2
    S = 0.0
    act = np.zeros(len(w))
    for k, x in enumerate(w):
        if x >= lam * S and x > 0:
            act[k] = x
        S = 2.0 ** (-d) * (S + x)
    wt = 2.0 ** (s * np.arange(len(w)))
    return ((act * wt) ** q).sum() ** (1 / q) / (w * wt).max()


def climb(s, lam, n=60, steps=20000, seed=0):
    rng = np.random.default_rng(seed)
    e = -s * np.arange(n) * 0.5
    best = ratio(2.0 ** e, s, lam)
    for _ in range(steps):
        f = e.copy()
        i = rng.integers(n)
        f[i:i + rng.integers(1, 6)] += rng.normal() * rng.choice([0.05, 0.3, 2.0])
        r = ratio(2.0 ** f, s, lam)
        if r >= best:
            e, best = f, r
    return best


if __name__ == "__main__":
    print("(1) sup of |G| + S/4 over all sequences 0 <= w_k <= eta (value iteration)")
    for s in (0.3, 0.5, 1.0, 2.0):
        for eta in (0.01, 0.001):
            b, it = sup_G(s, eta)
            print(f"  s={s:4.1f} eta={eta:6.3f}: sup={b:.4f}  ({it} iterations)", flush=True)
    b, it = sup_G(1.0, 0.01, factor=1.0)
    print(f"  control, factor 1 in wbar: s= 1.0 eta= 0.010: sup={b:.4f}")
    b, it = sup_G(1.0, 0.01, factor=0.0)
    print(f"  control, no damping:       s= 1.0 eta= 0.010: sup={b:.4f} (stopped above 5)")
    print("(2) activity estimate, q = 1: largest ratio found, and the bound (2/s) log2(1/lam) + 1 + 1/(1-2^{-s/2})")
    for s in (0.5, 1.0):
        for lam in (1.0, 0.1, 0.01, 0.001):
            b = max(climb(s, lam, seed=k) for k in range(2))
            bd = 2 / s * np.log2(1 / lam) + 1 + 1 / (1 - 2 ** (-s / 2))
            print(f"  s={s:3.1f} lam={lam:6.3f}: ratio={b:7.3f}   bound={bd:7.3f}", flush=True)
