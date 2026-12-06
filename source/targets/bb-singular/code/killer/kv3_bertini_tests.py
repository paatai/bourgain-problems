"""KILLER: symbolic tests of the Bertini / transversality steps of T1 in small cases (sympy, exact).

Certificate used for absolute irreducibility AND reducedness of f = det|_V (a form of degree n in d variables):
  find a rational 3-dim W inside V such that f|_W is a smooth plane curve (Jacobian ideal has no projective zero);
  a smooth plane curve is irreducible and reduced over C, and a factorization f = p q (or a square factor) of f|_V
  would restrict to one of f|_W.  For d = 3, W = V.
Smoothness test: Groebner basis (grevlex) of the partial derivatives; the projective zero set is empty iff for every
variable some leading monomial is a pure power of it (affine zero set = {0}).

Tests:
 (1) random integer V in M_n, (n,d) = (2,3), (2,4), (3,3), (3,4): smooth (hence irreducible, reduced) sections.
 (2) special V satisfying (N):
     (a) R I + Skew_3 (d = 4): det|_V = t (t^2 + |s|^2), has a real linear factor (bad set is hit by U);
     (b) restriction of quaternion multiplication to two hyperplanes of H (n = 3, d = 4): real linear factor;
     (c) the certified n = 3 system of bb_certify_standalone.py: irreducible (smooth plane section exists);
     (d) generic V through a fixed rank-1 matrix X (n = 3, d = 4): the cubic surface is singular at X, but still
         irreducible (smooth plane section);
     (e) n = 2: every 3-dim (N)-space has nondegenerate det|_V (checked on random samples + one-line proof in KILLER.md).
 (3) ranks of the singular elements in the non-generated n = 6 octonion example vs the generated one (transversality).
"""
import os
import random
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)


def det_form(basis, t):
    M = sum((ti * Bi for ti, Bi in zip(t, basis)), sp.zeros(basis[0].rows, basis[0].cols))
    return sp.expand(M.det(method="berkowitz"))


def smooth_projective(f, vars_):
    J = [sp.diff(f, v) for v in vars_]
    G = sp.groebner(J, *vars_, order="grevlex")
    lms = [sp.Poly(g, *vars_).monoms(order="grevlex")[0] for g in G.exprs]
    pure = set()
    for m in lms:
        nz = [i for i, e in enumerate(m) if e > 0]
        if len(nz) == 1:
            pure.add(nz[0])
    return len(pure) == len(vars_)


def irreducible_by_plane_section(basis, rnd, tries=6):
    d = len(basis)
    s = sp.symbols("s0:3")
    for _ in range(tries):
        if d == 3:
            Wb = basis
        else:
            coeffs = [[rnd.randint(-3, 3) for _ in range(d)] for _ in range(3)]
            if sp.Matrix(coeffs).rank() < 3:
                continue
            Wb = [sum((c * B for c, B in zip(row, basis)), sp.zeros(basis[0].rows, basis[0].cols)) for row in coeffs]
        f = det_form(Wb, s)
        if f != 0 and smooth_projective(f, s):
            return True
        if d == 3:
            return False
    return False


def rand_int_matrix(n, rnd, lo=-3, hi=3):
    return sp.Matrix(n, n, lambda i, j: rnd.randint(lo, hi))


def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return [a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3, a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
            a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1, a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0]


if __name__ == "__main__":
    rnd = random.Random(72)
    print("(1) random V:")
    for (n, d, N) in [(2, 3, 20), (2, 4, 3), (3, 3, 20), (3, 4, 20)]:
        cnt = 0
        for _ in range(N):
            basis = [rand_int_matrix(n, rnd) for _ in range(d)]
            if sp.Matrix([list(B) for B in basis]).rank() < d:
                continue
            t = sp.symbols(f"t0:{d}")
            f = det_form(basis, t)
            ok = smooth_projective(f, t) if d <= 4 else False
            if not ok:
                ok = irreducible_by_plane_section(basis, rnd)
            cnt += ok
        print(f"   n={n}, d={d}: {cnt}/{N} random V have det|_V irreducible and reduced over C (smooth section)")

    print("(2a) V = R I + Skew_3:")
    t, a, b, c = sp.symbols("t a b c")
    M = sp.Matrix([[t, a, b], [-a, t, c], [-b, -c, t]])
    print("    det =", sp.factor(M.det()), "-> real linear factor t; (N) holds (V^perp = traceless symmetric)")

    print("(2b) quaternion multiplication restricted to hyperplanes U = <1,i,j>, W = <i,j,k> (n = 3, d = 4):")
    E = [[int(i == j) for j in range(4)] for i in range(4)]
    I, Jx = [0, 1, 2], [1, 2, 3]
    L = [sp.Matrix(3, 3, lambda bb, aa: qmul(E[I[aa]], E[Jx[bb]])[s]) for s in range(4)]
    tt = sp.symbols("t0:4")
    f = det_form(L, tt)
    print("    det|_V =", sp.factor(f), "-> real linear factor")

    print("(2c) the certified n = 3 system of bb_certify_standalone.py:")
    import bb_certify_standalone as bb
    cap = {}
    orig = bb.singular_system

    def grab(Lm, n, rr, label):
        cap["L"] = Lm
        return orig(Lm, n, rr, label)

    bb.singular_system = grab
    bb.perturbed_restriction(bb.qmul, 4, [0, 1, 2], [1, 2, 3], 3)
    bb.singular_system = orig
    Lc = [sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in row] for row in Ls]) for Ls in cap["L"]]
    f = det_form(Lc, tt)
    print("    smooth cubic surface (irreducible, reduced):", smooth_projective(f, tt),
          "| factor over Q:", "irreducible" if len(sp.factor_list(f)[1]) == 1 and sp.factor_list(f)[1][0][1] == 1
          else sp.factor_list(f))

    print("(2d) generic V through a rank-1 matrix X (n = 3, d = 4):")
    for trial in range(5):
        u = sp.Matrix([rnd.randint(-3, 3) for _ in range(3)])
        v = sp.Matrix([rnd.randint(-3, 3) for _ in range(3)])
        X = u * v.T
        if X == sp.zeros(3, 3):
            continue
        basis = [X] + [rand_int_matrix(3, rnd) for _ in range(3)]
        f = det_form(basis, tt)
        sm = smooth_projective(f, tt)
        irr = irreducible_by_plane_section(basis, rnd)
        print(f"    trial {trial}: surface smooth: {sm} (expected False: singular at X); irreducible via smooth plane"
              f" section: {irr}")

    print("(2e) n = 2, d = 3, random V with (N) (V^perp spanned by an invertible matrix): det|_V nondegenerate?")
    cntN, cntND = 0, 0
    for _ in range(200):
        Mp = rand_int_matrix(2, rnd)
        if Mp.det() == 0:
            continue
        cntN += 1
        flat = sp.Matrix([list(Mp)])
        basis = [sp.Matrix(2, 2, list(v)) for v in flat.nullspace()]
        s3 = sp.symbols("s0:3")
        f = det_form(basis, s3)
        H = sp.hessian(f, s3)
        cntND += (H.det() != 0)
    print(f"    {cntND}/{cntN} nondegenerate")

    print("(3) ranks of singular elements, n = 6 octonion restrictions (own Fano table):")
    import kv2_own_constructions as k2
    for (Ii, Jj, lab) in [([0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5], "non-generated U=W"),
                          ([0, 1, 2, 3, 4, 5], [0, 1, 3, 4, 5, 6], "generated")]:
        Ub, Wb = k2.coord_basis(Ii), k2.coord_basis(Jj)
        Ls = k2.system(Ub, Wb)
        ranks = []
        r2 = random.Random(5)
        for _ in range(40):
            xi = sp.Matrix([r2.randint(-5, 5) for _ in range(6)])
            if xi == sp.zeros(6, 1):
                continue
            Mx = sp.Matrix.hstack(*[Ls[s] * xi for s in range(8)])
            for cvec in Mx.nullspace():
                ranks.append(k2.Lc(Ls, list(cvec)).rank())
        print(f"    {lab}: ranks of singular elements found from 40 random kernels: {sorted(set(ranks))}")
