#!/usr/bin/env python3
"""Naive brute-force N_n(lam) (all points, all tuples) to validate ncount.c for small lam."""
import sys, itertools, math
from reps import vectors_of_norm
import numpy as np

def naive(n, lam):
    P = vectors_of_norm(lam, n)
    smax = 0
    while (smax + 1) ** (n - 1) < lam:
        smax += 1
    D = ((P[:, None, :] - P[None, :, :]) ** 2).sum(-1)
    C = D <= smax
    k = n - 1
    if k == 3:
        tot = int(np.einsum('ij,ik,jk->', C.astype(np.int64), C.astype(np.int64), C.astype(np.int64)))
    elif k == 4:
        Ci = C.astype(np.int64)
        tot = 0
        for a in range(len(P)):
            nb = np.nonzero(C[a])[0]
            sub = Ci[np.ix_(nb, nb)]
            tot += int(np.einsum('ij,ik,jk->', sub, sub, sub))
    return len(P), tot, smax

if __name__ == '__main__':
    n = int(sys.argv[1])
    for lam in map(int, sys.argv[2:]):
        print(n, lam, naive(n, lam))
