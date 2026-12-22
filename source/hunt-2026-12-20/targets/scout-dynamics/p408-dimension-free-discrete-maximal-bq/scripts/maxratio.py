#!/usr/bin/env python3
"""(a) Exact pushforward computation: for y uniform on L_s = {0} U +-{0/1 vectors with 1..s ones}
   (the lattice set of t G, t in [t_s, t_{s+1})), mu_s = law of y_1+...+y_d.  The transference
   argument gives ||sup_t |M_t^G|||_{l^p(Z^d)} >= (sum_j max_s mu_s(j)^p)^{1/p} >= r^{1/p}/5.
(b) Brute force in d=8: f = 1_A, A = {x in {-R..R}^d : sum x = 0 mod m}, m=r+1, and
   F = max_{s<=r} M_{t_s} f computed exactly on Z^d; prints ||F||_p/||f||_p."""
import math, itertools, sys
import numpy as np

def pushforward_ratio(d, p):
    r = (d + 1) // 3
    C = [math.comb(d, j) for j in range(d + 1)]
    best = {}
    size = 1
    for s in range(1, r + 1):
        size += 2 * C[s]
        for j in range(-s, s + 1):
            mu = (C[abs(j)] if j else 1) / size
            best[j] = max(best.get(j, 0.0), mu)
    return r, sum(v ** p for v in best.values()) ** (1 / p)

for d in (8, 11, 30, 100, 1000, 10000):
    for p in (2.0, 1.5, 4.0):
        r, R = pushforward_ratio(d, p)
        print(f"(a) d={d:6d} r={r:5d} p={p}: (sum_j max_s mu_s(j)^p)^(1/p) = {R:.4f}   r^(1/p)/5 = {r**(1/p)/5:.4f}")

if len(sys.argv) > 1 and sys.argv[1] == 'brute':
    d, Rb = 8, 3
    r = (d + 1) // 3; m = r + 1
    n = 2 * Rb + 1 + 2                       # grid {-(Rb+1)..Rb+1}^d holds supp of M f
    ax = np.arange(-(Rb + 1), Rb + 2)
    grids = np.meshgrid(*([ax] * d), indexing='ij', sparse=True)
    ssum = sum(grids)
    inbox = np.ones([n] * d, bool)
    for g in grids:
        inbox = inbox & (np.abs(g) <= Rb)
    f = (inbox & (ssum % m == 0)).astype(np.float32)
    del inbox
    F = np.zeros_like(f)
    L = [np.zeros(d, int)]
    for s in range(1, r + 1):
        for S in itertools.combinations(range(d), s):
            v = np.zeros(d, int); v[list(S)] = 1
            L.append(v); L.append(-v)
        Mf = np.zeros_like(f)
        for y in L:                                   # M f(x) = avg_y f(x - y); np.roll wraps, but f vanishes near the edge
            Mf += np.roll(f, shift=tuple(y), axis=tuple(range(d)))
        Mf /= len(L)
        np.maximum(F, Mf, out=F)
        del Mf
    for p in (1.5, 2.0, 4.0):
        print(f"(b) d={d} box R={Rb} m={m}: ||max_s M_ts f||_p/||f||_p = {(np.sum(F.astype(np.float64)**p)/np.sum(f))**(1/p):.4f}  (p={p})")
