"""Exact control of the short proof of Theorem B that is written out in AUDIT.md, Section 4 (integers and fractions only).

G = conv{ +-(1/t_s) 1_S : 1 <= s <= r, |S| = s },  t_s = 1 + (s-1)/r,  1 <= r <= (d+1)/3.
(1) at every vertex: |x_i| <= 1 and |x_i - x_j| <= 1;  s/t_s is nondecreasing.
(2) L_s := t_s G cap Z^d computed from the linear inequalities of the proof only:
    z in {-1,0,1}^d, no mixed signs, and |S| <= t_s max_{s'} min(s',|S|)/t_{s'} for z = +-1_S;
    result = {0} u {+-1_S : 1 <= |S| <= s};  every such 1_S lies in t_s G (1_S/t_|S| is a vertex, 0 is in G).
(3) |L_s| <= 5 C(d,s).
(4) m = r+1, m | N, Q = {0..N-1}^d, A = {x in {-1..N-1}^d : phi(x) = 0 mod m}, B_s = {x in Q : phi(x) = s mod m}:
    |B_s| = N^d/m,  |A| <= (N+m)^d/m,  M_{t_s} 1_A >= 1/5 on B_s,
    sum_x max_s (M_{t_s} 1_A)^p / |A| >= 5^{-p} r (N/(N+m))^d.
"""
import itertools
from fractions import Fraction as F
from math import comb
import numpy as np


def lattice_sets(d, r):
    t = {s: 1 + F(s - 1, r) for s in range(1, r + 1)}
    for s in range(1, r + 1):
        assert 0 < 1 / t[s] <= 1                      # so |x_i| <= 1 and |x_i - x_j| <= 1 at the vertices
        assert s == 1 or F(s) / t[s] >= F(s - 1) / t[s - 1]
    L = {}
    for s in range(1, r + 1):
        pts = []
        for z in itertools.product((-1, 0, 1), repeat=d):
            if max(z) - min(z) > t[s]:
                continue
            j = sum(map(abs, z))
            top = max(F(min(q, j)) / t[q] for q in t)
            if j <= t[s] * top:
                assert j <= s
                pts.append(z)
            else:
                assert j > s
        assert len(pts) == 1 + 2 * sum(comb(d, j) for j in range(1, s + 1)) <= 5 * comb(d, s)
        L[s] = pts
    return L


def run(d, r, N, p):
    m = r + 1
    assert r <= (d + 1) // 3 and N % m == 0
    L = lattice_sets(d, r)
    pad = 2
    ax = np.arange(-1 - pad, N + pad)
    g = np.meshgrid(*([ax] * d), indexing="ij")
    phi = sum(g)
    lo, hi = np.min(np.stack(g), axis=0), np.max(np.stack(g), axis=0)
    A = (lo >= -1) & (hi <= N - 1) & (phi % m == 0)
    nA = int(A.sum())
    assert nA * m <= (N + m) ** d
    D = 1
    for s in L:
        D *= len(L[s])
    best = np.zeros(A.shape, dtype=np.int64)
    used = np.zeros(A.shape, dtype=np.int64)
    for s in L:
        acc = np.zeros(A.shape, dtype=np.int64)
        for v in L[s]:
            acc += np.roll(A, shift=v, axis=tuple(range(d)))
        B = (lo >= 0) & (hi <= N - 1) & (phi % m == s)
        assert int(B.sum()) * m == N ** d
        assert (5 * acc[B] >= len(L[s])).all()
        used += B
        best = np.maximum(best, acc * (D // len(L[s])))
    assert used.max() <= 1
    vals, cnt = np.unique(best, return_counts=True)
    S = sum(F(int(c)) * F(int(v), D) ** p for v, c in zip(vals, cnt))
    low = F(r, 5 ** p) * F(N, N + m) ** d
    assert S / nA >= low
    print(f"d={d} r={r} N={N} p={p}: ratio^p = {float(S / nA):.4f} >= 5^-p r (N/(N+m))^d = {float(low):.4f}")


if __name__ == "__main__":
    for d in range(2, 11):
        for r in range(1, (d + 1) // 3 + 1):
            lattice_sets(d, r)
    print("(1)-(3) hold for all d <= 10, 1 <= r <= (d+1)/3")
    for args in [(2, 1, 40, 2), (3, 1, 20, 2), (4, 1, 10, 2), (5, 2, 9, 2), (5, 2, 9, 1), (6, 2, 6, 2), (7, 2, 3, 2)]:
        run(*args)
