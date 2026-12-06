"""AUDITOR2, bb-singular: exact tests of CONSTRUCTOR.md Prop. 3.4, Thm 5.4 / Remark 5.6 and Cor. 4.3.

Standard library only; all arithmetic is exact (Python integers and Fractions).

Conventions as in CONSTRUCTOR.md: a space is spanned by M_1..M_l in R^{m x n}; G(xi) has rows (M_s xi)^T;
for an (m+1)-subset T, nu^T_s = (-1)^(pos(s)+m+1) det G(xi)_{T minus s}, pos(s) = 1-based position of s in T.

Prop. 3.4(a): if the sampled vectors nu^T(xi) span R^l, the space satisfies (S).  This is a certificate.
A sampled rank < l is not a proof of failure; in the failure cases below the annihilator is known in closed
form (lambda = coefficient of I: if M_c = c_I I + skew and M_c xi = 0 then c_I |xi|^2 = xi^T M_c xi = 0),
and the script checks lambda . nu^T(xi) = 0 at every sampled point.

Cor. 4.3 certificates: (N) of span(A + eps B) from the Hurwitz identity sum_s (u^T A_s xi)^2 = |u|^2 |xi|^2
(checked exactly in polarized form) and eps^2 sum_s |B_s|_F^2 < 1; (S) from Lemma 3.1(b) applied to the
subtuples (1..m, k), whose m+1 forms nu are certified independent by a full-rank exact evaluation matrix.
"""
import itertools
import random
from fractions import Fraction

RNG = random.Random(20261205)


# ---------------------------------------------------------------- exact linear algebra
def det_int(rows):
    """Bareiss fraction-free determinant of an integer matrix."""
    a = [list(r) for r in rows]
    n = len(a)
    if n == 0:
        return 1
    sign, prev = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            for i in range(k + 1, n):
                if a[i][k] != 0:
                    a[k], a[i] = a[i], a[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[n - 1][n - 1]


def rank_q(rows):
    a = [[Fraction(x) for x in r] for r in rows]
    if not a:
        return 0
    rk, ncol = 0, len(a[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(a)) if a[i][c] != 0), None)
        if piv is None:
            continue
        a[rk], a[piv] = a[piv], a[rk]
        for i in range(len(a)):
            if i != rk and a[i][c] != 0:
                f = a[i][c] / a[rk][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[rk])]
        rk += 1
    return rk


def matvec(M, x):
    return [sum(mij * xj for mij, xj in zip(row, x)) for row in M]


def zeros(m, n):
    return [[0] * n for _ in range(m)]


def mat_add(A, B, c=1):
    return [[a + c * b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


# ---------------------------------------------------------------- octonions
def octonion_table():
    """e_i e_j = sgn * e_k; Fano lines (i, i+1, i+3) mod 7 on indices 1..7; e_0 = 1."""
    T = {}
    for i in range(8):
        T[(0, i)] = (1, i)
        T[(i, 0)] = (1, i)
    for i in range(1, 8):
        T[(i, i)] = (-1, 0)
    for i in range(1, 8):
        a, b, c = i, (i % 7) + 1, ((i + 2) % 7) + 1
        for (x, y, z) in [(a, b, c), (b, c, a), (c, a, b)]:
            T[(x, y)] = (1, z)
            T[(y, x)] = (-1, z)
    return T


OT = octonion_table()


def omul(x, y):
    out = [0] * 8
    for i in range(8):
        if x[i] == 0:
            continue
        for j in range(8):
            if y[j] == 0:
                continue
            s, k = OT[(i, j)]
            out[k] += s * x[i] * y[j]
    return out


def check_octonion_composition(trials=200):
    for _ in range(trials):
        x = [RNG.randint(-9, 9) for _ in range(8)]
        y = [RNG.randint(-9, 9) for _ in range(8)]
        if sum(v * v for v in omul(x, y)) != sum(v * v for v in x) * sum(v * v for v in y):
            return False
    return True


def bilinear_mats(Aidx, Bidx, Sidx):
    """M_s in R^{|Bidx| x |Aidx|} with u^T M_s xi = coefficient of e_s in (sum xi_j e_Aidx[j]) (sum u_i e_Bidx[i])."""
    Ms = []
    for s in Sidx:
        M = zeros(len(Bidx), len(Aidx))
        for i, b in enumerate(Bidx):
            for j, a in enumerate(Aidx):
                sg, k = OT[(a, b)]
                if k == s:
                    M[i][j] = sg
        Ms.append(M)
    return Ms


def hurwitz_identity(Ms):
    """Exact check of sum_s (u^T M_s xi)^2 = |u|^2 |xi|^2 for all u, xi, in polarized form:
    for all row indices i <= k: sum_s (r_si^T r_sk + r_sk^T r_si) = 2 delta_ik I_n, r_si = row i of M_s."""
    m, n = len(Ms[0]), len(Ms[0][0])
    for i in range(m):
        for k in range(i, m):
            for p in range(n):
                for q in range(n):
                    tot = sum(M[i][p] * M[k][q] + M[k][p] * M[i][q] for M in Ms)
                    if tot != (2 if (i == k and p == q) else 0):
                        return False
    return True


# ---------------------------------------------------------------- cross-product sections
def nu_subset(G, T, m):
    vec = {}
    for pos, s in enumerate(T, start=1):
        rows = [G[t] for t in T if t != s]
        vec[s] = (-1) ** (pos + m + 1) * det_int(rows)
    return vec


def sampled_nuT_rank(Ms, points, annihilator=None):
    l, m = len(Ms), len(Ms[0])
    vecs, ann_ok = [], True
    for xi in points:
        G = [matvec(M, xi) for M in Ms]
        for T in itertools.combinations(range(l), m + 1):
            d = nu_subset(G, T, m)
            v = [d.get(s, 0) for s in range(l)]
            vecs.append(v)
            if annihilator is not None and sum(a * b for a, b in zip(annihilator, v)) != 0:
                ann_ok = False
    return rank_q(vecs), ann_ok


def rand_points(n, k, lo=-6, hi=6):
    return [[RNG.randint(lo, hi) for _ in range(n)] for _ in range(k)]


def bidiagonal(m, n):
    out = []
    for s in range(1, m + 2):
        E = zeros(m, n)
        if s <= m:
            E[s - 1][0] = 1
        if s >= 2:
            E[s - 2][1] = 1
        out.append(E)
    return out


def rank_int(M):
    return rank_q(M)


def random_rank_matrix(n, r):
    while True:
        X = [[RNG.randint(-3, 3) for _ in range(r)] for _ in range(n)]
        Y = [[RNG.randint(-3, 3) for _ in range(n)] for _ in range(r)]
        M = matmul(X, Y)
        if rank_int(M) == r:
            return M


def skew_basis(n):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            K = zeros(n, n)
            K[i][j], K[j][i] = 1, -1
            out.append(K)
    return out


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def in_span(Ms, X):
    flat = [sum(M, []) for M in Ms]
    return rank_q(flat + [sum(X, [])]) == rank_q(flat)


# ---------------------------------------------------------------- Cor. 4.3 certificate
def cor43_certificate(A, n, m, eps, npts=None):
    l = len(A)
    E = bidiagonal(m, n)
    B = E[:m] + [E[m]] * (l - m)
    frob = sum(sum(x * x for row in Bs for x in row) for Bs in B)
    N_ok = hurwitz_identity(A) and eps * eps * frob < 1
    C = [mat_add(As, Bs, eps) for As, Bs in zip(A, B)]
    den = eps.denominator
    Cint = [[[int(x * den) for x in row] for row in M] for M in C]  # scaling by den does not change spans or nu-ranks
    S_ok = True
    npts = npts or (m + 1) + 4
    for k in range(m, l):
        sub = Cint[:m] + [Cint[k]]
        pts = rand_points(n, npts)
        ev = []
        for xi in pts:
            G = [matvec(M, xi) for M in sub]
            d = nu_subset(G, tuple(range(m + 1)), m)
            ev.append([d[s] for s in range(m + 1)])
        if rank_q(ev) != m + 1:
            S_ok = False
    return N_ok, frob, S_ok


if __name__ == "__main__":
    ok = True
    comp = check_octonion_composition()
    print(f"[0] octonion table is a composition algebra (|xy|^2=|x|^2|y|^2 on 200 random integer pairs): {comp}")
    ok &= comp

    # --- (1) Prop 3.4 on non-generated (N)-spaces: R I + Skew_4.
    I4 = eye(4)
    V = [I4] + skew_basis(4)
    rk, ann = sampled_nuT_rank(V, rand_points(4, 10), annihilator=[1] + [0] * 6)
    print(f"[1] R I + Skew_4 (l=7, m=4): sampled rank of nu^T = {rk} (expected 6 < 7); lambda=e_I annihilates: {ann}")
    ok &= (rk == 6 and ann)

    # --- (2) octonion hyperplane restriction Im O x Im O -> O (n=7, l=8): R I + W_7.
    idx = list(range(1, 8))
    V0 = bilinear_mats(idx, idx, list(range(8)))
    hur = hurwitz_identity(V0)
    neg_id = V0[0] == [[-int(i == j) for j in range(7)] for i in range(7)]
    skew = all(M[i][j] == -M[j][i] for M in V0[1:] for i in range(7) for j in range(7))
    rk, ann = sampled_nuT_rank(V0, rand_points(7, 12), annihilator=[1] + [0] * 7)
    print(f"[2] Im O x Im O: Hurwitz identity {hur}; M_0=-I {neg_id}; M_1..M_7 skew {skew}; "
          f"sampled rank {rk} (expected 7 < 8); annihilator ok {ann}")
    ok &= hur and neg_id and skew and rk == 7 and ann

    # --- (3) Remark 5.6 (FAILED variant) with M invertible and M NOT in V_0: M = I + K', K' skew, K' not in W_7.
    Kp = zeros(7, 7)
    Kp[0][1], Kp[1][0] = 1, -1
    M_inv = mat_add(eye(7), Kp)
    notin = not in_span(V0, M_inv)
    invertible = det_int(M_inv) != 0
    V3 = V0 + [M_inv]
    # basis (M_0 = -I, M_1..M_7, I + K'): the coefficient of I in M_c is c_8 - c_0
    rk, ann = sampled_nuT_rank(V3, rand_points(7, 14), annihilator=[-1] + [0] * 7 + [1])
    print(f"[3] n=7, V_0 = R I + W_7 (dim 8 = 7#7), M = I + K' invertible, M not in V_0: {notin and invertible}; "
          f"dim V = {rank_q([sum(M, []) for M in V3])}; sampled rank {rk} (expected 8 < 9); annihilator ok {ann}")
    ok &= notin and invertible and rk == 8 and ann

    # --- (4) Thm 5.4 (n=7 odd, j=2): V_0 + R M with rank(M) = 5 is generated.
    M5 = random_rank_matrix(7, 5)
    V4 = V0 + [M5]
    rk, _ = sampled_nuT_rank(V4, rand_points(7, 14))
    print(f"[4] n=7, V_0 = R I + W_7, rank(M)=5: dim V = {rank_q([sum(M, []) for M in V4])}; "
          f"sampled rank {rk} (expected 9: (S) certified by Prop 3.4(a))")
    ok &= rk == 9

    # --- (5) n=3: Theorem 5.4 with rank-1 M, and the invertible variant with M not in V_0 (dim 5 = C(3,2)+2).
    I3 = eye(3)
    W3 = [I3] + skew_basis(3)
    M1 = random_rank_matrix(3, 1)
    rk1, _ = sampled_nuT_rank(W3 + [M1], rand_points(3, 12))
    while True:
        Mi = [[RNG.randint(-3, 3) for _ in range(3)] for _ in range(3)]
        if det_int(Mi) != 0 and not in_span(W3, Mi):
            break
    rk2, _ = sampled_nuT_rank(W3 + [Mi], rand_points(3, 12))
    rk0, ann0 = sampled_nuT_rank(W3, rand_points(3, 12), annihilator=[1, 0, 0, 0])
    print(f"[5] n=3, V_0 = R I + Skew_3: V_0 alone rank {rk0} (expected 3 < 4, ann ok {ann0}); "
          f"+ rank-1 M: rank {rk1} (expected 5); + invertible M not in V_0: rank {rk2} "
          f"(expected 5, i.e. the n=3 example of Remark 5.6 fails only when M lies in V_0)")
    ok &= rk0 == 3 and ann0 and rk1 == 5 and rk2 == 5

    # --- (6) even n: Theorem 5.4 with j=1.
    H = [0, 1, 2, 4]  # quaternion subalgebra spanned by e_0 and the Fano line (1,2,4)
    VH = bilinear_mats(H, H, H)
    M3 = random_rank_matrix(4, 3)
    rkH0, _ = sampled_nuT_rank(VH, rand_points(4, 10))
    rkH, _ = sampled_nuT_rank(VH + [M3], rand_points(4, 10))
    print(f"[6a] n=4, V_0 = H (dim 4, Hurwitz {hurwitz_identity(VH)}): rank {rkH0} (dim = m, (S) impossible); "
          f"+ rank-3 M: rank {rkH} (expected 5)")
    ok &= hurwitz_identity(VH) and rkH == 5
    V6 = bilinear_mats(list(range(6)), list(range(6)), list(range(8)))
    M5b = random_rank_matrix(6, 5)
    rk6, _ = sampled_nuT_rank(V6 + [M5b], rand_points(6, 12))
    print(f"[6b] n=6, V_0 = O restricted [6,6,8] (Hurwitz {hurwitz_identity(V6)}), + rank-5 M: dim "
          f"{rank_q([sum(M, []) for M in V6 + [M5b]])}, rank {rk6} (expected 9)")
    ok &= hurwitz_identity(V6) and rk6 == 9

    # --- (7) Cor 4.3 certificates (independent implementation), rectangular and square.
    cases = [
        ("(n,m)=(4,6): octonions R^4 x R^6 -> R^8", 4, 6, bilinear_mats([0, 1, 2, 3], list(range(6)), list(range(8))),
         Fraction(1, 4)),
        ("(n,m)=(3,4): quaternions R^3 x R^4 -> R^4, padded to l=5", 3, 4, bilinear_mats([0, 1, 2], H, H) + [zeros(4, 3)],
         Fraction(1, 3)),
        ("(n,m)=(2,3): quaternions R^2 x R^3 -> R^4", 2, 3, bilinear_mats([0, 1], [0, 1, 2], H), Fraction(1, 3)),
        ("(n,m)=(5,5): octonions restricted, l=8", 5, 5, bilinear_mats(list(range(5)), list(range(5)), list(range(8))),
         Fraction(1, 4)),
        ("(n,m)=(6,6): octonions restricted, l=8", 6, 6, bilinear_mats(list(range(6)), list(range(6)), list(range(8))),
         Fraction(1, 4)),
        ("(n,m)=(7,7): Im O x Im O -> O, l=8", 7, 7, V0, Fraction(1, 4)),
    ]
    for name, n, m, A, eps in cases:
        N_ok, frob, S_ok = cor43_certificate(A, n, m, eps)
        print(f"[7] {name}: l={len(A)}, eps={eps}, sum|B_s|_F^2={frob}: (N) {N_ok}, (S) {S_ok}")
        ok &= N_ok and S_ok

    print("ALL VALID" if ok else "SOME FAILED")
