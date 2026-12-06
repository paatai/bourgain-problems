#!/usr/bin/env python3
"""
bb-singular, ALT constructor: exact-arithmetic illustration of the mechanism of ALT.md.

Everything is exact (sympy Rational / exact polynomial identities).  The proof of T1 in
ALT.md does not depend on this script; the script runs the two explicit perturbations of
ALT.md (Lemma 5 = rank raising, Lemma 6 = tangent-hyperplane repair) on concrete
non-spanned (N)-spaces and certifies the output.

Certificates used:
 (N)  Start from a basis M_1..M_k with sum_s (eta^T M_s xi)^2 == |xi|^2 |eta|^2 (checked as a
      polynomial identity).  If the final basis is M_s + D_s with sum_s ||D_s||_F^2 < 1, then
      |B'(xi,eta)| >= |xi||eta| (1 - (sum ||D_s||_F^2)^(1/2)) > 0, so (N) holds.
 (S)  k linearly independent rational matrices X_i in V with X_i xi_i = 0 for an explicit
      rational xi_i != 0 (so each X_i is singular).
 (P1') data of Lemma 3b: M in V of rank n-1 with kernel xi, cokernel eta, and an invertible
      Y in V with eta^T Y xi = 0.
"""
import random
import sys
from sympy import Matrix, Rational, zeros, eye, symbols, expand

random.seed(20261205)


# ---------------------------------------------------------------- Cayley-Dickson algebras
def cd_conj(x):
    if len(x) == 1:
        return [x[0]]
    h = len(x) // 2
    return cd_conj(x[:h]) + [-t for t in x[h:]]


def cd_mul(x, y):
    """(a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)); R -> C -> H -> O."""
    if len(x) == 1:
        return [x[0] * y[0]]
    h = len(x) // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    ac = cd_mul(a, c)
    db = cd_mul(cd_conj(d), b)
    da = cd_mul(d, a)
    bc = cd_mul(b, cd_conj(c))
    return [ac[i] - db[i] for i in range(h)] + [da[i] + bc[i] for i in range(h)]


def unit(i, dim):
    v = [0] * dim
    v[i] = 1
    return v


def check_composition(dim):
    xs = symbols('x0:%d' % dim)
    ys = symbols('y0:%d' % dim)
    p = cd_mul(list(xs), list(ys))
    lhs = expand(sum(t * t for t in p))
    rhs = expand(sum(t * t for t in xs) * sum(t * t for t in ys))
    return expand(lhs - rhs) == 0


# ---------------------------------------------------------------- linear algebra helpers
def flat(X):
    return list(X)


def span_rank(mats):
    if not mats:
        return 0
    return Matrix([flat(X) for X in mats]).rank()


def in_span(X, mats):
    return span_rank(mats + [X]) == span_rank(mats)


def coords(X, basis):
    """exact coordinates of X in the given basis (assumed independent, X in span)."""
    A = Matrix.hstack(*[Matrix(flat(B)) for B in basis])
    sol, params = A.gauss_jordan_solve(Matrix(flat(X)))
    assert params.shape[0] == 0
    return list(sol)


def comb(cs, mats):
    n = mats[0].shape[0]
    S = zeros(n, n)
    for c, X in zip(cs, mats):
        S += c * X
    return S


def fro2(X):
    return sum(t * t for t in X)


def kernel_vec(X):
    ns = X.nullspace()
    assert len(ns) == 1
    return ns[0]


def bilinear_identity(basis):
    """sum_s (eta^T M_s xi)^2 - |xi|^2 |eta|^2 == 0 as a polynomial?"""
    n = basis[0].shape[0]
    xi = Matrix(symbols('a0:%d' % n))
    eta = Matrix(symbols('b0:%d' % n))
    tot = sum(((eta.T * M * xi)[0, 0]) ** 2 for M in basis)
    return expand(tot - (xi.T * xi)[0, 0] * (eta.T * eta)[0, 0]) == 0


def rand_vec(k, lo=-3, hi=3):
    while True:
        v = [random.randint(lo, hi) for _ in range(k)]
        if any(v):
            return v


# ---------------------------------------------------------------- certificates
def certify_S(basis, n, max_xi=200):
    """k independent singular elements, each killing an explicit rational xi."""
    k = len(basis)
    found, wit = [], []
    cands = [Matrix(unit(i, n)) for i in range(n)]
    cands += [Matrix(unit(i, n)) + Matrix(unit(j, n)) for i in range(n) for j in range(i + 1, n)]
    while len(cands) < max_xi:
        cands.append(Matrix(rand_vec(n)))
    for xi in cands:
        EV = Matrix.hstack(*[B * xi for B in basis])
        for c in EV.nullspace():
            X = comb(list(c), basis)
            assert X * xi == zeros(n, 1)
            if span_rank(found + [X]) > len(found):
                found.append(X)
                wit.append(xi)
        if len(found) == k:
            return True, found, wit
    return False, found, wit


def certify_P1(basis, M, Y, n):
    xi, eta = kernel_vec(M), kernel_vec(M.T)
    ok = (M.rank() == n - 1 and in_span(M, basis) and in_span(Y, basis)
          and Y.det() != 0 and (eta.T * Y * xi)[0, 0] == 0)
    # (N)-consequence used in Lemma 3b: alpha = eta^T . xi is not identically zero on V
    ok = ok and any((eta.T * B * xi)[0, 0] != 0 for B in basis)
    return ok


def not_spanned_symcert(basis, n):
    """basis[0] has symmetric part -I and basis[1:] are skew => every element with nonzero
    basis[0]-coefficient a0 satisfies xi^T X xi = -a0 |xi|^2, hence is invertible; so all
    singular elements lie in the hyperplane a0 = 0 (V not spanned)."""
    return (basis[0] + basis[0].T == -2 * eye(n)) and all(B + B.T == zeros(n, n) for B in basis[1:])


# ---------------------------------------------------------------- the two perturbations
def rank_raise(basis, n, tau):
    """Lemma 5. Returns (new_basis, M) with M of rank n-1 in span(new_basis);
    new_basis[s] = basis[s] except one entry (perturbed by a multiple of N)."""
    k = len(basis)
    for _ in range(60):
        xi0 = Matrix(rand_vec(n))
        K = Matrix.hstack(*[B * xi0 for B in basis]).nullspace()
        if not K:
            continue
        for _ in range(20):
            c = [0] * k
            for v in K:
                r = random.randint(-3, 3)
                c = [ci + r * vi for ci, vi in zip(c, list(v))]
            M0 = comb(c, basis)
            if M0 != zeros(n, n) and M0.rank() == n - 1:
                return list(basis), M0, None
    # no rank n-1 element found: use the explicit rank-raising perturbation
    xi0 = Matrix(unit(0, n))
    K = Matrix.hstack(*[B * xi0 for B in basis]).nullspace()
    c = list(K[0])
    M0 = comb(c, basis)
    r = M0.rank()
    R, piv = M0.rref()
    C = M0[:, list(piv)]                 # n x r
    Rr = R[:r, :]                        # r x n, M0 = C * Rr
    us, vs = [], []
    cur = C
    for i in range(n):
        if len(us) == n - 1 - r:
            break
        e = Matrix(unit(i, n))
        if Matrix.hstack(cur, e).rank() > cur.rank():
            cur = Matrix.hstack(cur, e)
            us.append(e)
    cur = Rr
    for i in range(n):
        if len(vs) == n - 1 - r:
            break
        e = Matrix(unit(i, n)).T
        if Matrix.vstack(cur, e).rank() > cur.rank():
            cur = Matrix.vstack(cur, e)
            vs.append(e)
    N = zeros(n, n)
    for u, v in zip(us, vs):
        N += u * v
    sstar = next(i for i in range(k) if c[i] != 0)
    new = list(basis)
    new[sstar] = basis[sstar] + (tau / c[sstar]) * N   # = L_1(basis[sstar]), L_1(X)=X+tau psi(X) N
    M = M0 + tau * N
    assert M.rank() == n - 1 and in_span(M, new)
    return new, M, (r, sstar)


def repair(basis, M, n, eps):
    """Lemma 6. basis spans an (N)-space V1 containing M (rank n-1).  Returns
    (new_basis, Y, info): new_basis spans V2 with M in V2, Y in V2 invertible and
    eta^T Y xi = 0, where xi, eta = ker M, ker M^T."""
    k = len(basis)
    xi, eta = kernel_vec(M), kernel_vec(M.T)
    alpha = [(eta.T * B * xi)[0, 0] for B in basis]
    assert any(alpha)
    Tbasis = [comb(list(v), basis) for v in Matrix([alpha]).nullspace()]   # hyperplane T_M
    for _ in range(40):                       # Case 1: T_M already meets GL_n
        Y = comb(rand_vec(len(Tbasis)), Tbasis)
        if Y.det() != 0:
            return list(basis), Y, 'case1 (V1 already spanned)'
    Z = None                                  # Case 2: Z in T_M, rank n-1, ker Z != ker M
    for _ in range(400):
        Zc = comb(rand_vec(len(Tbasis)), Tbasis)
        if Zc.rank() == n - 1:
            xz = kernel_vec(Zc)
            if Matrix.hstack(xz, xi).rank() == 2:
                Z = Zc
                break
    assert Z is not None
    xz, ez = kernel_vec(Z), kernel_vec(Z.T)
    j = next(i for i in range(k) if alpha[i] != 0)
    A = basis[j] / alpha[j]                    # alpha(A) = 1
    t = (ez.T * A * xz)[0, 0] - 1
    P1, P2 = eta * xi.T, ez * xz.T
    g11, g12, g22 = fro2(P1), sum(a * b for a, b in zip(P1, P2)), fro2(P2)
    det = g11 * g22 - g12 * g12
    assert det != 0
    x = (1 * g22 - g12 * t) / det
    y = (g11 * t - g12 * 1) / det
    E = x * P1 + y * P2
    assert (eta.T * E * xi)[0, 0] == 1 and (ez.T * E * xz)[0, 0] == t
    # basis (M, Z, A, B_4..B_k) of V1, B's taken from the given basis
    newb = [M, Z, A]
    for B in basis:
        if len(newb) == k:
            break
        if span_rank(newb + [B]) > len(newb):
            newb.append(B)
    assert span_rank(newb) == k
    # L_2(X) = X - eps * phi(X) * E with phi = Z-coordinate in (M, Z, A, B_4..)
    out = []
    for B in basis:
        phi = coords(B, newb)[1]
        out.append(B - eps * phi * E)
    Y = Z + eps * (A - E)
    return out, Y, 'case2 (Z replaced by Z - eps*E)'


def run_case(name, basis0, n, tau=Rational(1, 1000), eps=Rational(1, 1000), show=False):
    k = len(basis0)
    print('=' * 78)
    print(name, ' n=%d k=%d' % (n, k))
    print('  basis independent (dim V0 = k):', span_rank(basis0) == k)
    print('  norm identity sum_s (eta^T M_s xi)^2 = |xi|^2|eta|^2 :', bilinear_identity(basis0))
    print('  V0 NOT spanned (sym-part certificate):', not_spanned_symcert(basis0, n))
    V1, M, info = rank_raise(basis0, n, tau)
    print('  Lemma 5 (rank raising):', 'not needed (rank n-1 element found)' if info is None
          else 'USED: singular M0 had rank %d < n-1; replaced basis vector %d' % info)
    V2, Y, how = repair(V1, M, n, eps)
    print('  Lemma 6:', how)
    D2 = sum(fro2(V2[s] - basis0[s]) for s in range(k))
    print('  (N) certificate: sum_s ||D_s||_F^2 =', D2, '< 1 :', D2 < 1)
    print('  final dim = k :', span_rank(V2) == k)
    print('  (P1\') data (M rank n-1, Y invertible, eta^T Y xi = 0) :', certify_P1(V2, M, Y, n))
    ok, found, wit = certify_S(V2, n)
    print('  (S) certificate: %d independent singular elements found (need %d):' % (len(found), k), ok)
    if show and ok:
        for X, w in zip(found, wit):
            print('     X =', X.tolist(), ' kills xi =', list(w))
    return ok and D2 < 1


# ---------------------------------------------------------------- starting spaces
def restriction_basis(Widx, Sidx, dim):
    """M_s[i][j] = (e_{W[j]} e_{W[i]})_{S[s]}, so eta^T M_s xi = <e_s, xi eta>."""
    n = len(Widx)
    prods = {(a, b): cd_mul(unit(a, dim), unit(b, dim)) for a in Widx for b in Widx}
    mats = []
    for s in Sidx:
        mats.append(Matrix(n, n, lambda i, j: prods[(Widx[j], Widx[i])][s]))
    return mats


def leftmult_basis(dim):
    """L_s[i][j] = (e_s e_j)_i: matrix of x -> e_s x."""
    mats = []
    for s in range(dim):
        mats.append(Matrix(dim, dim, lambda i, j: cd_mul(unit(s, dim), unit(j, dim))[i]))
    return mats


def main():
    print('composition identity |xy|^2=|x|^2|y|^2 for dims 2,4,8:',
          [check_composition(d) for d in (2, 4, 8)])
    allok = True

    # A-D: restrictions of quaternion / octonion multiplication to imaginary subspaces
    allok &= run_case('A: quaternions, W = Im H', restriction_basis([1, 2, 3], [0, 1, 2, 3], 4), 3, show=True)
    for n in (5, 6, 7):
        allok &= run_case('octonions, W = span(e1..e%d) in Im O' % n,
                          restriction_basis(list(range(1, n + 1)), list(range(8)), 8), n)

    # E: explicit (n+1)-dimensional spaces {L_x} + R E_11 for n = 2, 4, 8 (Lemma 2')
    for n in (2, 4, 8):
        L = leftmult_basis(n)
        E11 = zeros(n, n)
        E11[0, 0] = 1
        basis = L + [E11]
        print('=' * 78)
        print('E: {L_x : x in algebra of dim %d} + R E_11' % n)
        print('  {L_x} norm identity (gives (N)):', bilinear_identity(L))
        ok, found, wit = certify_S(basis, n)
        print('  (S) certificate:', ok)
        sb = [E11, eye(n) - E11] + [L[0] + L[i] - 2 * E11 for i in range(1, n)]
        ok2 = all(X.det() == 0 for X in sb) and span_rank(sb) == n + 1 and all(in_span(X, basis) for X in sb)
        print('  explicit singular basis {E11, I-E11, L_(1+e_i) - 2E11}: singular & spanning:', ok2)
        allok &= ok and ok2

    # F: the explicit one-parameter family V(eps) = span(M_0, M_1, M_2 - eps E_11, M_3, ...)
    for n, W, S, dim in ((3, [1, 2, 3], [0, 1, 2, 3], 4), (5, [1, 2, 3, 4, 5], list(range(8)), 8),
                         (6, [1, 2, 3, 4, 5, 6], list(range(8)), 8), (7, list(range(1, 8)), list(range(8)), 8)):
        b0 = restriction_basis(W, S, dim)
        for eps in (Rational(1, 2),):
            b = list(b0)
            E11 = zeros(n, n)
            E11[0, 0] = 1
            b[2] = b0[2] - eps * E11
            print('=' * 78)
            print('F: V(eps) = span(M_0, M_1, M_2 - eps E_11, M_3..), n=%d, eps=%s' % (n, eps))
            print('  norm identity for unperturbed basis:', bilinear_identity(b0),
                  '; sum ||D||^2 =', eps ** 2, '< 1 => (N)')
            ok, found, wit = certify_S(b, n)
            print('  (S) certificate:', ok, '(%d of %d)' % (len(found), len(b)))
            allok &= ok

    # G: the integer example for n = 3 (eps = 1), see ALT.md Sec. 6.6
    def cross(s):
        s1, s2, s3 = s
        return Matrix([[0, -s3, s2], [s3, 0, -s1], [-s2, s1, 0]])
    E11 = zeros(3, 3)
    E11[0, 0] = 1
    Vb = [eye(3), cross((1, 0, 0)), cross((0, 1, 0)) - E11, cross((0, 0, 1))]
    Ls = [cross((1, 0, 0)), cross((0, 0, 1)), cross((0, 1, 0)) - E11, eye(3) + cross((2, 2, 1)) - 2 * E11]
    print('=' * 78)
    print('G: n=3 integer system L1..L4:')
    for X in Ls:
        print('   ', X.tolist(), ' det =', X.det())
    print('  all singular:', all(X.det() == 0 for X in Ls), '; span = V(1):',
          span_rank(Ls) == 4 and all(in_span(X, Vb) for X in Ls))
    a = symbols('a0:3')
    b = symbols('b0:3')
    xi, eta = Matrix(a), Matrix(b)
    Bv = [(eta.T * X * xi)[0, 0] for X in Vb]
    sos = (xi.dot(eta)) ** 2 + (xi.cross(eta)[0]) ** 2 + (xi.cross(eta)[2]) ** 2 + \
          (xi.cross(eta)[1] - a[0] * b[0]) ** 2
    print('  |B(xi,eta)|^2 equals the SOS (xi.eta)^2+(xi x eta)_1^2+(xi x eta)_3^2+((xi x eta)_2 - xi_1 eta_1)^2:',
          expand(sum(t * t for t in Bv) - sos) == 0)
    # numerical corroboration of (N) for eps = 1 (exact proof is analytic, ALT.md Sec. 6.6)
    import math
    mn = 1e9
    rng = random.Random(1)
    for _ in range(200000):
        u = [rng.gauss(0, 1) for _ in range(3)]
        v = [rng.gauss(0, 1) for _ in range(3)]
        nu, nv = math.sqrt(sum(t * t for t in u)), math.sqrt(sum(t * t for t in v))
        u = [t / nu for t in u]
        v = [t / nv for t in v]
        cr = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        dot = sum(x * y for x, y in zip(u, v))
        F = dot ** 2 + cr[0] ** 2 + cr[2] ** 2 + (cr[1] - u[0] * v[0]) ** 2
        mn = min(mn, F)
    print('  NUMERICAL: min over 2e5 random unit (xi,eta) of |B|^2 =', round(mn, 6), '(> 0 expected)')
    ok, found, wit = certify_S(Ls, 3)
    print('  (S) via kernels as well:', ok)
    allok &= ok

    # H: small Lemma-3b certificate for V_6(1/2); for n = 6 the matrix C_{e_1} has rank 4 = n-2,
    # so a different rank-5 element M of V_6(1/2) is used
    n = 6
    b0 = restriction_basis(list(range(1, 7)), list(range(8)), 8)
    eps = Rational(1, 2)
    E11 = zeros(n, n)
    E11[0, 0] = 1
    b = list(b0)
    b[2] = b0[2] - eps * E11
    M = comb([0, -1, -1, -1, -1, -1, -1, 0], b)
    Y = comb([0, -1, -1, -1, -1, -1, -1, -1], b)
    xi, eta = kernel_vec(M), kernel_vec(M.T)
    print('=' * 78)
    print('H: Lemma 3b certificate for V_6(1/2):')
    print('  M =', M.tolist())
    print('  rank M =', M.rank(), ' ker M =', list(xi), ' ker M^T =', list(eta))
    print('  Y = M - M_7 =', Y.tolist())
    print('  det Y =', Y.det(), ' eta^T Y xi =', (eta.T * Y * xi)[0, 0])
    okH = certify_P1(b, M, Y, n)
    print('  (P1\') data valid:', okH, ' (with (N) from the norm bound sum||D||^2 = 1/4)')
    allok &= okH

    print('=' * 78)
    print('ALL CERTIFICATES VALID' if allok else 'SOME CERTIFICATE FAILED')


if __name__ == '__main__':
    main()
