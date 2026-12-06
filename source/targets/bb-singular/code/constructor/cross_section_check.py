"""Exact checks (Python 3 standard library only, exact rationals) for CONSTRUCTOR.md.

Key Lemma (CONSTRUCTOR.md, Lemma 3.1).  For M_1..M_{m+1} in R^{m x n} let G(xi) be the (m+1) x m matrix whose s-th
row is (M_s xi)^T, and nu_s(xi) = (-1)^(s+m+1) det G(xi)_{hat s} (row s deleted, s = 1..m+1).  Then
sum_s nu_s(xi) M_s xi = 0, and if nu_1..nu_{m+1} are linearly independent forms then span(M_s) is spanned by
matrices with nontrivial kernel.

This script checks, in exact arithmetic:
 (A) the identity sum_s nu_s(xi) M_s xi = 0 at random integer xi for random integer tuples;
 (B) the bidiagonal tuple E_s xi = xi_1 e_s + xi_2 e_{s-1} gives nu_s = +-xi_1^(s-1) xi_2^(m+1-s);
 (C) consistency with known failures: for the hyperplane restrictions of quaternion (n = 3) and octonion (n = 7)
     multiplication, which are NOT spanned by singular elements, the forms nu_s are linearly dependent (rank of the
     evaluation matrix on the unisolvent set {alpha in Z_{>=0}^n : |alpha| = n} is <= n), while a small rational
     perturbation makes them independent;
 (D) explicit certificates r(n) <= max(n#n, n+1) for n = 2..9 by the Key Lemma: a normed bilinear map (restriction
     of C/H/O multiplication or the Spin(9) map) is perturbed by eps * (bidiagonal tuple), (N) is certified by the
     composition identity plus a Frobenius bound, and independence of nu for the subtuples (1..n, k) is certified
     by a full-rank evaluation matrix.
"""
from fractions import Fraction as F
import itertools
import random


def det(M):
    M, n, D = [list(map(F, row)) for row in M], len(M), F(1)
    for i in range(n):
        p = next((k for k in range(i, n) if M[k][i] != 0), None)
        if p is None:
            return F(0)
        if p != i:
            M[i], M[p], D = M[p], M[i], -D
        D *= M[i][i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]
            if f:
                M[k] = [a - f * b for a, b in zip(M[k], M[i])]
    return D


def rank(rows):
    M, r = [list(map(F, v)) for v in rows], 0
    ncol = len(M[0]) if M else 0
    for col in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            f = M[i][col] / M[r][col]
            if f:
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def matvec(M, x):
    return [sum(F(a) * b for a, b in zip(row, x)) for row in M]


def nu(Ms, xi):
    """Ms: list of m+1 matrices (m rows, n columns).  Returns the vector nu(xi) of length m+1."""
    k, m = len(Ms), len(Ms[0])
    G = [matvec(Ms[s], xi) for s in range(k)]
    return [(-1) ** (s + 1 + m + 1) * det(G[:s] + G[s + 1:]) for s in range(k)]


def compositions(n, m):
    """All alpha in Z_{>=0}^n with |alpha| = m (a unisolvent set for forms of degree m in n variables)."""
    if n == 1:
        yield (m,)
        return
    for a in range(m + 1):
        for rest in compositions(n - 1, m - a):
            yield (a,) + rest


def nu_rank(Ms, n, points=None):
    pts = list(compositions(n, len(Ms[0]))) if points is None else points
    cols = [nu(Ms, list(p)) for p in pts]
    return rank([[c[s] for c in cols] for s in range(len(Ms))])


def bidiagonal(m, n):
    """E_s xi = xi_1 e_s + xi_2 e_{s-1}, s = 1..m+1 (e_0 = e_{m+1} = 0); E_s in R^{m x n}."""
    out = []
    for s in range(1, m + 2):
        E = [[0] * n for _ in range(m)]
        if s <= m:
            E[s - 1][0] = 1
        if 2 <= s <= m + 1:
            E[s - 2][1] = 1
        out.append(E)
    return out


# ---------------------------------------------------------------- algebras
def cmul(a, b):
    return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]


def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return [a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3, a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
            a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1, a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0]


def omul(x, y):  # Cayley-Dickson: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))
    cj = lambda q: [q[0], -q[1], -q[2], -q[3]]
    a, b, c, d = x[:4], x[4:], y[:4], y[4:]
    p1, p2, p3, p4 = qmul(a, c), qmul(cj(d), b), qmul(d, a), qmul(b, cj(c))
    return [p1[i] - p2[i] for i in range(4)] + [p3[i] + p4[i] for i in range(4)]


def restriction_matrices(mul, dim, I, J):
    """L^(s) with eta^T L^(s) xi = <e_s, x(xi) y(eta)>, x(xi) = sum xi_a e_{I[a]}, y(eta) = sum eta_b e_{J[b]}."""
    E = [[int(i == j) for j in range(dim)] for i in range(dim)]
    T = [[mul(E[i], E[j]) for j in range(dim)] for i in range(dim)]
    n = len(I)
    return [[[T[I[a]][J[b]][s] for a in range(n)] for b in range(n)] for s in range(dim)]


def spin9_matrices():
    """Normed [9,16,16]: Gamma(r,u) = [[r, L_u],[L_conj(u), -r]] restricted to a coordinate 9-space."""
    E = [[int(i == j) for j in range(8)] for i in range(8)]
    lm = lambda u: [[omul(u, E[j])[i] for j in range(8)] for i in range(8)]
    G = [[[(1 if i < 8 else -1) * (i == j) for j in range(16)] for i in range(16)]]
    for k in range(8):
        Lu, Lub = lm(E[k]), lm([E[k][0]] + [-x for x in E[k][1:]])
        M = [[0] * 16 for _ in range(16)]
        for a in range(8):
            for b in range(8):
                M[a][8 + b], M[8 + a][b] = Lu[a][b], Lub[a][b]
        G.append(M)
    Jc = [0, 1, 2, 3, 4, 8, 9, 10, 11]
    # component s of the bilinear map: sum_{k,b} xi_k eta_b G[k][s][Jc[b]]; matrix L^(s)[b][k]
    return [[[G[k][s][Jc[b]] for k in range(9)] for b in range(9)] for s in range(16)]


def composition_ok(L):
    """sum_s (eta^T L^(s) xi)^2 == |xi|^2 |eta|^2 identically (polarized check on basis vectors)."""
    r, n = len(L), len(L[0])
    g = lambda b1, b2, a1, a2: sum(L[s][b1][a1] * L[s][b2][a2] for s in range(r))
    return all(g(b1, b2, a1, a2) + g(b2, b1, a1, a2) + g(b1, b2, a2, a1) + g(b2, b1, a2, a1)
               == 4 * (b1 == b2) * (a1 == a2)
               for b1 in range(n) for b2 in range(n) for a1 in range(n) for a2 in range(n))


def certificate(L0, n, label, rnd):
    """L0: normed family (composition identity), d = len(L0) >= n + 1 matrices of size n x n.
    Perturb by eps * B where B_s = E_s (s <= n), B_s = E_{n+1} (s > n), E = bidiagonal(n, n)."""
    d = len(L0)
    assert d >= n + 1 and composition_ok(L0)
    E = bidiagonal(n, n)
    B = [E[s] if s < n else E[n] for s in range(d)]
    fro2 = sum(x * x for Bs in B for row in Bs for x in row)
    for q in range(2, 200):
        eps = F(1, q)
        if eps * eps * fro2 >= 1:  # need |eps| * sqrt(sum ||B_s||_F^2) < 1 for (N)
            continue
        L = [[[F(L0[s][i][j]) + eps * B[s][i][j] for j in range(n)] for i in range(n)] for s in range(d)]
        pts = [[rnd.randint(-5, 5) for _ in range(n)] for _ in range(3 * (n + 1))]
        ok = all(nu_rank([L[i] for i in range(n)] + [L[k]], n, pts) == n + 1 for k in range(n, d))
        if ok:
            print(f"  {label}: n={n}, d={d}: eps=1/{q}, eps^2*sum||B||_F^2 = {eps*eps*fro2} < 1 so (N) holds;"
                  f" nu independent for all subtuples (1..n,k): span is (N)+(S) -> r({n}) <= {d}")
            return True
    print(f"  {label}: FAILED")
    return False


if __name__ == "__main__":
    rnd = random.Random(2026)
    allok = True

    print("(A) identity sum_s nu_s(xi) M_s xi = 0 on random integer data")
    okA = True
    for (m, n) in [(2, 2), (3, 3), (4, 4), (5, 5), (3, 5), (5, 3), (4, 2), (6, 4)]:
        for _ in range(5):
            Ms = [[[rnd.randint(-3, 3) for _ in range(n)] for _ in range(m)] for _ in range(m + 1)]
            xi = [rnd.randint(-4, 4) for _ in range(n)]
            v = nu(Ms, xi)
            res = [sum(v[s] * matvec(Ms[s], xi)[i] for s in range(m + 1)) for i in range(m)]
            okA &= all(x == 0 for x in res)
    print("   ", okA)
    allok &= okA

    print("(B) bidiagonal tuple: nu_s = +- xi1^(s-1) xi2^(m+1-s)")
    okB = True
    for (m, n) in [(2, 2), (3, 3), (5, 5), (8, 8), (12, 12), (4, 3), (3, 6)]:
        E = bidiagonal(m, n)
        for _ in range(4):
            xi = [rnd.randint(-5, 5) for _ in range(n)]
            v = nu(E, xi)
            okB &= all(abs(v[s - 1]) == abs(F(xi[0]) ** (s - 1) * F(xi[1]) ** (m + 1 - s)) for s in range(1, m + 2))
        okB &= nu_rank(E, n, [[rnd.randint(-5, 5) for _ in range(n)] for _ in range(2 * m + 4)]) == m + 1
    print("   ", okB)
    allok &= okB

    print("(C) hyperplane restrictions of H (n=3) and O (n=7): nu dependent; perturbation: independent")
    for (mul, dim, I, J) in [(qmul, 4, [0, 1, 2], [1, 2, 3]), (omul, 8, list(range(7)), list(range(1, 8)))]:
        L = restriction_matrices(mul, dim, I, J)
        n = len(I)
        assert composition_ok(L)
        r_full = nu_rank(L, n)  # full unisolvent set: exact rank of the coefficient matrix
        Lp = [[[F(x) + F(rnd.randint(-3, 3), 97) for x in row] for row in Ls] for Ls in L]
        r_pert = nu_rank(Lp, n, [[rnd.randint(-5, 5) for _ in range(n)] for _ in range(3 * (n + 1))])
        print(f"    n={n}: rank(nu coefficients) = {r_full} (dependent iff < {n+1}); perturbed: {r_pert}")
        allok &= (r_full <= n) and (r_pert == n + 1)

    print("(D) certificates r(n) <= max(n#n, n+1), n = 2..9, via the Key Lemma")
    fam = [
        (2, [restriction_matrices(cmul, 2, [0, 1], [0, 1])], "C + one matrix"),
        (3, [restriction_matrices(qmul, 4, [0, 1, 2], [1, 2, 3])], "H restricted"),
        (4, [restriction_matrices(qmul, 4, [0, 1, 2, 3], [0, 1, 2, 3])], "H + one matrix"),
        (5, [restriction_matrices(omul, 8, [0, 1, 2, 3, 4], [3, 4, 5, 6, 7])], "O restricted"),
        (6, [restriction_matrices(omul, 8, [0, 1, 2, 3, 4, 5], [2, 3, 4, 5, 6, 7])], "O restricted"),
        (7, [restriction_matrices(omul, 8, list(range(7)), list(range(1, 8)))], "O restricted"),
        (8, [restriction_matrices(omul, 8, list(range(8)), list(range(8)))], "O + one matrix"),
        (9, [spin9_matrices()], "Spin(9) map restricted"),
    ]
    for n, (L0,), label in fam:
        if len(L0) == n:  # n in {2,4,8}: append one matrix (zero matrix; the perturbation supplies E_{n+1})
            L0 = L0 + [[[0] * n for _ in range(n)]]
            # the composition identity is unaffected by a zero component
        allok &= certificate(L0, n, label, rnd)

    print("ALL VALID" if allok else "SOME FAILED")
