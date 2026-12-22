#!/usr/bin/env python3
"""Exact check (Gaussian rationals, no floating point) of the algebra of Section 3 and Step 3 of
CONSTRUCTOR4-frozen-1350.md: two tangential modes, two normal modes, non-diagonal Hermitian Q(y), twisted h(y).

A function is a dictionary (k1,k2,a1,a2,b1,b2) -> jet (c, dc/dy1, dc/dy2) at a rational point y; the monomial is
e^{i k.th} z^a zt^b.  First derivatives in y are carried exactly, so {G,F} can be computed exactly at the point.
"""
import itertools
import random
import sympy as sp
from sympy import QQ_I

random.seed(218)
I = QQ_I(0, 1)
ONE = QQ_I(1, 0)
ZERO = QQ_I(0, 0)


def rat():
    return QQ_I(sp.QQ(random.randint(-9, 9), random.randint(1, 5)), sp.QQ(random.randint(-9, 9), random.randint(1, 5)))


def rr():
    return QQ_I(sp.QQ(random.randint(-9, 9), random.randint(1, 5)), 0)


def cj(c):
    return QQ_I(c.x, -c.y)


# ---- jets ----
def jadd(a, b): return tuple(x + y for x, y in zip(a, b))
def jmul(a, b): return (a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[0] * b[2] + a[2] * b[0])
def jsc(s, a): return tuple(s * x for x in a)
def jcj(a): return tuple(cj(x) for x in a)


J0 = (ZERO, ZERO, ZERO)

# ---- functions ----
def fadd(*fs):
    out = {}
    for f in fs:
        for m, c in f.items():
            out[m] = jadd(out.get(m, J0), c)
    return {m: c for m, c in out.items() if any(x != ZERO for x in c)}


def fsc(s, f): return {m: jsc(s, c) for m, c in f.items()}


def fconj(f):
    return {(-m[0], -m[1], m[4], m[5], m[2], m[3]): jcj(c) for m, c in f.items()}


def dd(m, i):  # lower exponent i by one
    m = list(m); m[i] -= 1; return tuple(m)


def bracket(G, F):
    """value (no y-derivatives) of {G,F} = sum_s (G_th F_y - G_y F_th) - i sum_n (G_z F_zt - G_zt F_z)"""
    out = {}
    for mg, cg in G.items():
        for mf, cf in F.items():
            tot = tuple(a + b for a, b in zip(mg, mf))
            v = ZERO
            for s in range(2):
                v += I * QQ_I(mg[s], 0) * cg[0] * cf[1 + s] - cg[1 + s] * I * QQ_I(mf[s], 0) * cf[0]
            if v != ZERO:
                out[tot] = out.get(tot, ZERO) + v
            for n in range(2):
                w = QQ_I(mg[2 + n] * mf[4 + n] - mg[4 + n] * mf[2 + n], 0)
                if w != ZERO:
                    t = list(tot); t[2 + n] -= 1; t[4 + n] -= 1
                    t = tuple(t)
                    out[t] = out.get(t, ZERO) + (-I) * w * cg[0] * cf[0]
    return {m: c for m, c in out.items() if c != ZERO}


# ---- the data at a rational point y ----
def one_test(trial):
    y = [sp.QQ(random.randint(1, 9), 7), sp.QQ(random.randint(1, 9), 11)]
    ys = sp.symbols('y1 y2', real=True)

    def jet(expr):
        s = {ys[0]: y[0], ys[1]: y[1]}
        vals = [expr.subs(s), sp.diff(expr, ys[0]).subs(s), sp.diff(expr, ys[1]).subs(s)]
        return tuple(QQ_I.from_sympy(sp.expand(v)) for v in vals)

    R = lambda: sp.Rational(random.randint(-9, 9), random.randint(1, 6))
    h = 3 * ys[0] - sp.Rational(7, 3) * ys[1] + R() * ys[0] ** 2 + R() * ys[0] * ys[1] + R() * ys[1] ** 2 + R() * ys[0] ** 3
    off = (R() + sp.I * R()) * ys[0] + (R() + sp.I * R()) * ys[1] * ys[0] + R() + sp.I * R() + sp.Rational(1, 3)
    Q = [[R() + R() * ys[0] + R() * ys[1] ** 2, off], [sp.conjugate(off), R() + R() * ys[0] * ys[1]]]
    om = [jet(sp.diff(h, ys[s])) for s in range(2)]       # om_s and its y-derivatives (Hessian of h)
    hj = jet(h)
    Qj = [[jet(sp.expand(Q[n][m])) for m in range(2)] for n in range(2)]
    e = lambda n: tuple(1 if j == n else 0 for j in range(2))
    quad = lambda M: {(0, 0, *e(m), *e(n)): M[n][m] for n in range(2) for m in range(2)}
    N = fadd({(0,) * 6: hj}, quad(Qj))
    assert not fadd(N, fsc(-ONE, fconj(N))), "N real"
    # random real gauge invariant P of degree <= 4
    P = {}
    for a in itertools.product(range(3), repeat=4):
        if sum(a) > 4:
            continue
        for k1 in range(-2, 3):
            k2 = a[0] + a[1] - a[2] - a[3] - k1
            if abs(k2) > 3 or (sum(a) >= 3 and random.random() < 0.7):
                continue
            P[(k1, k2) + a] = (rat(), rat(), rat())
    P = fsc(QQ_I(sp.QQ(1, 2), 0), fadd(P, fconj(P)))
    assert not fadd(P, fsc(-ONE, fconj(P))), "P real"
    deg = lambda m: sum(m[2:])
    part = lambda j: {m: c for m, c in P.items() if deg(m) == j}
    k0low = [m for m in P if m[:2] == (0, 0) and deg(m) <= 2]
    assert all(m[2] + m[3] == m[4] + m[5] for m in k0low)
    # g, Qh
    g = P.get((0,) * 6, J0)
    Qh = [[P.get((0, 0, *e(m), *e(n)), J0) for m in range(2)] for n in range(2)]
    herm = all(Qh[n][m] == jcj(Qh[m][n]) for n in range(2) for m in range(2))
    assert herm and g == jcj(g)
    Nh = fadd({(0,) * 6: g}, quad(Qh))
    ks = sorted({m[:2] for m in P if m[:2] != (0, 0)})

    def kom(k): return jadd(jsc(QQ_I(k[0], 0), om[0]), jsc(QQ_I(k[1], 0), om[1]))

    def solve_jet(L, b):
        """solve L x = b for jets: L0 x0 = b0, L0 x_s = b_s - L_s x0"""
        n = len(b)
        from sympy.polys.matrices import DomainMatrix
        mats = [DomainMatrix([[L[i][j][t] for j in range(n)] for i in range(n)], (n, n), QQ_I) for t in range(3)]
        vec = [DomainMatrix([[b[i][t]] for i in range(n)], (n, 1), QQ_I) for t in range(3)]
        inv = mats[0].inv()
        x0 = inv * vec[0]
        x1 = inv * (vec[1] - mats[1] * x0)
        x2 = inv * (vec[2] - mats[2] * x0)
        ex = [x.to_dense().rep.to_list() if hasattr(x.to_dense().rep, 'to_list') else x.to_dense().rep for x in (x0, x1, x2)]
        return [tuple(ex[t][i][0] for t in range(3)) for i in range(n)]

    F0, F1, F2 = {}, {}, {}
    for k in ks:
        c = P.get((*k, 0, 0, 0, 0))
        if c:
            F0[(*k, 0, 0, 0, 0)] = solve_jet([[jsc(I, kom(k))]], [c])[0]
    dl = lambda i, j, c: c if i == j else J0
    for k in ks:
        p = [P.get((*k, *e(n), 0, 0), J0) for n in range(2)]
        pt = [P.get((*k, 0, 0, *e(n)), J0) for n in range(2)]
        if any(x != J0 for x in p):      # L_1 = k.om - Q^T
            f = solve_jet([[jadd(dl(i, j, kom(k)), jsc(-ONE, Qj[j][i])) for j in range(2)] for i in range(2)], [jsc(-I, x) for x in p])
            for n in range(2): F1[(*k, *e(n), 0, 0)] = f[n]
        if any(x != J0 for x in pt):     # L_2 = k.om + Q
            f = solve_jet([[jadd(dl(i, j, kom(k)), Qj[i][j]) for j in range(2)] for i in range(2)], [jsc(-I, x) for x in pt])
            for n in range(2): F1[(*k, 0, 0, *e(n))] = f[n]
    # P' = P2 - sum_s <zt,(dQ/dy_s)z> dF0/dth_s ; as jets we need the y-derivative of dQ/dy_s: take it symbolically
    dQ = [[[jet(sp.expand(sp.diff(Q[n][m], ys[s]))) for m in range(2)] for n in range(2)] for s in range(2)]

    def times_quad(s, F):
        out = {}
        for mm, c in F.items():
            cth = jsc(I * QQ_I(mm[s], 0), c)
            for n in range(2):
                for m in range(2):
                    t = list(mm); t[2 + m] += 1; t[4 + n] += 1
                    t = tuple(t)
                    out[t] = jadd(out.get(t, J0), jmul(cth, dQ[s][n][m]))
        return out
    Pp = fadd(part(2), *[fsc(-ONE, times_quad(s, F0)) for s in range(2)])
    assert not [m for m in times_quad(0, F0) if m[:2] == (0, 0)], "added term has no k = 0 part"
    idx = [(0, 0), (0, 1), (1, 0), (1, 1)]
    two = QQ_I(2, 0)
    for k in ks:
        A = [[None] * 2 for _ in range(2)]; B = [[None] * 2 for _ in range(2)]; C = [[None] * 2 for _ in range(2)]
        for n in range(2):
            for m in range(2):
                en, em = e(n), e(m)
                s2 = tuple(x + y_ for x, y_ in zip(en, em))
                fac = two if n == m else ONE
                A[n][m] = jsc(fac, Pp.get((*k, *s2, 0, 0), J0))      # d^2/dz_n dz_m
                C[n][m] = jsc(fac, Pp.get((*k, 0, 0, *s2), J0))
                B[n][m] = Pp.get((*k, *em, *en), J0)                  # zt_n B_nm z_m
        kk = kom(k)

        def op(left, right, RHS):
            """solve kk X + left*X + X*right = -i RHS, X indexed by idx"""
            L = [[J0] * 4 for _ in range(4)]
            for a, (n, m) in enumerate(idx):
                for b, (n2, m2) in enumerate(idx):
                    v = J0
                    if (n, m) == (n2, m2): v = jadd(v, kk)
                    if m == m2: v = jadd(v, left[n][n2])
                    if n == n2: v = jadd(v, right[m2][m])
                    L[a][b] = v
            x = solve_jet(L, [jsc(-I, RHS[n][m]) for n, m in idx])
            return [[x[0], x[1]], [x[2], x[3]]]
        T = lambda M: [[M[j][i] for j in range(2)] for i in range(2)]
        neg = lambda M: [[jsc(-ONE, c) for c in r] for r in M]
        half = QQ_I(sp.QQ(1, 2), 0)
        if any(c != J0 for r in A for c in r):
            X = op(neg(T(Qj)), neg(Qj), A)            # L_4
            assert X[0][1] == X[1][0]
            for n, m in idx:
                key = (*k, *tuple(a + b for a, b in zip(e(n), e(m))), 0, 0)
                F2[key] = jadd(F2.get(key, J0), jsc(half, X[n][m]))
        if any(c != J0 for r in C for c in r):
            X = op(Qj, T(Qj), C)                       # L_5
            assert X[0][1] == X[1][0]
            for n, m in idx:
                key = (*k, 0, 0, *tuple(a + b for a, b in zip(e(n), e(m))))
                F2[key] = jadd(F2.get(key, J0), jsc(half, X[n][m]))
        if any(c != J0 for r in B for c in r):
            X = op(Qj, neg(Qj), B)                     # L_3
            for n, m in idx:
                key = (*k, *e(m), *e(n))
                F2[key] = jadd(F2.get(key, J0), X[n][m])
    F = fadd(F0, F1, F2)
    assert not fadd(F, fsc(-ONE, fconj(F))), "F real"
    assert all(m[0] + m[1] == m[2] + m[3] - m[4] - m[5] for m in F), "F gauge invariant"
    val = lambda f: {m: c[0] for m, c in f.items() if c[0] != ZERO}
    lhs = bracket(N, F)
    Plow = fadd(part(0), part(1), part(2))
    Er = fadd(*[fsc(-ONE, times_quad(s, fadd(F1, F2))) for s in range(2)])
    diff = dict(lhs)
    for f, sg in ((Plow, 1), (Nh, -1), (Er, -1)):
        for m, c in val(f).items():
            diff[m] = diff.get(m, ZERO) + QQ_I(sg, 0) * c
    diff = {m: c for m, c in diff.items() if c != ZERO}
    degs_Er = sorted({deg(m) for m in Er})
    print(f"trial {trial}: |P| = {len(P)} terms, |F| = {len(F)} terms, k0 monomials of degree <= 2: {sorted(m[2:] for m in k0low)}")
    print(f"   Qh Hermitian: {herm};  F real and gauge invariant: True;  degrees in Er: {degs_Er};  terms left in (4.7): {len(diff)}")
    assert not diff and min(degs_Er) >= 3


# ---- the coordinates ----
q = sp.symbols('q1 q2 q3 q4'); qt = sp.symbols('qt1 qt2 qt3 qt4')
E = sp.symbols('E1 E2'); Y = sp.symbols('Y1 Y2', positive=True); z = sp.symbols('z1 z2'); zt = sp.symbols('zt1 zt2')
dth = lambda f, s: sp.I * E[s] * sp.diff(f, E[s])
brq = lambda G, F: sum(-sp.I * (sp.diff(G, q[n]) * sp.diff(F, qt[n]) - sp.diff(G, qt[n]) * sp.diff(F, q[n])) for n in range(4))
sub = {q[0]: sp.sqrt(Y[0]) / E[0], qt[0]: sp.sqrt(Y[0]) * E[0], q[1]: sp.sqrt(Y[1]) / E[1], qt[1]: sp.sqrt(Y[1]) * E[1],
       q[2]: z[0], qt[2]: zt[0], q[3]: z[1], qt[3]: zt[1]}
co = lambda f: sp.expand(f.subs(sub, simultaneous=True))
bY = lambda G, F: sum(dth(G, s) * sp.diff(F, Y[s]) - sp.diff(G, Y[s]) * dth(F, s) for s in range(2)) + \
    sum(-sp.I * (sp.diff(G, z[n]) * sp.diff(F, zt[n]) - sp.diff(G, zt[n]) * sp.diff(F, z[n])) for n in range(2))
tests = [(q[0] * qt[1] * q[2] * qt[3], q[1] ** 2 * qt[0] * qt[2]), (q[0] ** 2 * qt[0] * qt[2], qt[1] * q[3] * q[1] * qt[3]),
         (q[0] * qt[0], q[0] * qt[2]), (q[1] * qt[2] + q[2] * qt[1], q[1] ** 2 * qt[0] ** 2)]
ok = all(sp.simplify(co(brq(G, F)) - bY(co(G), co(F))) == 0 for G, F in tests)
print("bracket in (y,th,z,zt) equals bracket in (q,qt):", ok)
assert ok
for t in range(5):
    one_test(t)
print("ALL OK")
