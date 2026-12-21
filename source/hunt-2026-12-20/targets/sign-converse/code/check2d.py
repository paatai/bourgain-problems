"""Exact checks in rank d = 2 (all arithmetic in integers / Fractions).

For F = (f_1..f_n) in Z^2 generating Z^2 (pairwise non-parallel not required, but F must span R^2):
  * vertices of the arrangement {<f_j, theta> in pi Z} on T^2 (theta = 2 pi y, y in [0,1)^2),
  * patterns V(F): union over vertices of the patterns of the local sectors,
  * #cells = E - V (Euler characteristic of the torus), E = sum over vertices of #lines through the vertex,
and compares with
  (a) Theorem D:  #cells <= 2^d * sum_{|J|=d} |det F_J|,
  (b) Proposition G (Gale dual): #cells = 2^d #(int Z(G) cap Z^N), |V(F)| = 2^d #{parity classes met by int Z(G)}.
"""
import itertools
import random
import sys
from fractions import Fraction
from math import gcd

from gale_check import lll, interior_points


def frac_mod1(x):
    return x - (x.numerator // x.denominator)


def vertices(F):
    V = set()
    n = len(F)
    for i, j in itertools.combinations(range(n), 2):
        a, b = F[i], F[j]
        det = a[0] * b[1] - a[1] * b[0]
        if det == 0:
            continue
        # solve <a,y> = k/2 + p, <b,y> = l/2 + q ; enumerate y mod Z^2
        # solutions of [a;b] y in (1/2)Z^2 form (1/2)[a;b]^{-1} Z^2; enumerate representatives mod Z^2
        ad = abs(det)
        for k in range(2 * ad):
            for l in range(2 * ad):
                # y = [a;b]^{-1} (k/2, l/2)
                y0 = Fraction(b[1] * k - a[1] * l, 2 * det)
                y1 = Fraction(-b[0] * k + a[0] * l, 2 * det)
                V.add((frac_mod1(y0), frac_mod1(y1)))
    return V


def half_integer(x):
    return (2 * x).denominator == 1


def sign_at(f, y):
    t = frac_mod1(f[0] * y[0] + f[1] * y[1])
    if t == 0 or t == Fraction(1, 2):
        return 0
    return 1 if t < Fraction(1, 2) else -1


def angle_key(v):
    x, y = v
    half = 0 if (y > 0 or (y == 0 and x > 0)) else 1
    return half, Fraction(-x, 1) if y == 0 else None, v


def sort_by_angle(vecs):
    import functools

    def half(v):
        x, y = v
        return 0 if (y > 0 or (y == 0 and x > 0)) else 1

    def cmp(u, v):
        hu, hv = half(u), half(v)
        if hu != hv:
            return hu - hv
        cr = u[0] * v[1] - u[1] * v[0]
        return -1 if cr > 0 else (1 if cr < 0 else 0)

    return sorted(vecs, key=functools.cmp_to_key(cmp))


def patterns_and_cells(F):
    Vx = vertices(F)
    pats = set()
    E = 0
    for y in Vx:
        through = [j for j, f in enumerate(F) if half_integer(f[0] * y[0] + f[1] * y[1])]
        # distinct lines through y: families with parallel f give the same line
        dirs = {}
        for j in through:
            f = F[j]
            g = gcd(abs(f[0]), abs(f[1]))
            p = (f[0] // g, f[1] // g)
            if p < (0, 0) or (p[0] == 0 and p[1] < 0):
                p = (-p[0], -p[1])
            if p[0] < 0:
                p = (-p[0], -p[1])
            dirs[(-p[1], p[0])] = True
        E += len(dirs)
        rays = []
        for d in dirs:
            rays.append(d)
            rays.append((-d[0], -d[1]))
        rays = sort_by_angle(rays)
        base = [sign_at(f, y) for f in F]
        for r in range(len(rays)):
            u, v = rays[r], rays[(r + 1) % len(rays)]
            b = (u[0] + v[0], u[1] + v[1])
            pat = []
            for j, f in enumerate(F):
                if j in through:
                    m = 2 * (f[0] * y[0] + f[1] * y[1])
                    s = 1 if (m.numerator // m.denominator) % 2 == 0 else -1
                    sb = f[0] * b[0] + f[1] * b[1]
                    assert sb != 0
                    pat.append(s * (1 if sb > 0 else -1))
                else:
                    assert base[j] != 0
                    pat.append(base[j])
            pats.add(tuple(pat))
    cells = E - len(Vx)
    return pats, cells


def kernel_basis(F):
    """Basis of {k in Z^n : sum k_j f_j = 0} via unimodular column reduction of the 2 x n matrix."""
    n = len(F)
    rows = [[f[0] for f in F], [f[1] for f in F]]
    U = [[int(i == j) for j in range(n)] for i in range(n)]
    piv_cols = []
    for r in range(2):
        cols = [j for j in range(n) if j not in piv_cols]
        while sum(1 for j in cols if rows[r][j] != 0) > 1:
            nz = [j for j in cols if rows[r][j] != 0]
            p = min(nz, key=lambda j: abs(rows[r][j]))
            for j in nz:
                if j != p:
                    q = rows[r][j] // rows[r][p]
                    for rr in range(2):
                        rows[rr][j] -= q * rows[rr][p]
                    for i in range(n):
                        U[i][j] -= q * U[i][p]
        nz = [j for j in cols if rows[r][j] != 0]
        piv_cols.append(nz[0])
    basis = [[U[i][j] for i in range(n)] for j in range(n) if j not in piv_cols]
    for bvec in basis:
        for r in range(2):
            assert sum(bvec[j] * F[j][r] for j in range(n)) == 0
    return basis


def check(F):
    n = len(F)
    pats, cells = patterns_and_cells(F)
    vol = sum(abs(F[i][0] * F[j][1] - F[i][1] * F[j][0]) for i, j in itertools.combinations(range(n), 2))
    N = n - 2
    G = lll(kernel_basis(F))
    cols = [[G[i][j] for i in range(N)] for j in range(n)]
    pts = interior_points(cols, N)
    classes = {tuple(v % 2 for v in p) for p in pts}
    okD = cells <= 4 * vol
    okG = (cells == 4 * len(pts)) and (len(pats) == 4 * len(classes))
    return okD, okG, len(pats), cells, 4 * vol, 4 * len(pts), 4 * len(classes)


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    tests = [[(1, 0), (0, 1), (1, 1)], [(1, 0), (0, 1), (1, 1), (1, -1)], [(1, 0), (0, 1), (1, 2), (2, 1)],
             [(1, 0), (0, 1), (1, 1), (1, 2), (2, 1)], [(1, 0), (2, 0), (0, 1)], [(1, 0), (0, 1), (3, 1), (1, 3)]]
    while len(tests) < 26:
        n = rng.choice([3, 4, 5])
        F = [(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)]
        if any(f == (0, 0) for f in F) or len(set(F)) < n:
            continue
        if any(F[i] == (-F[j][0], -F[j][1]) for i in range(n) for j in range(n)):
            continue
        # must generate Z^2: gcd of 2x2 minors = 1
        g = 0
        for i, j in itertools.combinations(range(n), 2):
            g = gcd(g, abs(F[i][0] * F[j][1] - F[i][1] * F[j][0]))
        if g != 1:
            continue
        tests.append(F)
    allok = True
    for F in tests:
        g = 0
        for i, j in itertools.combinations(range(len(F)), 2):
            g = gcd(g, abs(F[i][0] * F[j][1] - F[i][1] * F[j][0]))
        if g != 1:
            print(F, "skipped (does not generate Z^2)")
            continue
        okD, okG, V, cells, bound, galecells, galeV = check(F)
        allok &= okD and okG
        print(F, "|V| =", V, "Gale:", galeV, " cells =", cells, "Gale:", galecells, " 4*vol(Z(F)) =", bound,
              "OK" if okD and okG else "FAIL")
    print("ALL OK" if allok else "FAILURE")
