#!/usr/bin/env python3
"""Exploration (exact): composition identities of the reference maps and the dimension of the
span of singular elements in V = span(N^s) for candidate normed maps [n,n,r]."""
import itertools
import sys
import time

from exact_la import eye
from algebras import (left_mult_matrices, restricted_product, map_10_10_16, restrict_matrices,
                      components_rank, unit)
from certify import check_identity
from singular_tools import singular_span, random_int_vectors, small_vectors


def report(name, N, n, xs_extra=40):
    r = len(N)
    idok, _ = check_identity(N, eye(n), eye(n), n)
    xs = small_vectors(n) + random_int_vectors(n, xs_extra, seed=n)
    rk, _ = singular_span(N, xs)
    print("%-48s n=%-2d r=%-2d comps_rank=%-2d normed=%s  singular-span rank=%d%s"
          % (name, n, r, components_rank(N), idok, rk, "  <-- spanned" if rk == r else ""))
    sys.stdout.flush()
    return rk


def main():
    t0 = time.time()
    for dim in (2, 4, 8):
        L = left_mult_matrices(dim)
        idok, _ = check_identity(L, eye(dim), eye(dim), dim)
        print("left multiplications, dim %d: composition identity %s" % (dim, idok))
    H = 4
    U = [unit(k, H) for k in (1, 2, 3)]
    report("quaternion Im H x Im H", restricted_product(4, U, U), 3)
    U = [unit(k, H) for k in (0, 1, 2)]
    report("quaternion <1,i,j> x <1,i,j>", restricted_product(4, U, U), 3)
    for n in (5, 6, 7):
        for I1, I2 in [(range(n), range(n)), (range(8 - n, 8), range(8 - n, 8)), (range(n), range(8 - n, 8))]:
            U1 = [unit(k, 8) for k in I1]
            U2 = [unit(k, 8) for k in I2]
            report("octonion %s x %s" % (list(I1), list(I2)), restricted_product(8, U1, U2), n)
    N10 = map_10_10_16()
    report("[10,10,16] map", N10, 10)
    # 9-dim coordinate restrictions of the [10,10,16] map
    spanned = []
    for di in range(10):
        for dj in range(10):
            keep_i = [k for k in range(10) if k != di]
            keep_j = [k for k in range(10) if k != dj]
            N9 = restrict_matrices(N10, keep_i, keep_j)
            rk = report("[10,10,16] drop xi_%d, eta_%d" % (di, dj), N9, 9, xs_extra=25)
            if rk == 16:
                spanned.append((di, dj))
    print("9-dim coordinate restrictions spanned by singular elements:", spanned)
    print("time %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
