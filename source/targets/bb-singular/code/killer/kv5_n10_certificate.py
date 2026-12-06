"""KILLER: exact test of T1 at n = 10 (beyond the n <= 9 certificates):  r(10) = 16 ?

Lower bound: r(10) >= 10 # 10 >= 10 o 10 = 16 (Hopf-Stiefel).
Upper bound: Yiu's [10,10,16]_Z composition formula (consistently signed intercalate matrix, as printed in
arXiv:2606.10391, Section 4, after Yiu, Canad. Math. Bull. 30 (1987)).  We verify the composition identity
sum_k z_k^2 = |x|^2 |y|^2 ourselves (full polynomial expansion), so (5.29) holds exactly for the 16 matrices
L^(k) (eta^T L^(k) xi = z_k(xi, eta)).  Then:
 (a) unperturbed: dimension of the span of {c : L_c xi = 0} over many random integer xi (exact);
 (b) if (a) < 16: rational perturbation L = L0 + D with sum ||D||_F^2 < 1 (exact), then the same span test.
A span of dimension 16 with every collected L_c exactly singular certifies r(10) <= 16.
"""
import random
from fractions import Fraction as Fr

import sympy as sp

M = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
     [2, -1, 4, -3, 6, -5, -8, 7, 10, -9],
     [3, -4, -1, 2, 7, 8, -5, -6, 11, 12],
     [4, 3, -2, -1, 8, -7, 6, -5, 12, -11],
     [5, -6, -7, -8, -1, 2, 3, 4, 13, 14],
     [6, 5, -8, 7, -2, -1, -4, 3, 14, -13],
     [7, 8, 5, -6, -3, 4, -1, -2, 15, -16],
     [8, -7, 6, 5, -4, -3, 2, -1, 16, 15],
     [9, -10, -11, -12, -13, -14, -15, -16, -1, 2],
     [10, 9, -12, 11, -14, 13, 16, -15, -2, -1]]
N, R = 10, 16


def matrices():
    L = [[[0] * N for _ in range(N)] for _ in range(R)]
    for i in range(N):
        for j in range(N):
            k, sg = abs(M[i][j]) - 1, (1 if M[i][j] > 0 else -1)
            L[k][j][i] = sg  # eta_j L[k][j][i] xi_i  : z_k has term sg * x_i y_j with x = xi, y = eta
    return L


def composition_ok(L):
    x = sp.symbols("x0:10")
    y = sp.symbols("y0:10")
    z = [sum(L[k][j][i] * x[i] * y[j] for i in range(N) for j in range(N)) for k in range(R)]
    return sp.expand(sum(t ** 2 for t in z) - sum(t ** 2 for t in x) * sum(t ** 2 for t in y)) == 0


def nullspace(rows, ncols):
    A = [list(r) for r in rows]
    piv, r = [], 0
    for col in range(ncols):
        p = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        inv = 1 / Fr(A[r][col])
        A[r] = [Fr(v) * inv for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        piv.append(col)
        r += 1
    out = []
    for fc in [c for c in range(ncols) if c not in piv]:
        v = [Fr(0)] * ncols
        v[fc] = Fr(1)
        for i, pc in enumerate(piv):
            v[pc] = -A[i][fc]
        out.append(v)
    return out


def rank(vecs):
    if not vecs:
        return 0
    return sp.Matrix(vecs).rank()


def span_test(L, trials, seed):
    rnd = random.Random(seed)
    cs = []
    for _ in range(trials):
        xi = [rnd.randint(-5, 5) for _ in range(N)]
        if not any(xi):
            continue
        rows = [[sum(Fr(L[k][i][j]) * xi[j] for j in range(N)) for k in range(R)] for i in range(N)]
        for c in nullspace(rows, R):
            if rank(cs + [c]) > rank(cs):
                cs.append(c)
        if len(cs) == R:
            break
    return cs


def q(v):
    v = Fr(v)
    return sp.Rational(v.numerator, v.denominator)


def check_singular(L, cs):
    ok = True
    ranks = []
    for c in cs:
        Mc = sp.Matrix(N, N, lambda i, j: sum(q(c[k]) * q(L[k][i][j]) for k in range(R)))
        ok &= Mc.det(method="bareiss") == 0
        ranks.append(Mc.rank())
    return ok, sorted(set(ranks))


if __name__ == "__main__":
    L0 = matrices()
    print("composition identity for the [10,10,16] formula (exact expansion):", composition_ok(L0))
    print("the 16 matrices are linearly independent:", rank([sum(Lk, []) for Lk in L0]) == R)
    cs0 = span_test(L0, 80, 1)
    print("unperturbed: span of singular coefficient vectors over 80 random integer xi =", len(cs0))
    L = L0
    if len(cs0) < R:
        rnd = random.Random(10)
        qd = 60
        D = [[[rnd.randint(-1, 1) for _ in range(N)] for _ in range(N)] for _ in range(R)]
        fro2 = sum(v * v for Dk in D for row in Dk for v in row)
        print(f"perturbation D/q with q = {qd}: sum ||D/q||_F^2 = {fro2}/{qd * qd} = {fro2 / qd / qd:.4f} < 1:",
              fro2 < qd * qd)
        L = [[[Fr(L0[k][i][j]) + Fr(D[k][i][j], qd) for j in range(N)] for i in range(N)] for k in range(R)]
    cs = span_test(L, 80, 2)
    ok_det, rks = check_singular(L, cs)
    print(f"final system: {len(cs)} independent singular coefficient vectors (need 16); all det = 0: {ok_det};"
          f" ranks of these singular matrices: {rks}")
    print("RESULT: r(10) <= 16 certified exactly (hence r(10) = 16 with 10 o 10 = 16):",
          len(cs) == R and ok_det)
