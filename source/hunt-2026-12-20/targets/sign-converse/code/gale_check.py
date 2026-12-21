"""Exact check of the Gale-dual description of sign patterns (Proposition G in CONSTRUCTOR.md).

For F = (a_1..a_n) in Z (gcd 1, rank d = 1) let R = {k in Z^n : sum k_j a_j = 0} (rank N = n-1) and let
G be an N x n integer matrix whose rows form a basis of R; g_j = columns of G.  Claims checked here:
  (1) #chambers of the arrangement {a_j x in pi Z} on R/2piZ  = 2^d * #(int Z(G) cap Z^N),
  (2) |V(F)| = 2^d * #{c in (Z/2)^N : c + 2Z^N meets int Z(G)},
where Z(G) = sum_j [0, g_j] (zonotope).  Interior membership is tested with the facet description of the
zonotope (exact integer arithmetic).  All arithmetic is exact (integers / Fractions).
"""
import itertools
import random
import sys
from fractions import Fraction
from math import gcd

from signs1d import patterns


def kernel_basis_1d(a):
    """Unimodular column reduction of the row (a_1..a_n): returns N x n basis of the kernel lattice."""
    n = len(a)
    row = list(a)
    U = [[int(i == j) for j in range(n)] for i in range(n)]  # columns of U: U[:, j]
    # Euclid on columns
    while sum(1 for x in row if x != 0) > 1:
        nz = [j for j in range(n) if row[j] != 0]
        p = min(nz, key=lambda j: abs(row[j]))
        for j in nz:
            if j != p:
                q = row[j] // row[p]
                row[j] -= q * row[p]
                for i in range(n):
                    U[i][j] -= q * U[i][p]
    p = [j for j in range(n) if row[j] != 0][0]
    assert abs(row[p]) == 1, "gcd must be 1"
    basis = [[U[i][j] for i in range(n)] for j in range(n) if j != p]
    for b in basis:
        assert sum(bi * ai for bi, ai in zip(b, a)) == 0
    return basis


def lll(B, delta=Fraction(3, 4)):
    B = [list(b) for b in B]
    m = len(B)

    def dot(u, v):
        return sum(x * y for x, y in zip(u, v))

    def gso(B):
        Bs, mu = [], [[Fraction(0)] * m for _ in range(m)]
        for i in range(m):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = dot(B[i], Bs[j]) / dot(Bs[j], Bs[j])
                v = [vi - mu[i][j] * bj for vi, bj in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu

    Bs, mu = gso(B)
    k = 1
    while k < m:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                B[k] = [x - q * y for x, y in zip(B[k], B[j])]
                Bs, mu = gso(B)
        if dot(Bs[k], Bs[k]) >= (delta - mu[k][k - 1] ** 2) * dot(Bs[k - 1], Bs[k - 1]):
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            Bs, mu = gso(B)
            k = max(k - 1, 1)
    return B


def det_int(M):
    M = [[Fraction(x) for x in row] for row in M]
    n = len(M)
    det = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]
            det = -det
        det *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return int(det)


def facet_normals(cols, N):
    """Primitive integer normals of hyperplanes spanned by (N-1)-subsets of generators."""
    normals = set()
    for S in itertools.combinations(range(len(cols)), N - 1):
        # normal via cofactors: y_i = det of matrix with rows cols[S] and e_i
        y = []
        for i in range(N):
            M = [cols[s] for s in S] + [[int(k == i) for k in range(N)]]
            y.append(det_int(M))
        if any(y):
            g = 0
            for v in y:
                g = gcd(g, abs(v))
            y = tuple(v // g for v in y)
            if tuple(-v for v in y) not in normals:
                normals.add(y)
    return list(normals)


def interior_points(cols, N):
    normals = facet_normals(cols, N)
    bounds = []
    for y in normals:
        vals = [sum(yi * ci for yi, ci in zip(y, c)) for c in cols]
        bounds.append((y, sum(min(0, v) for v in vals), sum(max(0, v) for v in vals)))
    lo = [sum(min(0, c[i]) for c in cols) for i in range(N)]
    hi = [sum(max(0, c[i]) for c in cols) for i in range(N)]
    pts = []
    for x in itertools.product(*[range(l, h + 1) for l, h in zip(lo, hi)]):
        if all(mn < sum(yi * xi for yi, xi in zip(y, x)) < mx for y, mn, mx in bounds):
            pts.append(x)
    return pts


def chambers_1d(a):
    bps = set()
    for x in a:
        for k in range(2 * x):
            g = gcd(k, 2 * x)
            bps.add((k // g, 2 * x // g))
    return len(bps)


def check(a):
    n = len(a)
    N = n - 1
    G = lll(kernel_basis_1d(a))
    cols = [[G[i][j] for i in range(N)] for j in range(n)]
    pts = interior_points(cols, N)
    classes = {tuple(v % 2 for v in p) for p in pts}
    V = len(patterns(a))
    ch = chambers_1d(a)
    ok = (ch == 2 * len(pts)) and (V == 2 * len(classes))
    return ok, V, 2 * len(classes), ch, 2 * len(pts)


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    tests = [[1, 2], [1, 3], [1, 2, 3], [1, 2, 3, 4], [2, 3, 5], [1, 3, 9, 27], [3, 5, 7, 11], [1, 2, 3, 4, 5]]
    for _ in range(12):
        n = rng.choice([3, 4, 5])
        while True:
            a = sorted(rng.sample(range(1, 14), n))
            g = 0
            for x in a:
                g = gcd(g, x)
            if g == 1:
                break
        tests.append(a)
    allok = True
    for a in tests:
        ok, V, V2, ch, ch2 = check(a)
        allok &= ok
        print(a, "ok" if ok else "MISMATCH", "|V| =", V, "Gale:", V2, " chambers =", ch, "Gale:", ch2)
    print("ALL OK" if allok else "FAILURE")
