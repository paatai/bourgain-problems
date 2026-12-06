#!/usr/bin/env python3
"""Exact rank profile of singular elements in the unperturbed normed families whose singular set
does not span V (and, for contrast, in the certified families).

For random integer x, every c in K_x = {c : N_c x = 0} gives a singular N_c; we record rank(N_c) for
random integer combinations c of a basis of K_x (exact ranks).  If (N) holds and V contains a singular
element Y of rank n-1, then d(det|V)_Y != 0 (it is B -> tr(adj(Y) B) = const * w^T B v, nonzero on V by (N)),
so the zero set of det|V contains a smooth hypersurface piece; hence when the singular set lies in a
subspace of codimension >= 2, all singular elements must have rank <= n-2.  This script checks that
prediction exactly on samples.
"""
import random
import sys
from fractions import Fraction as F

from exact_la import rank, lin_comb
from algebras import restricted_product, map_10_10_16, unit
from singular_tools import kernel_coefficients, random_int_vectors
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def profile(N, n, samples=25, seed=3):
    rng = random.Random(seed)
    ranks = {}
    for x in random_int_vectors(n, samples, seed=seed):
        basis = kernel_coefficients(N, x)
        lam = [rng.randint(-3, 3) for _ in basis]
        c = [sum(l * b[s] for l, b in zip(lam, basis)) for s in range(len(N))]
        if not any(c):
            continue
        Nc = lin_comb(c, N)
        assert all(sum(Nc[i][j] * x[j] for j in range(n)) == 0 for i in range(n))
        rk = rank(Nc)
        ranks[rk] = ranks.get(rk, 0) + 1
    return ranks


def main():
    U6 = [unit(k, 8) for k in range(6)]
    cases = [("octonion <e0..e5> x <e0..e5> (n=6; singular span codim 2)", restricted_product(8, U6, U6), 6),
             ("[10,10,16] map (n=10; singular span codim 2)", map_10_10_16(), 10),
             ("quaternion Im H x Im H (n=3; singular span codim 1)",
              restricted_product(4, [unit(k, 4) for k in (1, 2, 3)], [unit(k, 4) for k in (1, 2, 3)]), 3)]
    for n in (6, 10):
        c = json.load(open(os.path.join(HERE, "certs", "r_n%02d.json" % n)))
        N = [[[F(v) for v in row] for row in m] for m in c["M"]]
        cases.append(("certified family r_n%02d (spanned)" % n, N, n))
    for name, N, n in cases:
        print("%-60s ranks of random singular elements: %s" % (name, dict(sorted(profile(N, n).items()))))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
