#!/usr/bin/env python3
"""AUDIT (sign-converse, P028).  Consistency test: if F (rank d) is sign-shattered, then 2^|F| <= #cells <= 2^d sum_J |det F_J|.
The right side is computed exactly (vectorized fraction-free elimination, integers) for the doubling sets and the known sets.
A violation would refute either the sets or the cell bound."""
from itertools import combinations, product
import numpy as np

def dets(M):
    """exact determinants of an array (N, d, d) of small integers, Bareiss elimination in int64"""
    M = M.astype(np.int64).copy()
    N, d, _ = M.shape
    sign = np.ones(N, dtype=np.int64)
    zero = np.zeros(N, dtype=bool)
    prev = np.ones(N, dtype=np.int64)
    idx = np.arange(N)
    for k in range(d - 1):
        piv = np.argmax(M[:, k:, k] != 0, axis=1) + k
        zero |= M[idx, piv, k] == 0
        sw = piv != k
        a, b = M[idx, k].copy(), M[idx, piv].copy()
        M[idx, k], M[idx, piv] = b, a
        sign[sw] *= -1
        p = M[:, k, k].copy()
        p[zero] = 1
        T = M[:, k + 1:, k + 1:] * p[:, None, None] - M[:, k + 1:, k][:, :, None] * M[:, k, k + 1:][:, None, :]
        assert np.all(T[~zero] % prev[~zero][:, None, None] == 0)
        M[:, k + 1:, k + 1:] = T // prev[:, None, None]
        prev = p
    out = sign * M[:, d - 1, d - 1]
    out[zero] = 0
    return out

def volume(F):
    F = np.array(F, dtype=np.int64)
    n, d = F.shape
    tot, batch = 0, []
    for J in combinations(range(n), d):
        batch.append(J)
        if len(batch) == 200000:
            tot += int(np.abs(dets(F[np.array(batch)])).sum()); batch = []
    if batch:
        tot += int(np.abs(dets(F[np.array(batch)])).sum())
    return tot

def double(E):
    r = len(E[0])
    I = [tuple(int(i == j) for j in range(r)) for i in range(r)]
    z = (0,) * r
    return [a + a for a in E] + [a + tuple(-x for x in a) for a in E] + [e + z for e in I]

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    T = rng.integers(-1, 2, size=(2000, 6, 6))
    assert np.array_equal(dets(T), np.rint(np.linalg.det(T.astype(float))).astype(np.int64))
    Delta = lambda D: [v for v in product((-1, 0, 1), repeat=D) if any(v) and next(x for x in v if x) == 1]
    print("Delta_3 (13 vectors):", 2 ** 3 * volume(Delta(3)), ">= 768 patterns (known exactly)")
    print("Delta_4 (40 vectors):", 2 ** 4 * volume(Delta(4)), ">= 294912 patterns (record, sampling)")
    E4 = [(0,0,0,1),(0,0,1,-1),(0,1,-1,-1),(0,1,0,-1),(1,-1,-1,1),(1,-1,0,-1),(1,0,-1,-1),(1,0,0,0),(1,0,1,1),(1,1,-1,1),(1,1,1,-1),(1,1,1,0)]
    E1 = [(1,)]
    S = {"doubling of {1}, D=2": double(E1), "D=4": double(double(E1)), "D=8": double(double(double(E1))), "E4 (record), D=4": E4, "doubling of E4, D=8": double(E4)}
    for name, F in S.items():
        d, n = len(F[0]), len(F)
        v = 2 ** d * volume(F)
        print(f"{name}: |F| = {n}, 2^|F| = {2 ** n}, cell bound 2^d Vol(F) = {v}, ratio {v / 2 ** n:.3f}", "OK" if v >= 2 ** n else "VIOLATION")
