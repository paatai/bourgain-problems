#!/usr/bin/env python3
"""
AUDITOR1 (bb-singular): independent re-implementation of ALT.md Lemma 7 (rank raising) and
Lemma 8 (repair), written from the text of ALT.md only (no code imported from code/alt).

Differences from code/alt/alt_perturb_certify.py, on purpose:
  * rank raising uses a full-rank factorization M0 = C R completed to P = [C|C'], Q = [R;R'];
  * the repair uses E = E0 + K with K a RANDOM integer matrix in the joint kernel of
    X -> eta^T X xi and X -> eta_Z^T X xi_Z  (ALT claims any E with (*) works);
  * the first-order claim det(Z + e(A - E)) = c_Z e + O(e^2) is checked as an exact polynomial
    identity in a symbol e, with c_Z read off from adj Z = c_Z xi_Z eta_Z^T;
  * test spaces include even n at the critical dimension k = n+1 (n = 4, 8; these spaces have
    NO rank-(n-1) element, so Lemma 7 is forced) and k > n#n.

Every input space is R I + (skew subspace) up to sign, hence NOT spanned by singular
elements (symmetric part a I), and contains a "normed" basis N_1..N_m with
sum_s (eta^T N_s xi)^2 = |xi|^2 |eta|^2 (checked as a polynomial identity).

Certificates for each output space V_2 (all exact):
  (N)   the images N_s + D_s of the normed basis lie in V_2 and sum_s ||D_s||_F^2 < 1;
  dim   dim V_2 = k;
  (L5)  M in V_2 has rank n-1; Y in V_2 is invertible and eta^T Y xi = 0;
  (S)   k linearly independent X in V_2, each with X xi = 0 for an explicit rational xi != 0.
Runs marked [probe] use tau = -1/10, eps = 1/10, which ALT does not claim to be small enough;
there the norm certificate may not apply and (N) is only estimated (NUMERICAL).
"""
import random
import sys
from sympy import Matrix, Rational, symbols, expand, eye, zeros, Poly

random.seed(31415)
RESULTS = []


# ------------------------------------------------------------------ algebra
def conj(x):
    return [x[0]] + [-a for a in x[1:]]


def cd(x, y):
    if len(x) == 1:
        return [x[0] * y[0]]
    h = len(x) // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    t1, t2, t3, t4 = cd(a, c), cd(conj(d), b), cd(d, a), cd(b, conj(c))
    return [p - q for p, q in zip(t1, t2)] + [p + q for p, q in zip(t3, t4)]


def e(i, d):
    v = [0] * d
    v[i] = 1
    return v


def Lmat(x, d):
    return Matrix(d, d, lambda i, j: cd(list(x), e(j, d))[i])


def Rmat(x, d):
    return Matrix(d, d, lambda i, j: cd(e(j, d), list(x))[i])


def restriction_basis(n):
    """eta^T M_s xi = (xi eta)_s, xi, eta in span(e_1..e_n) of Im O (or Im H for n = 3)."""
    d = 4 if n == 3 else 8
    W = list(range(1, n + 1))
    mats = []
    for s in range(d):
        X = Matrix(n, n, lambda i, j: cd(e(W[j], d), e(W[i], d))[s])
        if X != zeros(n, n):
            mats.append(X)
    return mats


def rand_skew(n, lo=-2, hi=2):
    S = zeros(n, n)
    for i in range(n):
        for j in range(i + 1, n):
            v = random.randint(lo, hi)
            S[i, j], S[j, i] = v, -v
    return S


def vec(X):
    return list(X)


def srank(mats):
    return Matrix([vec(X) for X in mats]).rank() if mats else 0


def coords(X, basis):
    A = Matrix.hstack(*[Matrix(vec(B)) for B in basis])
    sol, par = A.gauss_jordan_solve(Matrix(vec(X)))
    assert par.shape[0] == 0
    return list(sol)


def lin(cs, mats):
    S = zeros(*mats[0].shape)
    for c, X in zip(cs, mats):
        S += c * X
    return S


def null1(X):
    ns = X.nullspace()
    assert len(ns) == 1
    return ns[0]


def complete(first, pool):
    out = list(first)
    for B in pool:
        if srank(out + [B]) > len(out):
            out.append(B)
    return out


def normed_identity(mats, n):
    a, b = Matrix(symbols('a0:%d' % n)), Matrix(symbols('b0:%d' % n))
    tot = sum(((b.T * X * a)[0, 0]) ** 2 for X in mats)
    return expand(tot - (a.T * a)[0, 0] * (b.T * b)[0, 0]) == 0


# ------------------------------------------------------------------ Lemma 7
def rank_raise(basis, n, tau):
    """returns (linear map Phi_1 on span(basis), M of rank n-1 in Phi_1(V), info)."""
    k = len(basis)
    best = None
    for trial in range(30):
        xi = Matrix(e(0, n)) if trial == 0 else Matrix([random.randint(-3, 3) for _ in range(n)])
        if xi == zeros(n, 1):
            continue
        K = Matrix.hstack(*[B * xi for B in basis]).nullspace()
        assert len(K) == k - n, 'dim K_xi(V) != k - n: (N) would fail'
        c = [0] * k
        for v in K:
            r = random.randint(1, 5)
            c = [ci + r * vi for ci, vi in zip(c, list(v))]
        M0 = lin(c, basis)
        if M0 != zeros(n, n) and (best is None or M0.rank() > best.rank()):
            best = M0
        if best.rank() == n - 1:
            return (lambda X: X), best, 'not needed (rank n-1 element present)'
    M0 = best
    r = M0.rank()
    assert 1 <= r <= n - 2
    Cs = M0.columnspace()                                   # r columns
    C = Matrix.hstack(*Cs)
    R = (C.T * C).inv() * C.T * M0                          # M0 = C R, R is r x n
    assert C * R == M0
    Cp = [Matrix(e(i, n)) for i in range(n)]
    P = complete(Cs, Cp)                                    # [C | C'] invertible
    Rrows = [R.row(i) for i in range(r)]
    Q = complete(Rrows, [Matrix(e(i, n)).T for i in range(n)])
    Pm, Qm = Matrix.hstack(*P), Matrix.vstack(*Q)
    assert Pm.det() != 0 and Qm.det() != 0
    Dr = Matrix.diag(*([1] * r + [0] * (n - r)))
    Dn1 = Matrix.diag(*([1] * (n - 1) + [0]))
    assert Pm * Dr * Qm == M0
    N = Pm * (Dn1 - Dr) * Qm
    newbasis = complete([M0], basis)                        # (M0, B_2, ..., B_k)

    def Phi1(X):
        psi = coords(X, newbasis)[0]
        return X + tau * psi * N
    M = M0 + tau * N
    assert M.rank() == n - 1
    return Phi1, M, 'USED (singular M0 of rank %d -> rank %d)' % (r, n - 1)


# ------------------------------------------------------------------ Lemma 8
def repair(basis1, M, n, eps, esym):
    """basis1 spans V_1 containing M of rank n-1. Returns (Phi_2, Y, info, poly_ok)."""
    xi, eta = null1(M), null1(M.T)
    alpha = [(eta.T * B * xi)[0, 0] for B in basis1]
    assert any(a != 0 for a in alpha)
    T = [lin(list(v), basis1) for v in Matrix([alpha]).nullspace()]
    for _ in range(60):
        Y = lin([random.randint(-4, 4) for _ in T], T)
        if Y.det() != 0:
            return (lambda X: X), Y, 'Case 1 (T_M meets GL_n)', True
    Z = None
    for _ in range(2000):
        Zc = lin([random.randint(-4, 4) for _ in T], T)
        if Zc.rank() == n - 1 and srank([null1(Zc), xi]) == 2:
            Z = Zc
            break
    assert Z is not None
    xz, ez = null1(Z), null1(Z.T)
    j = next(i for i, a in enumerate(alpha) if a != 0)
    A = basis1[j] / alpha[j]
    P1, P2 = eta * xi.T, ez * xz.T
    tgt2 = (ez.T * A * xz)[0, 0] - 1
    g = Matrix([[sum(a * b for a, b in zip(vec(P), vec(Qq))) for Qq in (P1, P2)] for P in (P1, P2)])
    sol = g.inv() * Matrix([1, tgt2])
    E0 = sol[0] * P1 + sol[1] * P2
    Rr = Matrix(n, n, lambda i, jj: random.randint(-3, 3))
    pr = g.inv() * Matrix([sum(a * b for a, b in zip(vec(P1), vec(Rr))), sum(a * b for a, b in zip(vec(P2), vec(Rr)))])
    K = Rr - pr[0] * P1 - pr[1] * P2
    E = E0 + K
    assert (eta.T * E * xi)[0, 0] == 1 and (ez.T * E * xz)[0, 0] == tgt2
    nb = complete([M, Z, A], basis1)
    assert len(nb) == len(basis1)

    def Phi2(X):
        phi = coords(X, nb)[1]
        return X - eps * phi * E
    Y = Z + eps * (A - E)
    # exact first-order claim
    adjZ = Z.adjugate()
    i0, j0 = next((a, b) for a in range(n) for b in range(n) if xz[a] * ez[b] != 0)
    cZ = adjZ[i0, j0] / (xz[i0] * ez[j0])
    pol = Poly(expand((Z + esym * (A - E)).det(method='berkowitz')), esym)
    poly_ok = (adjZ == cZ * xz * ez.T and cZ != 0 and pol.coeff_monomial(1) == 0
               and pol.coeff_monomial(esym) == cZ)
    return Phi2, Y, 'Case 2 (T_M inside Sing; Z replaced by Z - eps E, E has random part)', poly_ok


# ------------------------------------------------------------------ certificates
def certify_S(basis, n, tries=600):
    k = srank(basis)
    found = []
    cands = [Matrix(e(i, n)) for i in range(n)]
    while len(cands) < tries:
        cands.append(Matrix([random.randint(-4, 4) for _ in range(n)]))
    for xi in cands:
        if xi == zeros(n, 1):
            continue
        EV = Matrix.hstack(*[B * xi for B in basis])
        for c in EV.nullspace():
            X = lin(list(c), basis)
            assert X * xi == zeros(n, 1)
            if srank(found + [X]) > len(found):
                found.append(X)
        if len(found) == k:
            return True
    return False


def numerical_margin(mats, starts=60):
    """NUMERICAL: min over unit xi of lambda_min(sum_s (M_s xi)(M_s xi)^T), Frobenius-orthonormal basis."""
    import numpy as np
    from scipy.optimize import minimize
    rng = np.random.default_rng(0)
    A = np.array([[[float(v) for v in X.row(i)] for i in range(X.shape[0])] for X in mats])
    k, n, _ = A.shape
    Q, _ = np.linalg.qr(A.reshape(k, n * n).T)
    A = Q.T.reshape(k, n, n)

    def f(x):
        x = x / np.linalg.norm(x)
        C = np.einsum('sij,j->si', A, x)
        return np.linalg.eigvalsh(C.T @ C)[0]
    best = min(minimize(f, rng.standard_normal(n), method='Nelder-Mead',
                        options={'xatol': 1e-10, 'fatol': 1e-14, 'maxiter': 4000}).fun for _ in range(starts))
    return float(np.sqrt(max(best, 0.0)))


def run(name, normed, extra, n, tau, eps, probe=False):
    """probe=True: parameters deliberately NOT small; ALT claims nothing there.  (S), dim and the
    Lemma-5 data are still certified exactly; (N) is then only estimated (NUMERICAL)."""
    esym = symbols('e')
    V0 = normed + extra
    k = len(V0)
    print('=' * 90)
    print('%s%s   n=%d k=%d tau=%s eps=%s' % ('[PROBE, large parameters] ' if probe else '', name, n, k, tau, eps))
    ok_in = srank(V0) == k and normed_identity(normed, n)
    sym_ok = (V0[0] + V0[0].T == 2 * V0[0][0, 0] * eye(n) and V0[0][0, 0] != 0
              and all(X + X.T == zeros(n, n) for X in V0[1:]))
    print('  input: independent & normed identity: %s; NOT spanned (aI + skew) certificate: %s' % (ok_in, sym_ok))
    Phi1, M, info1 = rank_raise(V0, n, tau)
    V1 = [Phi1(X) for X in V0]
    print('  Lemma 7:', info1)
    Phi2, Y, info2, poly_ok = repair(V1, M, n, eps, esym)
    V2 = [Phi2(X) for X in V1]
    print('  Lemma 8:', info2, '; det(Z + e(A-E)) = c_Z e + O(e^2) exactly:', poly_ok)
    D2 = sum(sum(t * t for t in vec(Phi2(Phi1(X)) - X)) for X in normed)
    certN = D2 < 1
    dim_ok = srank(V2) == k
    xi, eta = null1(M), null1(M.T)
    L5 = (M.rank() == n - 1 and srank(V2 + [M]) == k and srank(V2 + [Y]) == k
          and Y.det() != 0 and (eta.T * Y * xi)[0, 0] == 0)
    S_ok = certify_S(V2, n)
    print('  (N): sum ||D_s||_F^2 = %s (< 1: %s);  dim V2 = k: %s;  Lemma-5 data: %s;  (S): %s'
          % (D2 if D2 > Rational(1, 10 ** 12) else float(D2), certN, dim_ok, L5, S_ok))
    if probe:
        m0, m2 = numerical_margin(V0), numerical_margin(V2)
        print('  NUMERICAL (N)-margins: m(V0) = %.3e, m(V2) = %.3e' % (m0, m2))
        certN = certN or m2 > 1e-3
    ok = ok_in and sym_ok and certN and dim_ok and L5 and S_ok and poly_ok
    RESULTS.append(('[probe] ' + name if probe else name, n, k, info1.split(' ')[0],
                    info2.split(' ')[0] + ' ' + info2.split(' ')[1], ok))
    sys.stdout.flush()
    return ok


def main():
    t1, e1 = Rational(1, 100), Rational(1, 100)
    # n = 3: R I + Skew_3 (quaternion restriction)
    run('H-restriction (R I + Skew_3)', restriction_basis(3), [], 3, t1, e1)
    # n = 4, k = 5 and 6: {L_x : x in H} + right multiplications (skew) -> no rank-3 element
    L4 = [Lmat(e(s, 4), 4) for s in range(4)]
    run('{L_x: x in H} + R R_i', L4, [Rmat(e(1, 4), 4)], 4, t1, e1)
    run('{L_x: x in H} + R R_i + R R_j', L4, [Rmat(e(1, 4), 4), Rmat(e(2, 4), 4)], 4, t1, e1)
    # n = 5, 6, 7 at k = 8 (= n#n) and k = 9, 10 (> n#n), extra random skew matrices
    for n in (5, 6, 7):
        b = restriction_basis(n)
        b = [-b[0]] + b[1:]
        run('O-restriction n=%d' % n, b, [], n, t1, e1)
        run('O-restriction n=%d + 1 random skew' % n, b, [rand_skew(n)], n, t1, e1)
    run('O-restriction n=5 + 2 random skew', [-restriction_basis(5)[0]] + restriction_basis(5)[1:],
        [rand_skew(5), rand_skew(5)], 5, t1, e1)
    # n = 8, k = 9: {L_x : x in O} + R R_{e1} -> skew part, no rank-7 element
    L8 = [Lmat(e(s, 8), 8) for s in range(8)]
    run('{L_x: x in O} + R R_e1', L8, [Rmat(e(1, 8), 8)], 8, t1, e1)
    # smaller / signed perturbation parameters on two cases
    tau, eps = Rational(1, 1000), Rational(-1, 1000)
    run('{L_x: x in H} + R R_i', L4, [Rmat(e(1, 4), 4)], 4, tau, eps)
    b = restriction_basis(5)
    run('O-restriction n=5', [-b[0]] + b[1:], [], 5, tau, eps)
    # probes with parameters that are not small (outside what ALT claims)
    tau, eps = Rational(-1, 10), Rational(1, 10)
    run('{L_x: x in H} + R R_i', L4, [Rmat(e(1, 4), 4)], 4, tau, eps, probe=True)
    run('O-restriction n=5', [-b[0]] + b[1:], [], 5, tau, eps, probe=True)
    print('=' * 90)
    print('SUMMARY (name, n, k, Lemma 7, Lemma 8 case, all certificates; probes: (N) NUMERICAL):')
    for r in RESULTS:
        print('  ', r)
    print('ALL AUDITOR1 PIPELINE CERTIFICATES VALID' if all(r[-1] for r in RESULTS) else 'SOME CERTIFICATE FAILED')


if __name__ == '__main__':
    main()
