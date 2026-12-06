#!/usr/bin/env python3
"""Exact dimension of span{singular elements} for an exactly NORMED family N^1..N^r (n x n).

For x in R^n let A_x = [N^1 x | ... | N^r x] (n x r).  N_c (= sum c_s N^s) is singular iff c lies in
K_x = null(A_x) for some x != 0, so  span(singular set)^perp = intersection over x of rowspace(A_x).
Normed means A_x A_x^T = |x|^2 I, hence A_x^T A_x / |x|^2 is the orthogonal projector onto rowspace(A_x)
and   l in rowspace(A_x) for all x   <=>   A_x^T A_x l = |x|^2 l for all x
                                     <=>   (A_j^T A_k + A_k^T A_j) l = 2 delta_jk l  for all j <= k,
with A_j = A_{e_j}.  So  dim span(singular set) = r - dim of the common solution space (exact).
"""
import sys

from exact_la import ZERO, ONE, eye, transpose, matmul, nullspace
from algebras import restricted_product, map_10_10_16, restrict_matrices, unit
from certify import check_identity


def singular_span_dim(N):
    r, n = len(N), len(N[0])
    assert check_identity(N, eye(n), eye(n), n)[0], "family is not normed"
    A = [[[N[s][p][j] for s in range(r)] for p in range(n)] for j in range(n)]  # A_j, n x r
    rows = []
    for j in range(n):
        for k in range(j, n):
            X = matmul(transpose(A[j]), A[k])
            Y = matmul(transpose(A[k]), A[j])
            for a in range(r):
                rows.append([X[a][b] + Y[a][b] - (2 if (j == k and a == b) else 0) for b in range(r)])
    L = nullspace(rows)
    return r - len(L), L


def main():
    from fractions import Fraction as F
    cases = []
    ImH = [unit(k, 4) for k in (1, 2, 3)]
    cases.append(("quaternion Im H x Im H (n=3)", restricted_product(4, ImH, ImH)))
    for n in (5, 6, 7):
        U = [unit(k, 8) for k in range(n)]
        cases.append(("octonion <e0..e%d> x <e0..e%d> (n=%d)" % (n - 1, n - 1, n), restricted_product(8, U, U)))
    ImO = [unit(k, 8) for k in range(1, 8)]
    cases.append(("octonion Im O x Im O (n=7)", restricted_product(8, ImO, ImO)))
    pyth = [F(0)] * 8
    pyth[0], pyth[7] = F(3, 5), F(4, 5)
    for n in (5, 6):
        U1 = [unit(k, 8) for k in range(n)]
        U2 = [unit(k, 8) for k in range(1, n)] + [pyth]
        cases.append(("octonion <e0..e%d> x <e1..e%d,(3e0+4e7)/5> (n=%d, used in r_n%02d)" % (n - 1, n - 1, n, n),
                      restricted_product(8, U1, U2)))
    N10 = map_10_10_16()
    cases.append(("[10,10,16] map (n=10)", N10))
    for name, N in cases:
        d, L = singular_span_dim(N)
        print("%-62s r=%-2d dim span(singular) = %-2d %s" % (name, len(N), d, "SPANNED" if d == len(N) else
                                                               "NOT spanned (codim %d)" % (len(N) - d)))
        sys.stdout.flush()
    counts = {}
    spanned = []
    for di in range(10):
        for dj in range(10):
            N9 = restrict_matrices(N10, [k for k in range(10) if k != di], [k for k in range(10) if k != dj])
            d, _ = singular_span_dim(N9)
            counts[d] = counts.get(d, 0) + 1
            if d == 16:
                spanned.append((di, dj))
    print("[9,9,16] coordinate restrictions of the [10,10,16] map (drop xi_i, eta_j), 100 cases: "
          "dim span(singular) distribution %s" % counts)
    nonsp = [(i, j) for i in range(10) for j in range(10) if (i, j) not in spanned]
    print("  not spanned exactly for (i, j) with {i, j} inside one of the pairs {0,1},{2,3},{4,5},{6,7},{8,9}: %s"
          % all(i // 2 == j // 2 for i, j in nonsp) + "  (%d cases: %s)" % (len(nonsp), nonsp))
    print("  (drop xi_0, eta_2) used in r_n09.json is spanned: %s" % ((0, 2) in spanned))


if __name__ == "__main__":
    main()
