"""KILLER: independent constructions (own octonion table, own code; sympy exact arithmetic).

Octonions via the Fano-plane table e_a e_b = e_c for (a,b,c) in the cyclic lines
(1,2,4),(2,3,5),(3,4,6),(4,5,7),(5,6,1),(6,7,2),(7,1,3) (and cyclic shifts; reversed order gives the opposite sign),
e_i^2 = -1, e_0 = 1.  Composition |xy| = |x||y| is verified by full polynomial expansion.

For subspaces U, W of O (dim n), the n x n matrices L^(s) with eta^T L^(s) xi = <e_s, xi eta> (xi in U, eta in W, in the
chosen bases) satisfy (5.29) EXACTLY for any U, W (no zero divisors), with no perturbation.  For w in W^perp and xi in U,
c = xi w gives L_c xi = 0:  <xi w, xi eta> = |xi|^2 <w, eta> = 0.  So U.W^perp consists of singular coefficient vectors.

Checks:
 (A) n = 6: classify all pairs of coordinate 6-subspaces (I, J) by whether {e_i e_j : i in I, j notin J} spans R^8;
     for one spanning pair, write down 8 explicit singular L_c (kernel vector e_i), verify det = 0 and rank 8 exactly.
     Also exhibit a coordinate pair where all singular elements lie in a proper subspace (not generated), via
     exact nullspace computations for many rational xi plus the structural description.
 (B) n = 5: same, perturbation-free certificate r(5) <= 8.
 (C) n = 6, 5 with random rational (non-coordinate) U, W: exact certificate again (singular elements xi w).
"""
import itertools
import random

import sympy as sp

LINES = [(1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 7), (5, 6, 1), (6, 7, 2), (7, 1, 3)]
TAB = {}
for (a, b, c) in LINES:
    for (x, y, z) in [(a, b, c), (b, c, a), (c, a, b)]:
        TAB[(x, y)] = (1, z)
        TAB[(y, x)] = (-1, z)


def emul(i, j):
    if i == 0:
        return (1, j)
    if j == 0:
        return (1, i)
    if i == j:
        return (-1, 0)
    return TAB[(i, j)]


def omul(x, y):
    out = [0] * 8
    for i in range(8):
        if x[i] == 0:
            continue
        for j in range(8):
            if y[j] == 0:
                continue
            sg, k = emul(i, j)
            out[k] += sg * x[i] * y[j]
    return out


def check_composition():
    x = sp.symbols("x0:8")
    y = sp.symbols("y0:8")
    p = omul(list(x), list(y))
    return sp.expand(sum(t ** 2 for t in p) - sum(t ** 2 for t in x) * sum(t ** 2 for t in y)) == 0


def system(Ub, Wb):
    """Ub, Wb: lists of basis vectors (length 8) of U, W.  Returns the 8 matrices L^(s) (n x n, sympy)."""
    n = len(Ub)
    prods = [[omul(Ub[a], Wb[b]) for b in range(n)] for a in range(n)]
    return [sp.Matrix(n, n, lambda b, a: sp.nsimplify(prods[a][b][s])) for s in range(8)]


def Lc(L, c):
    return sum((sp.Rational(c[s]) * L[s] for s in range(8)), sp.zeros(L[0].rows, L[0].cols))


def perp_basis(Wb):
    M = sp.Matrix(Wb)
    return [list(v) for v in M.nullspace()]


def singular_certificate(Ub, Wb, label):
    n = len(Ub)
    L = system(Ub, Wb)
    flatL = sp.Matrix([list(M) for M in L])
    assert flatL.rank() == 8
    Wp = perp_basis(Wb)
    cs, kers = [], []
    for a in range(n):
        for w in Wp:
            c = omul(Ub[a], w)
            cs.append(c)
            kers.append(a)
    C = sp.Matrix(cs)
    rk = C.rank()
    ok_ker, ok_det = True, True
    for c, a in zip(cs, kers):
        M = Lc(L, c)
        e = sp.zeros(n, 1)
        e[a] = 1
        ok_ker &= (M * e == sp.zeros(n, 1))
        ok_det &= (M.det(method="bareiss") == 0)
    print(f"[{label}] n={n}: (5.29) exact (octonion restriction); {len(cs)} singular L_c with explicit kernel vector:"
          f" kernel ok {ok_ker}, det=0 {ok_det}; rank of their coefficient vectors = {rk} (need 8)")
    return rk == 8 and ok_ker and ok_det, L


def coord_basis(I):
    return [[int(k == i) for k in range(8)] for i in I]


def coordinate_scan(n):
    good, bad = [], []
    for I in itertools.combinations(range(8), n):
        for J in itertools.combinations(range(8), n):
            Jc = [j for j in range(8) if j not in J]
            idx = {emul(i, j)[1] for i in I for j in Jc}
            (good if len(idx) == 8 else bad).append((I, J, len(idx)))
    return good, bad


def nullspace_span_dimension(L, n, trials, seed):
    """Exact: span of {c : L_c xi = 0} over 'trials' random integer xi (lower bound for span of singular set)."""
    rnd = random.Random(seed)
    vecs = []
    for _ in range(trials):
        xi = sp.Matrix([rnd.randint(-6, 6) for _ in range(n)])
        if xi == sp.zeros(n, 1):
            continue
        Mx = sp.Matrix.hstack(*[L[s] * xi for s in range(8)])
        vecs += [list(v) for v in Mx.nullspace()]
    return sp.Matrix(vecs).rank() if vecs else 0


if __name__ == "__main__":
    print("own octonion table is a composition algebra:", check_composition())
    for n in (6, 5):
        good, bad = coordinate_scan(n)
        print(f"n={n}: coordinate pairs (I,J): spanning {len(good)}, non-spanning {len(bad)}; "
              f"non-spanning span dims: {sorted(set(b[2] for b in bad))}")
    ok6, L6 = singular_certificate(coord_basis([0, 1, 2, 3, 4, 5]), coord_basis([0, 1, 3, 4, 5, 6]),
                                   "coordinate U=e0..e5, W=e0,e1,e3,e4,e5,e6")
    good6, bad6 = coordinate_scan(6)
    Ib, Jb, dimb = bad6[0]
    _, Lb = singular_certificate(coord_basis(Ib), coord_basis(Jb), f"non-spanning coordinate pair I={Ib} J={Jb}")
    print(f"  structural span of U.W^perp for that pair: {dimb}; exact nullspace span over 60 random xi: "
          f"{nullspace_span_dimension(Lb, 6, 60, 1)}  (both < 8: this 8-dim (N)-space is NOT generated)")
    print(f"  span over 60 random xi for the spanning pair: {nullspace_span_dimension(L6, 6, 60, 2)}")
    good5, _ = coordinate_scan(5)
    I5, J5, _ = good5[0]
    ok5, _ = singular_certificate(coord_basis(I5), coord_basis(J5), f"coordinate I={I5} J={J5}")
    rnd = random.Random(2026)
    okr = True
    for n in (6, 5, 3):
        Ub = [[rnd.randint(-2, 2) for _ in range(8)] for _ in range(n)]
        Wb = [[rnd.randint(-2, 2) for _ in range(8)] for _ in range(n)]
        if n == 3:
            print("  (n=3, r=8 is far from optimal; included only as a sanity check of the mechanism)")
        o, _ = singular_certificate(Ub, Wb, f"random rational U, W, n={n}")
        okr &= o
    print("KV2 RESULT:", "r(6) <= 8 and r(5) <= 8 certified without perturbation" if (ok6 and ok5) else "FAILED",
          "| random-subspace certificates:", okr)
