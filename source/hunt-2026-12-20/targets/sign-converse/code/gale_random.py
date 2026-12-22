"""Gale duals of random {-1,0,1} relation matrices: tests of condition (Z) with d'' = 2 (CONSTRUCTOR.md, Proposition
Z and the remark after Proposition Z3). Everything printed is exact; the pattern count is a certified LOWER bound.

R: random (n-2) x n matrix with iid entries uniform in {-1,0,1}, of rank n-2, redrawn until the g_i below are
nonzero and pairwise distinct up to sign. G: the n vectors g_i in Z^2 obtained
by writing the columns of an integer basis of the rational null space of R in a basis (Hermite normal form) of the
lattice they generate. Then e_i -> g_i maps Z^n onto Z^2 with kernel Lambda = (Q-span of the rows of R) cap Z^n,
and Lambda is spanned over Q by {-1,0,1}-vectors (the rows of R), so {g_i} is its own canonical lift (d'' = 2).
Printed: Vol = sum_{i<j} |det(g_i, g_j)|; |Sigma| = number of distinct subset sums of the g_i (set enumeration);
qi = largest subset containing the support of no {-1,0,1}-relation of G (relations by meet in the middle);
patterns = number of distinct vectors (sign sin(2 pi <g_i, x>))_i over the rational grid
x = ((j + 1/3)/N, (k + 1/7)/N), 0 <= j, k < N, computed in exact integer arithmetic (no zeros occur when
gcd-free, else the point is skipped); if patterns = 2^n, G (and any integer image phi(G) with phi generic,
by Kronecker) is sign-shattered, certified by these witnesses.
Usage: python3 gale_random.py n seed N [trials]
"""
import sys
import random
from fractions import Fraction
from itertools import product, combinations
from math import gcd, log
from functools import reduce
import numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form


def random_R(n, rng):
    while True:
        R = [[rng.choice((-1, 0, 1)) for _ in range(n)] for _ in range(n - 2)]
        if Matrix(R).rank() == n - 2:
            return R


def gale(R, n):
    null = Matrix(R).nullspace()
    rows = []
    for v in null:
        den = reduce(lambda x, y: x * y // gcd(x, y), [Fraction(str(x)).denominator for x in v], 1)
        rows.append([int(Fraction(str(x)) * den) for x in v])
    M = Matrix(rows)
    H = hermite_normal_form(M)
    B = H[:, :2]
    C = B.solve(M)
    G = [(int(C[0, j]), int(C[1, j])) for j in range(n)]
    for j in range(n):
        assert C[0, j] == int(C[0, j]) and C[1, j] == int(C[1, j])
    return G


def vol(G):
    return sum(abs(a[0] * b[1] - a[1] * b[0]) for a, b in combinations(G, 2))


def sums(G):
    S = {(0, 0)}
    for g in G:
        S |= {(s[0] + g[0], s[1] + g[1]) for s in S}
    return len(S)


def relations(G):
    n = len(G)
    h = n // 2
    left = {}
    for k in product((-1, 0, 1), repeat=h):
        s = (sum(c * g[0] for c, g in zip(k, G[:h])), sum(c * g[1] for c, g in zip(k, G[:h])))
        left.setdefault(s, []).append(k)
    rels = []
    for k in product((-1, 0, 1), repeat=n - h):
        s = (-sum(c * g[0] for c, g in zip(k, G[h:])), -sum(c * g[1] for c, g in zip(k, G[h:])))
        for k1 in left.get(s, ()):
            if any(k1) or any(k):
                rels.append(k1 + k)
    return rels


def qi(G, rels):
    n = len(G)
    supports = {sum(1 << j for j in range(n) if k[j]) for k in rels}
    best = 0
    for mask in range(1 << n):
        c = bin(mask).count("1")
        if c > best and not any(s & ~mask == 0 for s in supports):
            best = c
    return best


def patterns(G, N):
    # <g, x> = (g0 (3j + 1) * 7 + g1 (7k + 1) * 3) / (21 N); sign sin(2 pi t) from t mod 1 vs 1/2
    D = 21 * N
    j = np.arange(N, dtype=np.int64)
    X = (3 * j + 1) * 7
    Y = (7 * j + 1) * 3
    codes = np.zeros((N, N), dtype=np.int64)
    valid = np.ones((N, N), dtype=bool)
    for i, g in enumerate(G):
        t = (g[0] * X[:, None] + g[1] * Y[None, :]) % D
        valid &= (t != 0) & (2 * t != D)
        codes |= (2 * t < D).astype(np.int64) << i
    return len(np.unique(codes[valid]))


def main():
    n, seed, N = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    trials = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    rng = random.Random(seed)
    for t in range(trials):
        while True:
            R = random_R(n, rng)
            G = gale(R, n)
            if (0, 0) not in G and len({g for g in G} | {(-g[0], -g[1]) for g in G}) == 2 * n:
                break
        V = vol(G)
        S = sums(G)
        rels = relations(G)
        q = qi(G, rels)
        p = patterns(G, N)
        print("trial %d n = %d G = %s" % (t, n, G))
        print("   Vol = %d |Sigma| = %d Vol/|Sigma| = %.3f log Vol/log|Sigma| = %.3f #rel = %d qi = %d patterns >= %d%s"
              % (V, S, V / S, log(V) / log(S), len(rels), q, p, " (SHATTERED)" if p == 2 ** n else ""), flush=True)


if __name__ == "__main__":
    main()
