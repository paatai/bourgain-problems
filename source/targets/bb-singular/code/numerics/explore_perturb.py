#!/usr/bin/env python3
"""Exploration (exact): which cheap modifications of the normed reference maps make
V spanned by singular elements?
 - n = 5, 6: octonion product restricted to non-coordinate subspaces with rational
   orthonormal bases (Pythagorean vectors), so the reference stays exactly normed;
 - n = 3, 7, 10: sparse perturbations N^s + delta*E^s with few +-1 entries."""
import random
import sys
from fractions import Fraction as F

from exact_la import eye, Q
from algebras import restricted_product, left_mult_matrices, map_10_10_16, unit
from certify import check_identity
from singular_tools import singular_span, random_int_vectors, small_vectors


def vec(d, entries):
    v = [F(0)] * d
    for k, val in entries.items():
        v[k] = F(val)
    return v


def span_rank(N, n, extra=30, seed=0):
    xs = small_vectors(n) + random_int_vectors(n, extra, seed=seed + 100 * n)
    rk, _ = singular_span(N, xs)
    return rk


def octonion_subspaces():
    # Pythagorean rational unit vectors: (3e_p + 4e_q)/5 and (4e_p - 3e_q)/5 are orthonormal.
    out = {}
    # n = 6: U1 = <e0..e5>, U2 = <e1..e5, (3e0+4e7)/5>
    U1 = [unit(k, 8) for k in range(6)]
    U2 = [unit(k, 8) for k in range(1, 6)] + [vec(8, {0: F(3, 5), 7: F(4, 5)})]
    out[6] = (U1, U2)
    # n = 5: U1 = <e0..e4>, U2 = <e1..e4, (3e0+4e7)/5>
    U1 = [unit(k, 8) for k in range(5)]
    U2 = [unit(k, 8) for k in range(1, 5)] + [vec(8, {0: F(3, 5), 7: F(4, 5)})]
    out[5] = (U1, U2)
    # n = 5 alternative: U2 = <e1, e2, e3, (3e0+4e7)/5, (3e4+4e5)/5>
    U2b = [unit(k, 8) for k in range(1, 4)] + [vec(8, {0: F(3, 5), 7: F(4, 5)}), vec(8, {4: F(3, 5), 5: F(4, 5)})]
    out["5b"] = (U1, U2b)
    return out


def sparse_perturbation(N, k, rng, delta):
    r, n = len(N), len(N[0])
    P = [[row[:] for row in Ns] for Ns in N]
    entries = []
    for _ in range(k):
        s, i, j, sg = rng.randrange(r), rng.randrange(n), rng.randrange(n), rng.choice((-1, 1))
        P[s][i][j] += sg * delta
        entries.append((s, i, j, sg))
    return P, entries


def main():
    for key, (U1, U2) in octonion_subspaces().items():
        N = restricted_product(8, U1, U2)
        n = len(U1)
        idok, _ = check_identity(N, eye(n), eye(n), n)
        print("octonion subspaces n=%s: normed=%s singular-span rank=%d (r=8)" % (key, idok, span_rank(N, n)))
        sys.stdout.flush()
    H = 4
    refs = {
        3: restricted_product(4, [unit(k, H) for k in (1, 2, 3)], [unit(k, H) for k in (1, 2, 3)]),
        7: restricted_product(8, [unit(k, 8) for k in range(1, 8)], [unit(k, 8) for k in range(1, 8)]),
        10: map_10_10_16(),
    }
    for n, N in refs.items():
        r = len(N)
        rng = random.Random(7)
        found = 0
        for k in (1, 2, 3, 4, 6):
            for trial in range(6):
                P, entries = sparse_perturbation(N, k, rng, Q("1/2"))
                rk = span_rank(P, n, extra=20, seed=trial)
                print("n=%d k=%d trial=%d entries=%s: singular-span rank=%d (r=%d)%s"
                      % (n, k, trial, entries, rk, r, "  <-- spanned" if rk == r else ""))
                sys.stdout.flush()
                if rk == r:
                    found += 1
            if found >= 3:
                break


if __name__ == "__main__":
    main()
