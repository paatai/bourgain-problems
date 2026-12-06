"""Integer normed bilinear maps used as reference families (exact).

Cayley-Dickson doubling (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)) on R^(2^k);
k <= 3 gives R, C, H, O (composition algebras; verified exactly by verify_composition).

A bilinear map f: R^n1 x R^n2 -> R^r is stored as the list of matrices N^s with
f_s(xi, eta) = eta^T N^s xi  (so N^s is n2 x n1, N^s[j][i] = coefficient of xi_i eta_j).
"""
from fractions import Fraction

from exact_la import ZERO, ONE, Q, zeros, transpose, rank, flatten


def conj(x):
    return [x[0]] + [-v for v in x[1:]]


def cd_mult(x, y):
    n = len(x)
    if n == 1:
        return [x[0] * y[0]]
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    ac = cd_mult(a, c)
    db = cd_mult(conj(d), b)
    da = cd_mult(d, a)
    bc = cd_mult(b, conj(c))
    return [p - q for p, q in zip(ac, db)] + [p + q for p, q in zip(da, bc)]


def unit(k, n):
    v = [0] * n
    v[k] = 1
    return v


def structure_constants(dim):
    """C[p][q] = coordinate vector of e_p e_q in the Cayley-Dickson algebra of dimension dim."""
    return [[cd_mult(unit(p, dim), unit(q, dim)) for q in range(dim)] for p in range(dim)]


def alg_mult(x, y):
    return cd_mult(list(x), list(y))


def bilinear_to_matrices(f, n1, n2, r):
    """Matrices N^s (n2 x n1) with eta^T N^s xi = f(xi, eta)_s, f bilinear given as a python function."""
    N = [[[ZERO] * n1 for _ in range(n2)] for _ in range(r)]
    for i in range(n1):
        for j in range(n2):
            z = f(unit(i, n1), unit(j, n2))
            assert len(z) == r
            for s in range(r):
                N[s][j][i] = Q(z[s])
    return N


def matrices_to_bilinear_value(N, xi, eta):
    return [sum((eta[j] * N[s][j][i] * xi[i] for j in range(len(eta)) for i in range(len(xi))), ZERO)
            for s in range(len(N))]


def left_mult_matrices(dim):
    """L_{e_p}, p = 0..dim-1: matrices with L_{e_p} y = e_p y."""
    C = structure_constants(dim)
    return [[[Q(C[p][q][s]) for q in range(dim)] for s in range(dim)] for p in range(dim)]


def restricted_product(dim, U1, U2):
    """f(xi, eta) = (U1 xi)(U2 eta) in the Cayley-Dickson algebra of dimension dim;
    U1, U2 are lists of basis vectors (each of length dim)."""
    n1, n2 = len(U1), len(U2)

    def f(xi, eta):
        x = [sum((Q(xi[i]) * Q(U1[i][p]) for i in range(n1)), ZERO) for p in range(dim)]
        y = [sum((Q(eta[j]) * Q(U2[j][p]) for j in range(n2)), ZERO) for p in range(dim)]
        return cd_mult(x, y)

    return bilinear_to_matrices(f, n1, n2, dim)


def map_10_10_16():
    """f((a,al),(b,be)) = (ab - conj(be) al, be a + al conj(b)),  a,b in O, al,be in C = span(e0,e1) in O.

    Normed: |f|^2 = (|a|^2+|al|^2)(|b|^2+|be|^2), because the cross term equals
    2<a, conj(be)(al conj(b)) - (conj(be) al) conj(b)> = 0 (conj(be), al lie in R[e1]; Artin's theorem).
    Coordinates: xi = (a_0..a_7, al_0, al_1), eta = (b_0..b_7, be_0, be_1)."""
    def emb(c2):
        return [c2[0], c2[1], 0, 0, 0, 0, 0, 0]

    def f(xi, eta):
        a, al = xi[:8], emb(xi[8:10])
        b, be = eta[:8], emb(eta[8:10])
        first = [p - q for p, q in zip(cd_mult(a, b), cd_mult(conj(be), al))]
        second = [p + q for p, q in zip(cd_mult(be, a), cd_mult(al, conj(b)))]
        return first + second

    return bilinear_to_matrices(f, 10, 10, 16)


def restrict_matrices(N, keep_xi, keep_eta):
    """Restrict a bilinear family to coordinate subspaces (lists of kept coordinate indices)."""
    return [[[Ns[j][i] for i in keep_xi] for j in keep_eta] for Ns in N]


def restrict_to_subspaces(N, P1, P2):
    """f'(u, v) = f(P1 u, P2 v): N'^s = P2^T N^s P1, with P1 (n1 x m1), P2 (n2 x m2) rational."""
    from exact_la import matmul
    P2t = transpose(P2)
    return [matmul(matmul(P2t, Ns), P1) for Ns in N]


def components_rank(N):
    return rank([flatten(Ns) for Ns in N])
