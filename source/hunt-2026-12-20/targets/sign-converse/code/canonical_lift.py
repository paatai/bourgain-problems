"""Exact data for Proposition Z on small sets of integers (numerical evidence only).

For A subset Z (n <= 12): all {-1,0,1}-relations k (k . A = 0, k != 0), qi(A), Q(A) (Lemma Q(ii)), the rank of the
span of the {-1,0,1}-relations, the canonical lift A'' (columns of an integer matrix P whose rows span the
orthogonal complement of the relations, so that Z^n / Lambda = P Z^n) and
Vol(A'') = sum_J |det P_J| / gcd_J |det P_J| (J ranging over d''-subsets of columns).
"""
import sys
from itertools import combinations, product
from fractions import Fraction
from math import gcd, log
from functools import reduce
from sympy import Matrix


def relations(A):
    n = len(A)
    rels = []
    for k in product((-1, 0, 1), repeat=n):
        if any(k) and sum(c * a for c, a in zip(k, A)) == 0:
            rels.append(k)
    return rels


def qi(A, rels):
    n = len(A)
    supports = {sum(1 << j for j in range(n) if k[j]) for k in rels}
    best = 0
    for mask in range(1 << n):
        c = bin(mask).count("1")
        if c > best and not any(s & ~mask == 0 for s in supports):
            best = c
    return best


def num_sums(A):
    s = 1
    for a in A:
        s |= s << a
    return bin(s).count("1")


def echelon(rels, n):
    basis = []
    for k in rels:
        v = [Fraction(x) for x in k]
        for piv, b in basis:
            if v[piv]:
                c = v[piv] / b[piv]
                v = [x - c * y for x, y in zip(v, b)]
        nz = [j for j in range(n) if v[j]]
        if nz:
            basis.append((nz[0], v))
            if len(basis) == n:
                break
    return [b for _, b in basis]


def lift_volume(A, rels):
    n = len(A)
    ech = echelon(rels, n)
    r = len(ech)
    M = Matrix(ech) if ech else Matrix.zeros(1, n)
    null = M.nullspace()
    rows = []
    for v in null:
        den = reduce(lambda x, y: x * y // gcd(x, y), [Fraction(x).denominator for x in v], 1)
        w = [int(Fraction(x) * den) for x in v]
        g = reduce(gcd, [abs(x) for x in w])
        rows.append([x // g for x in w])
    P = Matrix(rows)
    d = P.rows
    minors = [abs(P.extract(list(range(d)), list(J)).det()) for J in combinations(range(n), d)]
    g = reduce(gcd, [int(m) for m in minors if m != 0])
    return r, d, sum(int(m) for m in minors) // g


def main(sets):
    for A in sets:
        A = sorted(A)
        n = len(A)
        rels = relations(A)
        q = Fraction(sum(Fraction(1, 2 ** sum(1 for c in k if c)) for k in rels) + 1, 2 ** n)
        r, d, vol = lift_volume(A, rels)
        S = num_sums(A)
        print(A, "n =", n, "|Sigma| =", S, "qi =", qi(A, rels), "Q =", q,
              "rank(rel) =", r, "d'' =", d, "Vol(A'') =", vol,
              "log Vol/log|Sigma| = %.3f" % (log(vol) / log(S)), "log2 Vol - n + d'' = %.2f" % (log(vol, 2) - n + d))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        main([[int(x) for x in arg.split(",")] for arg in sys.argv[1:]])
    else:
        main([[1, 11, 12, 13, 85, 98, 99, 197], list(range(1, 9)), [10 ** 4 + j for j in range(6)]])
