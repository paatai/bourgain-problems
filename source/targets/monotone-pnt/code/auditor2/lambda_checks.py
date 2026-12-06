#!/usr/bin/env python3
"""
AUDITOR2 (monotone-pnt): checks of BLIND1 section 0 and Lemma 1 with the true von Mangoldt function,
plus an informativeness check of Proposition A at small n and a lower-bound example for the error term.

  (a) Lemma 1, hatG(T) = hatLambda(T) - hatLambda(T u {0}), verified EXACTLY (int64) for random integer
      functions L on {0,1}^n, n <= 14 (the identity is linear in L), and in floating point for L = Lambda, n = 20.
  (b) E G = 2^{-(n-1)} sum_{odd x<2^n} Lambda(x) and E G^2 for n <= 27, against 2, 2n, 2n log 2.
  (c) Prop. A right-hand side minimised over delta, with the true G, n = 12..22 (shows the bound is
      not informative at accessible n, as BLIND1 says), and the level profile of hatG.
  (d) Normalised error e(F) = E[GF] - EG EF for several monotone F at n = 22, including the
      "prime layer" function F_k = 1[|y|>k] + 1[|y|=k, Lambda(iota(y))>0], whose error is about
      binom(m,k)2^{-m} * E[G | layer] (order n^{-1/2}): the error term in the Theorem cannot be o(n^{-1/2}).
Floating point except (a). NUMERICAL evidence only.
"""
import math
import time

import numpy as np

NMAX = 27


def sieve(X):
    s = np.ones(X, dtype=bool)
    s[:2] = False
    for p in range(2, int(X ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = False
    return s


def popcounts(M):
    idx = np.arange(1 << M, dtype=np.int64)
    c = np.zeros(1 << M, dtype=np.int64)
    for j in range(M):
        c += (idx >> j) & 1
    return c


def fwht(a):
    a = np.array(a, dtype=np.float64 if a.dtype.kind == "f" else np.int64)
    n = a.size
    h = 1
    while h < n:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]
        y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1)
        h *= 2
    return a


def lambda_array(n, is_p):
    """float Lambda(x) for 0 <= x < 2^n."""
    X = 1 << n
    lam = np.zeros(X)
    ps = np.nonzero(is_p[:X])[0]
    lam[ps] = np.log(ps)
    for p in ps[ps * ps < X]:
        pk = int(p) * int(p)
        while pk < X:
            lam[pk] = math.log(int(p))
            pk *= int(p)
    return lam


def main():
    t0 = time.time()
    rng = np.random.default_rng(7)
    print("(a) Lemma 1 exact check on random integer functions")
    for n in range(2, 15):
        m = n - 1
        for _ in range(3):
            L = rng.integers(-50, 51, size=1 << n).astype(np.int64)
            hatL = fwht(L)                         # = 2^n hatL(S), S an n-bit mask, bit 0 = digit x_0
            G = L[1::2]                            # G(y) = L(1 + 2y)
            hatG = fwht(G)                         # = 2^m hatG(T), T an m-bit mask over digits 1..n-1
            T = np.arange(1 << m, dtype=np.int64)
            lhs = 2 * hatG                         # 2^n hatG(T)
            rhs = hatL[T << 1] - hatL[(T << 1) | 1]
            assert np.array_equal(lhs, rhs), n
    print("    passed for n = 2..14 (3 random functions each)")

    is_p = sieve(1 << NMAX)
    n = 20
    lam = lambda_array(n, is_p)
    hatL = fwht(lam) / 2 ** n
    G = lam[1::2]
    hatG = fwht(G) / 2 ** (n - 1)
    T = np.arange(1 << (n - 1), dtype=np.int64)
    err = np.max(np.abs(hatG - (hatL[T << 1] - hatL[(T << 1) | 1])))
    print(f"    true Lambda, n=20: max |hatG(T) - (hatL(T) - hatL(T u 0))| = {err:.2e}")
    print(f"    hatLambda(empty) = {hatL[0]:.6f}, hatLambda({{0}}) = {hatL[1]:.6f}, sum = {hatL[0] + hatL[1]:.2e}"
          f" (even part: 2^(1-n)(n-1)log2 = {2 ** (1 - n) * (n - 1) * math.log(2):.2e})")

    print("(b) E G and E G^2 (G = Lambda on odd x < 2^n, uniform on 2^(n-1) points)")
    ps = np.nonzero(is_p)[0].astype(np.int64)
    ps_odd = ps[ps > 2]
    logs = np.log(ps_odd.astype(np.float64))
    print("     n    E G        E G^2     2n log2   2(n log2 - 1)   2n    EG^2 <= 2n?")
    for n in range(8, NMAX + 1):
        X = 1 << n
        sel = ps_odd < X
        s1 = logs[sel].sum()
        s2 = (logs[sel] ** 2).sum()
        for p in ps_odd[ps_odd * ps_odd < X]:
            pk = int(p) * int(p)
            lp = math.log(int(p))
            while pk < X:
                s1 += lp
                s2 += lp * lp
                pk *= int(p)
        EG = s1 / 2 ** (n - 1)
        EG2 = s2 / 2 ** (n - 1)
        print(f"    {n:2d}  {EG:.6f}  {EG2:9.4f}  {2 * n * math.log(2):8.4f}  {2 * (n * math.log(2) - 1):8.4f}"
              f"     {2 * n:3d}   {EG2 <= 2 * n}")

    print("(c) Prop. A right-hand side with the true G, minimised over delta; level profile of hatG")
    for n in (12, 14, 16, 18, 20, 22):
        m = n - 1
        lam = lambda_array(n, is_p)
        G = lam[1::2]
        hatG = fwht(G) / 2 ** m
        pcs = popcounts(m)
        W = np.bincount(pcs, weights=hatG ** 2, minlength=m + 1)
        EG = hatG[0]
        varG = W[1:].sum()
        best = (1e9, None)
        for d in np.linspace(0.001, 0.999, 999):
            V = (W[1:] * (1 - d) ** np.arange(1, m + 1)).sum()
            rhs = 0.5 * EG * math.sqrt((1 + d * d) ** m - 1) + 0.5 * math.sqrt(V)
            if rhs < best[0]:
                best = (rhs, d)
        low = W[1:min(4, m) + 1]
        print(f"    n={n:2d}: EG={EG:.4f} VarG={varG:7.3f} trivial CS bound sqrt(VarG)/2={0.5 * math.sqrt(varG):.3f}"
              f"  min_delta RHS={best[0]:.3f} at delta={best[1]:.3f};  W_1..W_4={np.array2string(low, precision=2)}")

    print("(d) normalised error e(F) = E[GF] - EG*EF for monotone F, true G, n = 22")
    n = 22
    m = n - 1
    lam = lambda_array(n, is_p)
    G = lam[1::2]
    EG = G.mean()
    pcs = popcounts(m)
    y = np.arange(1 << m, dtype=np.int64)
    fams = {}
    fams["majority |y|>=m/2"] = (pcs >= (m + 1) // 2).astype(float)
    fams["top digit y_{n-1}"] = ((y >> (m - 1)) & 1).astype(float)
    fams["low digit y_1"] = (y & 1).astype(float)
    fams["AND of top 5 digits"] = (((y >> (m - 5)) & 31) == 31).astype(float)
    fams["AND of low 5 digits"] = ((y & 31) == 31).astype(float)
    fams["threshold sum_j j*y_j >= half"] = (sum(((y >> j) & 1) * (j + 1) for j in range(m))
                                            >= m * (m + 1) / 4).astype(float)
    blocks = [list(range(i, min(i + 4, m))) for i in range(0, m, 4)]
    tri = np.zeros(1 << m, dtype=bool)
    for bl in blocks:
        mk = sum(1 << b for b in bl)
        tri |= (y & mk) == mk
    fams["tribes (width 4)"] = tri.astype(float)
    for k in (m // 2, m // 2 + 2):
        fams[f"prime layer k={k}"] = ((pcs > k) | ((pcs == k) & (G > 0))).astype(float)
    for name, F in fams.items():
        e = (G * F).mean() - EG * F.mean()
        extra = ""
        if name.startswith("prime layer"):
            k = int(name.split("=")[1])
            pk = math.comb(m, k) / 2 ** m
            EGlayer = G[pcs == k].mean()
            extra = (f"   compare binom(m,k)2^-m*(E[G|layer]-EG*P(prime|layer)) = "
                     f"{pk * (EGlayer - EG * (G[pcs == k] > 0).mean()):.4f};  n^(-1/2)={n ** -0.5:.4f}")
        print(f"    {name:34s} EF={F.mean():.4f}  e(F)={e:+.5f}  ratio sumLf/(2^(n+1)mu)={(G * F).mean() / (2 * F.mean()):.4f}{extra}")
    print(f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
