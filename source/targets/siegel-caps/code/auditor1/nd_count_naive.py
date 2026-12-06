"""AUDITOR1: naive all-pairs N_5(lam) and its classification, to validate nd_count.c on small lam.

Run: python3 nd_count_naive.py lam ...
"""
import itertools
import math
import sys

import numpy as np


def sphere(lam):
    r = math.isqrt(lam)
    pts = [v for v in itertools.product(range(-r, r + 1), repeat=4) if sum(t * t for t in v) <= lam]
    out = []
    for v in pts:
        rem = lam - sum(t * t for t in v)
        y = math.isqrt(rem)
        if y * y == rem:
            out.append(v + (y,))
            if y:
                out.append(v + (-y,))
    return np.array(out, dtype=np.int64)


def rank(vs):
    return np.linalg.matrix_rank(np.array(vs, dtype=float))


def main(lam):
    smax = 0
    while (smax + 1) ** 4 < lam:
        smax += 1
    P = sphere(lam)
    D = ((P[:, None, :] - P[None, :, :]) ** 2).sum(-1)
    C = D <= smax
    N5 = 0
    T = {(4, 4): 0, (4, 3): 0, (4, 2): 0, (3, 3): 0, (3, 2): 0}
    T2 = 0
    for a in range(len(P)):
        nb = np.nonzero(C[a])[0]
        sub = C[np.ix_(nb, nb)].astype(np.int64)
        N5 += int(np.einsum("ij,ik,jk->", sub, sub, sub))
        others = [b for b in nb if b != a]
        T2 += len(others)
        for b, c in itertools.permutations(others, 2):
            if not C[b, c]:
                continue
            T[(3, rank([P[a], P[b], P[c]]))] += 1
            for d in others:
                if d in (b, c) or not (C[b, d] and C[c, d]):
                    continue
                T[(4, rank([P[a], P[b], P[c], P[d]]))] += 1
    T4 = T[(4, 4)] + T[(4, 3)] + T[(4, 2)]
    T3 = T[(3, 3)] + T[(3, 2)]
    print(f"naive lam={lam} smax={smax} r5={len(P)} N5={N5} T4r4={T[(4, 4)]} T4r3={T[(4, 3)]} T4r2={T[(4, 2)]} "
          f"T3r3={T[(3, 3)]} T3r2={T[(3, 2)]} T2={T2} identity_ok={N5 == T4 + 6 * T3 + 7 * T2 + len(P)}")


if __name__ == "__main__":
    for lam in map(int, sys.argv[1:]):
        main(lam)
