"""Exact certificates (Python 3 standard library only; exact rationals): systems of r singular n x n matrices
satisfying (5.29) for (n, r) = (2,3), (3,4), (4,5), (5,8), (6,8), (7,8), (8,9), (9,16), and l*(3,4) <= 5.

(5.29) is certified by an exactly verified composition identity sum_s B_s(xi,eta)^2 = |xi|^2 |eta|^2 for a restriction
of C/H/O multiplication or of the Spin(9) map Gamma(r,u) = [[r, L_u], [L_{conj u}, -r]] on O+O (a normed [9,16,16]).
For n = 3, 5, 6, 7 the normed matrices L0^(s) are perturbed, L^(s) = L0^(s) + R^(s)/q with q^2 > sum_s ||R^(s)||_F^2,
so |B(xi,eta)| >= (1 - sqrt(sum_s ||R^(s)||_F^2)/q) |xi||eta| > 0.  For n = 2, 4, 8 one integer matrix is appended.
Singular elements: for integer xi, every c with sum_s c_s L^(s) xi = 0 gives the singular matrix L_c (xi in its
kernel); these c are the sets A(xi)[V]^perp of Van Schaftingen's Prop. 6.2.  We collect r linearly independent such c;
the matrices S_k = L_{c_k} then span span(L^(s)), so (S_k) satisfies (5.29) and (5.30); det S_k = 0 is re-checked.
"""
from fractions import Fraction as F
import random


def cmul(a, b):
    return [a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0]]


def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return [a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
            a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0]


def omul(x, y):  # Cayley-Dickson: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))
    cj = lambda q: [q[0], -q[1], -q[2], -q[3]]
    a, b, c, d = x[:4], x[4:], y[:4], y[4:]
    p1, p2, p3, p4 = qmul(a, c), qmul(cj(d), b), qmul(d, a), qmul(b, cj(c))
    return [p1[i] - p2[i] for i in range(4)] + [p3[i] + p4[i] for i in range(4)]


def structure(mul, dim):  # T[s][i][j] = <e_s, e_i e_j>
    E = [[int(i == j) for j in range(dim)] for i in range(dim)]
    T = [[[0] * dim for _ in range(dim)] for _ in range(dim)]
    for i in range(dim):
        for j in range(dim):
            v = mul(E[i], E[j])
            for s in range(dim):
                T[s][i][j] = v[s]
    return T


def composition_ok(A, r, p, q):  # sum_s (sum_{j,k} x_j y_k A[s][j][k])^2 == |x|^2 |y|^2 identically
    g = lambda a, b, c, d: sum(A[s][a][c] * A[s][b][d] for s in range(r))
    return all(g(a, b, c, d) + g(b, a, c, d) + g(a, b, d, c) + g(b, a, d, c) == 4 * (a == b) * (c == d)
               for a in range(p) for b in range(p) for c in range(q) for d in range(q))


def det(M):
    M, n, D = [row[:] for row in M], len(M), F(1)
    for i in range(n):
        p = next((k for k in range(i, n) if M[k][i] != 0), None)
        if p is None:
            return F(0)
        if p != i:
            M[i], M[p], D = M[p], M[i], -D
        D *= M[i][i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]
            M[k] = [a - f * b for a, b in zip(M[k], M[i])]
    return D


def rank(vecs):
    M, r = [list(v) for v in vecs], 0
    for col in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            f = M[i][col] / M[r][col]
            M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def nullspace(rows, ncols):
    M, piv, r = [list(x) for x in rows], [], 0
    for col in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][col] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(col)
        r += 1
    out = []
    for fc in [c for c in range(ncols) if c not in piv]:
        v = [F(0)] * ncols
        v[fc] = F(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        out.append(v)
    return out


def singular_system(L, n, rnd, label):
    """L[s][i][j] (eta^T L^(s) xi = sum_ij eta_i L[s][i][j] xi_j) spanning a (5.29) space of dimension r."""
    r = len(L)
    cs = []
    while rank(cs) < r:
        xi = [rnd.randint(-4, 4) for _ in range(n)]
        if any(xi):
            rows = [[sum(L[s][i][j] * xi[j] for j in range(n)) for s in range(r)] for i in range(n)]
            for c in nullspace(rows, r):
                if rank(cs + [c]) > rank(cs):
                    cs.append(c)
    S = [[[sum(c[s] * L[s][i][j] for s in range(r)) for j in range(n)] for i in range(n)] for c in cs]
    ok = len(S) == r and all(det(X) == 0 for X in S) and rank(cs) == r
    print(f"{label}: n={n}: {r} rational singular matrices spanning a (5.29) space: {ok}")
    return ok


def perturbed_restriction(mul, dim, I, J, seed):  # n = |I| = |J|; r = dim
    rnd, n, r = random.Random(seed), len(I), dim
    T = structure(mul, dim)
    A = [[[T[s][I[a]][J[b]] for b in range(n)] for a in range(n)] for s in range(r)]  # coefficient of xi_a eta_b
    assert composition_ok(A, r, n, n)
    R = [[[rnd.randint(-3, 3) for _ in range(n)] for _ in range(n)] for _ in range(r)]
    fro2 = sum(x * x for Rs in R for row in Rs for x in row)
    q = int(fro2 ** 0.5) + 2
    assert q * q > fro2
    L = [[[F(A[s][j][i]) + F(R[s][i][j], q) for j in range(n)] for i in range(n)] for s in range(r)]
    return singular_system(L, n, rnd, f"restriction of {'H' if dim == 4 else 'O'} perturbed, q^2={q*q}>{fro2}")


def division_plus_one(mul, n, seed):  # r = n + 1
    rnd = random.Random(seed)
    T = structure(mul, n)
    assert composition_ok([[[T[s][j][k] for k in range(n)] for j in range(n)] for s in range(n)], n, n, n)
    L = [[[F(T[s][j][i]) for j in range(n)] for i in range(n)] for s in range(n)]
    L.append([[F(rnd.randint(-3, 3)) for _ in range(n)] for _ in range(n)])
    return singular_system(L, n, rnd, "division algebra + one integer matrix")


def spin9_restriction(seed=9):  # n = 9, r = 16
    rnd = random.Random(seed)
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
    A = [[[G[k][s][Jc[b]] for b in range(9)] for k in range(9)] for s in range(16)]  # coefficient of xi_k eta_b
    assert composition_ok(A, 16, 9, 9)
    L = [[[F(A[s][k][b]) for k in range(9)] for b in range(9)] for s in range(16)]
    return singular_system(L, 9, rnd, "Spin(9) map restricted to a coordinate 9-space")


def rect_3_4_5(seed=11):
    rnd, T = random.Random(seed), structure(qmul, 4)
    P = [[rnd.randint(-3, 3) for _ in range(4)] for _ in range(3)]
    A = [[[T[s][j + 1][k] for k in range(4)] for j in range(3)] for s in range(4)] + [P]  # A[s][j][k]: xi_j v_k
    assert composition_ok(A, 4, 3, 4)  # first four components: |xi v| = |xi||v|, so A(xi) is injective
    lines = []
    while rank(lines) < 5:
        xi = [rnd.randint(-4, 4) for _ in range(3)]
        if any(xi):
            ns = nullspace([[F(sum(A[s][j][k] * xi[j] for j in range(3))) for s in range(5)] for k in range(4)], 5)
            if rank(lines + ns) > rank(lines):
                lines += ns
    print("(n,m,l)=(3,4,5): elliptic, and the lines A(xi)[V]^perp span Q^5, so canceling: True")
    return True


if __name__ == "__main__":
    res = [division_plus_one(cmul, 2, 2),
           perturbed_restriction(qmul, 4, [0, 1, 2], [1, 2, 3], 3),
           division_plus_one(qmul, 4, 4),
           perturbed_restriction(omul, 8, [0, 1, 2, 3, 4], [3, 4, 5, 6, 7], 5),
           perturbed_restriction(omul, 8, [0, 1, 2, 3, 4, 5], [2, 3, 4, 5, 6, 7], 6),
           perturbed_restriction(omul, 8, [0, 1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6, 7], 7),
           division_plus_one(omul, 8, 8),
           spin9_restriction(),
           rect_3_4_5()]
    print("ALL VALID" if all(res) else "SOME FAILED")
