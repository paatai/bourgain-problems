"""Lemma 14 of the paper.
(a) Step 2: for a complex SYMMETRIC k x k matrix Z there is K with  [Z] <= (2k)^{k/2} |det Z_KK|,
    [Z] = largest modulus of all minors (empty minor = 1).  Tested with random and with structured
    matrices, and by a random local search for the largest ratio [Z]/max_K |det Z_KK|.
    Control: for non-symmetric Z no such bound can hold (example).
(b) the matrix Z' of Step 2 (principal pivot transform): minors of Z' = +- minors of Z / det P,
    principal minors to principal minors, |Z'_ij|^2 <= 2.
(c) Steps 3 and 4 on a real operator: F, N, U, M = A_UU - z - eps^2 Gamma, Cramer's rule, zero entries,
    and the coefficient of prod V_v, v in (F\\Pi) u (N\\K), in det M' is +- eps^n det Z_KK.
Fixed seed, one core.
"""
from itertools import combinations, product
import numpy as np

rng = np.random.default_rng(7)


def subsets(k):
    for r in range(k + 1):
        yield from combinations(range(k), r)


def det(A):
    return 1.0 if A.shape[0] == 0 else np.linalg.det(A)


def all_minor(Z):
    k = len(Z)
    best = 1.0
    for r in range(1, k + 1):
        cs = list(combinations(range(k), r))
        for I in cs:
            for J in cs:
                best = max(best, abs(np.linalg.det(Z[np.ix_(I, J)])))
    return best


def principal(Z):
    return max(((abs(det(Z[np.ix_(K, K)])), K) for K in subsets(len(Z))), key=lambda t: t[0])


print("(a) ratio [Z]/max_K|det Z_KK| for symmetric Z, bound (2k)^{k/2}")
for k in (2, 3, 4, 5):
    worst = 0
    for trial in range(400 if k < 5 else 60):
        t = trial % 4
        S = rng.normal(size=(k, k)) + (1j * rng.normal(size=(k, k)) if t != 1 else 0)
        S = S + S.T
        if t == 2:
            np.fill_diagonal(S, 0)
        S = S * 10 ** rng.uniform(-2, 3)
        if t == 3:
            D = np.diag(10 ** rng.uniform(-3, 3, k))
            S = D @ S @ D
        worst = max(worst, all_minor(S) / principal(S)[0])
    # local search
    S = rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k))
    S = S + S.T
    val = all_minor(S) / principal(S)[0]
    for it in range(1500 if k < 5 else 150):
        T = S + (rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k))) * 10 ** rng.uniform(-3, 0)
        T = (T + T.T) / 2
        v = all_minor(T) / principal(T)[0]
        if v > val:
            S, val = T, v
    # local search from the direct sum of the extremal 2x2 blocks [[1,sqrt2],[sqrt2,1]] (ratio 2^{[k/2]/2})
    S = np.zeros((k, k), complex)
    for i in range(0, k - 1, 2):
        S[i:i + 2, i:i + 2] = [[1, 2 ** .5], [2 ** .5, 1]]
    val2 = v0 = all_minor(S) / principal(S)[0]
    for it in range(1500 if k < 5 else 150):
        T = S + (rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k))) * 10 ** rng.uniform(-4, -0.5)
        T = (T + T.T) / 2
        v = all_minor(T) / principal(T)[0]
        if v > val2:
            S, val2 = T, v
    print(f"  k={k}: largest ratio: random {worst:.3f}, local search {val:.3f}, search from 2x2 blocks {v0:.3f} -> {val2:.3f}; bound {(2*k)**(k/2):.1f}")
Zc = np.array([[0, 1e6], [0, 0]], dtype=complex)
print("  control (not symmetric): ratio", all_minor(Zc) / principal(Zc)[0])

print("(b) the transform Z'")
err = 0
big = 0
for k in (2, 3, 4):
    for _ in range(60):
        S = rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k))
        S = (S + S.T) * 10 ** rng.uniform(-1, 1)
        p, K = principal(S)
        K = list(K)
        Kc = [i for i in range(k) if i not in K]
        o = K + Kc
        Z = S[np.ix_(o, o)]
        q = len(K)
        P, R, T = Z[:q, :q], Z[:q, q:], Z[q:, q:]
        Pi = np.linalg.inv(P) if q else P
        Zp = np.block([[Pi, Pi @ R], [-R.T @ Pi, T - R.T @ Pi @ R]])
        dP = det(P)
        # minor (I,J) of Z  <->  columns i not in I of block 1, j in J of block 2; exchange the i-th columns for i in K
        for I in subsets(k):
            for J in combinations(range(k), len(I)):
                c1 = {i for i in range(k) if i not in I}
                c2 = set(J)
                n1 = {i for i in range(k) if (i in c2 if i < q else i in c1)}
                n2 = {i for i in range(k) if (i in c1 if i < q else i in c2)}
                Ip = [i for i in range(k) if i not in n1]
                Jp = sorted(n2)
                a = abs(det(Z[np.ix_(list(I), list(J))]))
                b = abs(det(Zp[np.ix_(Ip, Jp)])) * abs(dP)
                err = max(err, abs(a - b) / (1 + a))
                if I == J:
                    assert Ip == Jp
        big = max(big, np.max(np.abs(Zp) ** 2))
print(f"  largest relative error of |minor(Z)| = |det P| |minor(Z')|: {err:.1e};  max |Z'_ij|^2 = {big:.3f} <= 2")

print("(c) Steps 3 and 4 on operators")


def nb(p, q):
    return sum(abs(a - b) for a, b in zip(p, q)) == 1


def run(shape, path, eps, z):
    pts = list(product(*[range(s) for s in shape]))
    pos = {p: i for i, p in enumerate(pts)}
    N0 = len(pts)
    V = {p: rng.uniform(-1, 1) for p in pts}
    x, y = path[0], path[-1]
    n = len(path) - 1
    d = len(shape)
    W1 = 1 + 2 * d * abs(eps)
    V[y] = 3 * W1
    H = np.zeros((N0, N0), complex)
    for p in pts:
        H[pos[p], pos[p]] = V[p]
        for q in pts:
            if nb(p, q):
                H[pos[p], pos[q]] = eps
    Pi = list(path)
    F = list(dict.fromkeys(Pi + [q for q in pts if any(nb(q, p) for p in Pi[:-1])]))
    N = [q for q in pts if q not in F and any(nb(q, p) for p in F)]
    U = F + N
    rest = [q for q in pts if q not in U]
    assert not any(nb(p, q) for p in Pi[:-1] for q in N)
    iU = [pos[p] for p in U]
    iR = [pos[p] for p in rest]
    G = np.linalg.inv(H - z * np.eye(N0))
    M = H[np.ix_(iU, iU)] - z * np.eye(len(U))
    if rest:
        B = H[np.ix_(iU, iR)]
        M = M - B @ np.linalg.inv(H[np.ix_(iR, iR)] - z * np.eye(len(rest))) @ B.T
    e1 = np.max(np.abs(np.linalg.inv(M) - G[np.ix_(iU, iU)]))
    ix, iy = U.index(x), U.index(y)
    rows = [i for i in range(len(U)) if i != iy]
    cols = [i for i in range(len(U)) if i != ix]
    Mp = M[np.ix_(rows, cols)]
    e2 = abs(abs(G[pos[x], pos[y]]) - abs(np.linalg.det(Mp) / np.linalg.det(M)))
    nF = len(F)
    DZ = M[nF:, nF:]
    Z = DZ - np.diag([V[q] for q in N])
    e3 = np.max(np.abs(Z - Z.T)) if len(N) else 0
    K = principal(Z)[1] if len(N) <= 9 else tuple()
    # coefficient of prod V_v over v in (F minus Pi) u (N minus K): mixed difference in these variables, others = 0
    var = [q for q in U if (q in F and q not in Pi) or (q in N and N.index(q) not in K)]
    base = M.copy()
    for q in U:
        if q != y:
            base[U.index(q), U.index(q)] -= V[q]
    # remove the rows/columns of var (coefficient of the product = +- minor without them, other variables 0)
    keepr = [i for i in rows if U[i] not in var]
    keepc = [i for i in cols if U[i] not in var]
    co = np.linalg.det(base[np.ix_(keepr, keepc)]) if keepr else 1.0
    target = abs(eps) ** n * abs(det(Z[np.ix_(K, K)]))
    # check the claim on the coefficient by finite differences too (few variables only)
    fd = None
    if len(var) <= 10:
        s = 0
        for bits in product((0, 1), repeat=len(var)):
            T = base.copy()
            for b, q in zip(bits, var):
                T[U.index(q), U.index(q)] += b
            s += (-1) ** (len(var) - sum(bits)) * np.linalg.det(T[np.ix_(rows, cols)])
        fd = abs(abs(s) - target) / (1 + target)
    return len(U), len(N), n, e1, e2, e3, abs(abs(co) - target) / (1 + target), fd


cases = [((6,), [(1,), (2,), (3,)]), ((8,), [(0,), (1,), (2,), (3,), (4,)]),
         ((4, 3), [(1, 1), (2, 1)]), ((4, 4), [(0, 0), (0, 1), (1, 1)]), ((5, 3), [(0, 1), (1, 1), (2, 1)]),
         ((3, 3, 2), [(0, 0, 0), (1, 0, 0)])]
for shape, path in cases:
    for eps in (0.3, 1.0):
        r = run(shape, path, eps, 0.2 + 0.05j)
        print(f"  Lam={shape} n={r[2]} eps={eps}: |U|={r[0]}, |N|={r[1]}, Schur {r[3]:.0e}, Cramer {r[4]:.0e}, Z symmetric {r[5]:.0e}, "
              f"coefficient = eps^n det Z_KK: minor {r[6]:.0e}, finite differences {'-' if r[7] is None else format(r[7], '.0e')}")
