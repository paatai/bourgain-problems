#!/usr/bin/env python3
"""Independent check of the random walk in Section 8 of CONSTRUCTOR.md (version 4), one thread.

(1) Exact rational recursion (fractions) for small L, n0: measure of the alive set, q_m, top mass p_K, with the true loss factor
    1 - 8/N; compare with (w2), (w3), (w4).
(2) The same numbers from a different formula: under the probability measure w dx the walk is the h-transform
    i -> i+1 with probability (i+1)/(2i), i -> i-1 with probability (i-1)/(2i).  i^2 - 3m is a martingale, so the mean time from
    L to 2L is ((2L)^2 - L^2)/3 = L^2 and sum q_m should be close to L^2 n0.
(3) Idealised dyadic model (no transition sets): for non-negative Carleson sequences g (sum_{J in I} g_J |J| <= |I|)
    the best constant in sum g_J |J| D_J, D_J = 2^beta(J)/L, is the integral of sup_J D_J (LP duality) = (n0+1)/(2L).
    It is compared with the pairing <F, w> = sum_k q_{k L^2}, and with the Carleson norm of F = sum_k 1_{A_k}.
"""
from fractions import Fraction as Fr
import numpy as np


def exact(L, n0):
    K = 16 * L * L * n0
    N = 1
    while N < 64 * K:
        N *= 2
    keep = Fr(N // 2 - 4, N)                     # measure of the plus (minus) children / |I|
    st = {(0, L): Fr(1)}
    q, alive, first = [], [], {0: Fr(1)}
    top = Fr(0)
    for m in range(K):
        q.append(sum(v * 2 ** b * Fr(i, L) for (b, i), v in st.items()))
        alive.append(sum(st.values()))
        new = {}
        for (b, i), v in st.items():
            if i + 1 == 2 * L:
                if b + 1 < n0:
                    new[(b + 1, L)] = new.get((b + 1, L), 0) + v * keep
                    first[b + 1] = first.get(b + 1, 0) + v * keep
                else:
                    top += v * keep * 2 ** n0
            else:
                new[(b, i + 1)] = new.get((b, i + 1), 0) + v * keep
            if i - 1 > 0:
                new[(b, i - 1)] = new.get((b, i - 1), 0) + v * keep
        st = new
    ok2 = all(float(a) <= 3 * np.exp(-m / (4 * L * L)) * (1 + 1e-12) for m, a in enumerate(alive))
    ok3 = all(2 ** b * v <= 1 for b, v in first.items())
    return K, N, sum(q), sum(q[:: L * L]), top, ok2, ok3


def htransform(L, n0):
    K = 16 * L * L * n0
    N = 1
    while N < 64 * K:
        N *= 2
    p = np.zeros((n0, 2 * L + 1)); p[0, L] = 1.0
    i = np.arange(2 * L + 1)
    up = np.where(i > 0, (i + 1) / (2.0 * np.maximum(i, 1)), 0); dn = np.where(i > 0, (i - 1) / (2.0 * np.maximum(i, 1)), 0)
    s = 0.0
    for m in range(K):
        s += p.sum()
        new = np.zeros_like(p)
        new[:, 1:] += p[:, :-1] * up[:-1]
        new[:, :-1] += p[:, 1:] * dn[1:]
        t = new[:, 2 * L].copy(); new[:, 2 * L] = 0
        new[1:, L] += t[:-1]
        p = new * (1 - 8.0 / N)
    return s


def carleson(L, n0):
    """sup over states of sum_k (measure alive after k L^2 steps), i.e. the Carleson norm of F restricted to the hyperplane."""
    best = 0
    K = 16 * L * L * n0
    f = np.ones((n0, 2 * L + 1)); f[:, 0] = 0; f[:, 2 * L] = 0          # indicator of alive
    total = np.zeros_like(f)
    g = f.copy()
    for m in range(K):
        if m % (L * L) == 0:
            total += g
        new = np.zeros_like(g)
        new[:, 1:2 * L] = 0.5 * (g[:, :2 * L - 1] + g[:, 2:2 * L + 1])
        if n0 > 1:
            new[:-1, 2 * L - 1] += 0.5 * g[1:, L]
        g = new
    return total.max()


if __name__ == "__main__":
    print("(1)+(2)  exact recursion and h-transform")
    for L, n0 in ((2, 1), (2, 2), (2, 4), (3, 2), (4, 1), (4, 2)):
        K, N, s, ss, top, ok2, ok3 = exact(L, n0)
        print(f"  L={L} n0={n0} K={K} N={N}: sum q/(L^2 n0)={float(s) / (L * L * n0):.4f} (h-transform {htransform(L, n0) / (L * L * n0):.4f}, claim >= 1/3)"
              f"  sampled/n0={float(ss) / n0:.4f}  p_K={float(top):.4f} (claim >= 1/2)  (w2) {ok2}  (w3) {ok3}")
    print("(3)  model: pairing <F,w>, Carleson norm of F, best constant for the oscillation term")
    for L in (2, 8, 32):
        for n0 in (4, 16, 64):
            if L * L * n0 > 20000:
                continue
            pair = htransform(L, n0) / L ** 2
            print(f"  L={L:3d} n0={n0:3d}: <F,w> about {pair:8.3f}   Carleson norm {carleson(L, n0):6.3f}   oscillation (n0+1)/(2L)={(n0 + 1) / (2 * L):8.3f}"
                  f"   ratio <F,w>/(1+osc)={pair / (1 + (n0 + 1) / (2 * L)):7.3f}")
