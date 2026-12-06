#!/usr/bin/env python3
"""
AUDITOR1 (bb-singular): independent exact checks of the algebraic facts used in ALT.md.

Nothing is imported from code/alt; the octonion product, the spaces V_n(eps) and the
witnesses of ALT.md Sec. 6.6 are rebuilt from the formulas written in ALT.md.
Exact arithmetic (sympy Rational / polynomial identities) unless a line says NUMERICAL.

Checks:
  C1  (F5)  rank n-1  =>  adj M = c xi eta^T, c != 0;  d/dt det(M+tX)|_0 = c eta^T X xi.
      rank <= n-2  =>  adj M = 0 (so Lemma 5 needs rank exactly n-1; Lemma 7 is not decorative).
  C2  (F6)  det(X + u v^T) = det X + v^T adj(X) u  (symbolic, n = 2, 3, 4).
  C3  Hopf-Stiefel numbers n o n for n = 2..20 and the values quoted in ALT Cor. 11.
  C4  Cayley-Dickson conventions of ALT Sec. 6.6(b) (e1e2=e3, e1e4=e5, e1e6=-e7, e2e1=-e3),
      composition identity, cross-product norm identity, alternating 3-form.
  C5  ALT Sec. 6.6(b): V_n(eps), n = 3..7: (a) dimension and rank of C_{e1}; (b) M = C_{e1},
      Y = C_{e2} + eps(I - E11), det Y as a polynomial in eps; (c) (N) fails at eps = +-2.
  C6  ALT Sec. 6.6(d): the n = 6 witness (M, Y) of V_6(1/2).
  C7  ALT Sec. 6.6(a): det(L_x + t E11) = |x|^n + t |x|^(n-2) Re x.
  C8  ALT Lemma 3 (add one rank-one matrix) on concrete (N)-spaces.
  C9  ALT Sec. 6.4 criterion (dim V = n+1) versus a direct (S) computation.
  C10 9#9 = 16: normed [9,16,16] map Gamma(r,u) = [[r, L_u],[L_ubar, -r]] (Hurwitz-Radon) plus
      Hopf-Stiefel 9 o 9 = 16; hence r(9) = 16 once T1 holds.
  C11 The Sec. 6.4 criterion needs (N) for "only if": span(E11, E22, E12) in M_2 is spanned by
      singular elements but its maximal minors are linearly dependent.
"""
import random
import sys
from sympy import Matrix, Rational, symbols, expand, eye, zeros, binomial, Poly, factor

random.seed(1729)
ALL = []


def report(tag, ok, extra=''):
    ALL.append(bool(ok))
    print('%-6s %-5s %s' % (tag, 'OK' if ok else 'FAIL', extra))
    sys.stdout.flush()


def rand_mat(n, lo=-4, hi=4):
    return Matrix(n, n, lambda i, j: random.randint(lo, hi))


def rand_gl(n):
    while True:
        P = rand_mat(n)
        if P.det() != 0:
            return P


def diag01(n, r):
    return Matrix.diag(*([1] * r + [0] * (n - r)))


def null1(X):
    ns = X.nullspace()
    assert len(ns) == 1, len(ns)
    return ns[0]


# ------------------------------------------------------------------ C1, C2
def check_F5():
    t = symbols('t')
    ok_all = True
    for n in range(2, 8):
        for _ in range(4):
            M = rand_gl(n) * diag01(n, n - 1) * rand_gl(n)
            xi, eta = null1(M), null1(M.T)
            Ad = M.adjugate()
            i, j = next((i, j) for i in range(n) for j in range(n) if xi[i] * eta[j] != 0)
            c = Ad[i, j] / (xi[i] * eta[j])
            ok = c != 0 and Ad == c * xi * eta.T
            X = rand_mat(n)
            p = expand((M + t * X).det())
            P = Poly(p, t)
            ok = ok and P.coeff_monomial(1) == 0
            ok = ok and P.coeff_monomial(t) == (Ad * X).trace() == c * (eta.T * X * xi)[0, 0]
            ok_all &= ok
        for r in range(0, n - 1):
            M = rand_gl(n) * diag01(n, r) * rand_gl(n)
            ok_all &= M.adjugate() == zeros(n, n)
        X, Y = rand_mat(n), rand_mat(n)
        P = Poly(expand((X + t * Y).det()), t)
        ok_all &= P.coeff_monomial(1) == X.det() and P.coeff_monomial(t) == (X.adjugate() * Y).trace()
    report('C1', ok_all, '(F4) for random X; (F5) for rank n-1, n=2..7; adj = 0 for rank <= n-2')


def check_F6():
    ok = True
    for n in (2, 3, 4):
        X = Matrix(n, n, symbols('x0:%d' % (n * n)))
        u = Matrix(symbols('u0:%d' % n))
        v = Matrix(symbols('v0:%d' % n))
        lhs = (X + u * v.T).det(method='berkowitz')
        rhs = X.det(method='berkowitz') + (v.T * X.adjugate() * u)[0, 0]
        ok &= expand(lhs - rhs) == 0
    report('C2', ok, '(F6) matrix determinant lemma, symbolic n=2,3,4')


# ------------------------------------------------------------------ C3
def hopf_stiefel(n):
    k = n
    while True:
        if all(binomial(k, i) % 2 == 0 for i in range(k - n + 1, n)):
            return k
        k += 1


def check_HS():
    table = {n: hopf_stiefel(n) for n in range(2, 21)}
    print('       Hopf-Stiefel n o n, n=2..20:', table)
    ok = all(table[n] == v for n, v in {2: 2, 3: 4, 4: 4, 5: 8, 6: 8, 7: 8, 8: 8, 9: 16}.items())
    # ALT Cor. 11: k = 7 fails for n = 5, 6, 7 via binom(7,3), binom(7,2), binom(7,1)
    ok &= binomial(7, 3) == 35 and binomial(7, 2) == 21 and binomial(7, 1) == 7 and binomial(3, 1) == 3
    report('C3', ok, 'Hopf-Stiefel values used in ALT Cor. 11 (3->4; 5,6,7->8; 9->16)')
    return table


# ------------------------------------------------------------------ octonions
def conj(x):
    return [x[0]] + [-a for a in x[1:]] if len(x) > 1 else [x[0]]


def cd(x, y):
    """(a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)), recursively R -> C -> H -> O."""
    if len(x) == 1:
        return [x[0] * y[0]]
    h = len(x) // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    t1, t2 = cd(a, c), cd(conj(d), b)
    t3, t4 = cd(d, a), cd(b, conj(c))
    return [p - q for p, q in zip(t1, t2)] + [p + q for p, q in zip(t3, t4)]


def conj_cd(x):
    if len(x) == 1:
        return [x[0]]
    h = len(x) // 2
    return conj_cd(x[:h]) + [-a for a in x[h:]]


def e(i, d=8):
    v = [0] * d
    v[i] = 1
    return v


def cross(x, y):
    """cross product on Im O: x x y = Im(xy) for imaginary x, y."""
    p = cd(x, y)
    return [0] + p[1:]


def check_octonions():
    ok = conj_cd(e(1)) == [0, -1, 0, 0, 0, 0, 0, 0]
    ok &= cd(e(1), e(2)) == e(3) and cd(e(1), e(4)) == e(5)
    ok &= cd(e(1), e(6)) == [-a for a in e(7)] and cd(e(2), e(1)) == [-a for a in e(3)]
    xs, ys, zs = symbols('x0:8'), symbols('y0:8'), symbols('z0:8')
    p = cd(list(xs), list(ys))
    ok &= expand(sum(a * a for a in p) - sum(a * a for a in xs) * sum(b * b for b in ys)) == 0
    xi = [0] + list(xs[1:])
    yi = [0] + list(ys[1:])
    zi = [0] + list(zs[1:])
    c = cross(xi, yi)
    dot = sum(a * b for a, b in zip(xi, yi))
    ok &= expand(sum(a * a for a in c) - sum(a * a for a in xi) * sum(b * b for b in yi) + dot ** 2) == 0
    phi = lambda a, b, cc: expand(sum(s * t for s, t in zip(cross(a, b), cc)))
    ok &= expand(phi(xi, yi, zi) + phi(yi, xi, zi)) == 0 and expand(phi(xi, yi, zi) - phi(yi, zi, xi)) == 0
    report('C4', ok, 'CD labels e1e2=e3, e1e4=e5, e1e6=-e7, e2e1=-e3; |xy|=|x||y|; |x x y|^2; 3-form alternating')


# ------------------------------------------------------------------ V_n(eps)
def C_s(s, n):
    """eta^T C_s xi = <s, xi x eta>, xi, eta in W = span(e_1..e_n)."""
    M = zeros(n, n)
    for i in range(n):
        for j in range(n):
            M[i, j] = sum(a * b for a, b in zip(s, cross(e(j + 1), e(i + 1))))
    return M


def E11(n):
    M = zeros(n, n)
    M[0, 0] = 1
    return M


def Vn_basis(n, eps):
    """basis (a=1), (s=e_1), ..., (s=e_7) of V_n(eps) = {a I + C_s - eps s_2 E11}."""
    b = [eye(n)]
    for k in range(1, 8):
        X = C_s(e(k), n)
        if k == 2:
            X = X - eps * E11(n)
        b.append(X)
    return b


def span_rank(mats):
    return Matrix([list(X) for X in mats]).rank()


def in_span(X, mats):
    return span_rank(mats + [X]) == span_rank(mats)


def check_Vn():
    epsS = symbols('epsilon')
    ok = True
    for n in range(3, 8):
        b = Vn_basis(n, Rational(1, 2))
        dim = span_rank(b)
        # ALT states dim 4 (n = 3) and 8 (n >= 5); n = 4 gives 7 (e_4 is no cross product inside W)
        ok &= dim == {3: 4, 4: 7}.get(n, 8)
        M = C_s(e(1), n)
        rk = M.rank()
        ok &= rk == (n - 1 if n in (3, 5, 7) else n - 2)
        print('       n=%d: dim V_n(1/2) = %d, rank C_{e1} = %d' % (n, dim, rk))
    report('C5a', ok, 'dim V_n(1/2) = 4,7,8,8,8 (n=3..7); rank C_{e1} = n-1 for n=3,5,7 and n-2 for n=4,6')
    ok = True
    for n in (3, 5, 7):
        Y = C_s(e(2), n) + epsS * (eye(n) - E11(n))
        dY = factor(Y.det())
        M = C_s(e(1), n)
        xi, eta = null1(M), null1(M.T)
        e1 = Matrix(e(0, n))
        ok &= span_rank([xi, e1]) == 1 and span_rank([eta, e1]) == 1
        ok &= Y[0, 0] == 0
        for eps in (Rational(1, 2), Rational(-3, 2), Rational(19, 10), Rational(1, 1000)):
            b = Vn_basis(n, eps)
            Yv = C_s(e(2), n) + eps * (eye(n) - E11(n))
            ok &= in_span(Yv, b) and in_span(M, b) and Yv.det() != 0 and (eta.T * Yv * xi)[0, 0] == 0
        print('       n=%d: det(C_{e2} + eps(I - E11)) = %s' % (n, dY))
    report('C5b', ok, 'n=3,5,7: M = C_{e1} has ker = coker = R e1; Y in T_M, Y invertible for eps in {1/2,-3/2,19/10,1/1000}')
    ok = True
    # (N) fails at eps = 2 and eps = -2: explicit (xi, eta) killed by every basis element
    for n in range(3, 8):
        for eps, xi, eta in ((2, [1, 0, 1], [1, 0, -1]), (-2, [1, 0, -1], [1, 0, 1])):
            xi = Matrix(xi + [0] * (n - 3))
            eta = Matrix(eta + [0] * (n - 3))
            ok &= all((eta.T * X * xi)[0, 0] == 0 for X in Vn_basis(n, eps))
    report('C5c', ok, '(N) fails for V_n(+-2), n=3..7, at xi = e1 +- e3, eta = e1 -+ e3 (range |eps| < 2 is sharp)')


def check_n6_witness():
    n = 6
    eps = Rational(1, 2)
    b = Vn_basis(n, eps)
    s16 = [0, 1, 1, 1, 1, 1, 1, 0]
    M = eps * E11(n) - C_s(s16, n)
    Y = M - C_s(e(7), n)
    M_alt = Matrix([[Rational(1, 2), 1, -1, 1, -1, 0], [-1, 0, 1, 1, 0, -1], [1, -1, 0, 0, -1, 1],
                    [-1, -1, 0, 0, 1, 1], [1, 0, 1, -1, 0, -1], [0, 1, -1, -1, 1, 0]])
    Y_alt = Matrix([[Rational(1, 2), 1, -1, 1, -1, -1], [-1, 0, 1, 1, 1, -1], [1, -1, 0, 1, -1, 1],
                    [-1, -1, -1, 0, 1, 1], [1, -1, 1, -1, 0, -1], [1, 1, -1, -1, 1, 0]])
    xi, eta = null1(M), null1(M.T)
    w = Matrix([0, 1, 1, 0, 0, 1])
    ok = M == M_alt and Y == Y_alt and M.rank() == 5
    ok &= span_rank([xi, w]) == 1 and span_rank([eta, w]) == 1
    ok &= Y.det() == 49 and (w.T * Y * w)[0, 0] == 0
    ok &= in_span(M, b) and in_span(Y, b)
    # M is in V_6(1/2): a = 0, s = -(e1+...+e6): C_s - eps s_2 E11 = -C_{e1+..+e6} + eps E11
    report('C6', ok, 'n=6 witness of ALT 6.6(d): M, Y as printed, rank M = 5, ker = coker = R(0,1,1,0,0,1), '
                     'det Y = 49, eta^T Y xi = 0, M, Y in V_6(1/2)')


# ------------------------------------------------------------------ C7: {L_x} + R E11
def Lmat(x, d):
    return Matrix(d, d, lambda i, j: cd(list(x), e(j, d))[i])


def check_Lx():
    ok = True
    t = symbols('t')
    for d in (2, 4):
        xs = symbols('x0:%d' % d)
        L = Lmat(xs, d)
        nx = sum(a * a for a in xs)
        ok &= expand((L.T * L) - nx * eye(d)) == zeros(d, d)
        ok &= expand((L + t * E11(d)).det() - (nx ** (d // 2) + t * nx ** (d // 2 - 1) * xs[0])) == 0
    for _ in range(3):
        x = [Rational(random.randint(-5, 5), random.randint(1, 4)) for _ in range(8)]
        tt = Rational(random.randint(-5, 5), 3)
        L = Lmat(x, 8)
        nx = sum(a * a for a in x)
        ok &= (L + tt * E11(8)).det() == nx ** 4 + tt * nx ** 3 * x[0]
    report('C7', ok, 'det(L_x + t E11) = |x|^n + t|x|^(n-2) Re x (symbolic n=2,4; exact random points n=8)')


# ------------------------------------------------------------------ C8: Lemma 3
def singular_span_certificate(basis, n, tries=400):
    """exact: collect independent X in span(basis) with X xi = 0 for rational xi."""
    k = len(basis)
    found = []
    cands = [Matrix(e(i, n)) for i in range(n)]
    while len(cands) < tries:
        cands.append(Matrix([random.randint(-3, 3) for _ in range(n)]))
    for xi in cands:
        if xi == zeros(n, 1):
            continue
        EV = Matrix.hstack(*[B * xi for B in basis])
        for c in EV.nullspace():
            X = zeros(n, n)
            for ci, B in zip(c, basis):
                X += ci * B
            assert X * xi == zeros(n, 1)
            if span_rank(found + [X]) > len(found):
                found.append(X)
        if len(found) == k:
            return True
    return False


def check_lemma3():
    ok = True
    spaces = []
    for d in (2, 4, 8):
        spaces.append(('{L_x}, n=%d' % d, [Lmat(e(s, d), d) for s in range(d)], d))
    for n in (3, 5, 6, 7):
        b = [eye(n)] + [C_s(e(k), n) for k in range(1, 8)]
        b = [X for X in b if X != zeros(n, n)]
        spaces.append(('V_W, n=%d' % n, b, n))
    for name, V0, n in spaces:
        A = V0[0]
        assert A.det() != 0
        adjA = A.adjugate()
        u, v = None, None
        for i in range(n):
            for j in range(n):
                if adjA[j, i] != 0:
                    u, v = Matrix(e(i, n)), Matrix(e(j, n))
                    break
            if u is not None:
                break
        C = u * v.T
        V = list(V0) + [C]
        if span_rank(V) == span_rank(V0):
            V = list(V0)
        res = singular_span_certificate(V, n)
        ok &= res and (v.T * adjA * u)[0, 0] != 0
        print('       Lemma 3 on %s: dim %d -> %d, (S): %s' % (name, span_rank(V0), span_rank(V), res))
    report('C8', ok, 'Lemma 3: V_0 + R uv^T has (S) (exact singular bases)')


# ------------------------------------------------------------------ C9: Sec. 6.4
def criterion_64(basis, n):
    xs = symbols('q0:%d' % n)
    xi = Matrix(xs)
    BB = Matrix.vstack(*[(B * xi).T for B in basis])          # (n+1) x n
    Ns = []
    for s in range(n + 1):
        sub = Matrix.vstack(*[BB.row(i) for i in range(n + 1) if i != s])
        Ns.append(expand((-1) ** s * sub.det(method='berkowitz')))
    monos = sorted(set().union(*[Poly(p, *xs).as_dict().keys() for p in Ns if p != 0]))
    C = Matrix([[Poly(p, *xs).as_dict().get(m, 0) if p != 0 else 0 for m in monos] for p in Ns])
    # check left-kernel property: sum_s N_s (M_s xi) = 0
    tot = zeros(n, 1)
    for p, B in zip(Ns, basis):
        tot += p * (B * xi)
    lk = expand(tot) == zeros(n, 1)
    return C.rank() == n + 1, lk


def check_64():
    ok = True
    cases = []
    cases.append(('R I + Skew_3', [eye(3), C_s(e(1), 3), C_s(e(2), 3), C_s(e(3), 3)], 3, False))
    cases.append(('V_3(1/2)', [X for X in Vn_basis(3, Rational(1, 2)) if X != zeros(3, 3)], 3, True))
    for d in (2, 4):
        cases.append(('{L_x}+R E11, n=%d' % d, [Lmat(e(s, d), d) for s in range(d)] + [E11(d)], d, True))
    for name, b, n, expect in cases:
        indep, lk = criterion_64(b, n)
        direct = singular_span_certificate(b, n)
        ok &= lk and indep == expect and (direct if expect else True)
        print('       %s: N_s independent = %s (expected %s), left-kernel identity %s, direct (S) cert %s'
              % (name, indep, expect, lk, direct))
    report('C9', ok, 'Sec. 6.4: independence of maximal minors <-> (S) on 4 examples')
    # the summary (ALT Sec. 0) states the 6.4 criterion without (N); without (N) "only if" fails:
    E12 = zeros(2, 2)
    E12[0, 1] = 1
    E22 = zeros(2, 2)
    E22[1, 1] = 1
    b = [E11(2), E22, E12]
    noN = all((Matrix([0, 1]).T * X * Matrix([1, 0]))[0, 0] == 0 for X in b)
    indep, lk = criterion_64(b, 2)
    spanned = singular_span_certificate(b, 2)
    report('C11', noN and lk and (not indep) and spanned,
           'span(E11,E22,E12) in M_2: (N) fails at (e1,e2), V IS spanned, yet the 3 maximal minors are dependent')


# ------------------------------------------------------------------ C10: 9#9 = 16
def check_9():
    r = symbols('r')
    us = symbols('u0:8')
    Lu = Lmat(list(us), 8)
    Lub = Lmat(conj_cd(list(us)), 8)
    ok = expand(Lu.T - Lub) == zeros(8, 8)
    G = Matrix.vstack(Matrix.hstack(r * eye(8), Lu), Matrix.hstack(Lub, -r * eye(8)))
    nn = r ** 2 + sum(a * a for a in us)
    ok &= expand(G * G - nn * eye(16)) == zeros(16, 16) and expand(G - G.T) == zeros(16, 16)
    ok &= hopf_stiefel(9) == 16
    report('C10', ok, 'Gamma(r,u)^2 = (r^2+|u|^2) I_16 (normed [9,16,16]) and 9 o 9 = 16, so 9#9 = 16')


def main():
    check_F5()
    check_F6()
    check_HS()
    check_octonions()
    check_Vn()
    check_n6_witness()
    check_Lx()
    check_lemma3()
    check_64()
    check_9()
    print('ALL AUDITOR1 LEMMA CHECKS PASSED' if all(ALL) else 'SOME AUDITOR1 CHECK FAILED')


if __name__ == '__main__':
    main()
