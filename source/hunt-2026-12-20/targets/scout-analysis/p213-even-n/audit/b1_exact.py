#!/usr/bin/env python3
"""Exact checks for the audit of P213, even n (integers and rationals only, no floating point).

Conventions.  A subspace V of R^{n x n} is a list of basis matrices.  Sigma_V = singular elements.
(N): for all nonzero xi, eta there is B in V with eta^T B xi != 0.   (S): V = span Sigma_V.

Two different certificates for (S) are used:
  cert_sign(V, A, B)  claim (a): det A > 0 > det B, n even.  A basis X_1..X_d of V with det X_i > 0 is
                      built near A; Sturm sequences show that det(x X_i + B) has a negative and a
                      positive root, so X_i is a combination of two singular elements of V.
  rational_span(V)    all X in V with X xi = 0 for random integer xi; these X are singular and rational.
The second one does not use the text under audit at all.
"""
import itertools
import random
from fractions import Fraction as Fr

random.seed(20261222)
FAIL = []


def check(name, ok, extra=""):
    print(("ok   " if ok else "FAIL ") + name + (("   " + str(extra)) if extra != "" else ""))
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- exact linear algebra
def det(M):
    M = [[Fr(x) for x in r] for r in M]
    n, d = len(M), Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None:
            return Fr(0)
        if p != i:
            M[i], M[p] = M[p], M[i]
            d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            if M[r][i] != 0:
                f = M[r][i] / M[i][i]
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return d


def rref(rows):
    R = [[Fr(x) for x in r] for r in rows]
    piv, k = [], 0
    ncol = len(R[0]) if R else 0
    for c in range(ncol):
        p = next((r for r in range(k, len(R)) if R[r][c] != 0), None)
        if p is None:
            continue
        R[k], R[p] = R[p], R[k]
        q = R[k][c]
        R[k] = [x / q for x in R[k]]
        for r in range(len(R)):
            if r != k and R[r][c] != 0:
                f = R[r][c]
                R[r] = [a - f * b for a, b in zip(R[r], R[k])]
        piv.append(c)
        k += 1
        if k == len(R):
            break
    return R[:k], piv


def rank(rows):
    return len(rref(rows)[1]) if rows else 0


def null(rows, ncol):
    """basis of {x : rows x = 0}"""
    R, piv = rref(rows) if rows else ([], [])
    out = []
    for f in range(ncol):
        if f in piv:
            continue
        v = [Fr(0)] * ncol
        v[f] = Fr(1)
        for r, c in enumerate(piv):
            v[c] = -R[r][f]
        out.append(v)
    return out


def T(M):
    return [list(c) for c in zip(*M)]


def mul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def comb(cs, Ms):
    n, m = len(Ms[0]), len(Ms[0][0])
    return [[sum(c * M[i][j] for c, M in zip(cs, Ms)) for j in range(m)] for i in range(n)]


def add(A, B, t=1):
    return [[a + t * b for a, b in zip(r, s)] for r, s in zip(A, B)]


def flat(M):
    return [x for r in M for x in r]


def app(M, v):
    return [sum(a * b for a, b in zip(r, v)) for r in M]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def unit(n, i, j):
    return [[int((a, b) == (i, j)) for b in range(n)] for a in range(n)]


def rnd(n, h=5):
    return [[random.randint(-h, h) for _ in range(n)] for _ in range(n)]


def rnd_inv(n, h=3):
    while True:
        M = rnd(n, h)
        if det(M) != 0:
            return M


# ---------------------------------------------------------------- polynomials in one variable
def poly_det(A, B):
    """coefficients c_0..c_n of det(A + t B), by exact interpolation"""
    n = len(A)
    xs = list(range(n + 1))
    ys = [det(add(A, B, x)) for x in xs]
    # Newton form
    c = ys[:]
    for k in range(1, n + 1):
        for i in range(n, k - 1, -1):
            c[i] = (c[i] - c[i - 1]) / (xs[i] - xs[i - k])
    p = [Fr(0)]
    for i in range(n, -1, -1):
        q = [Fr(0)] + p
        for j in range(len(p)):
            q[j] -= xs[i] * p[j]
        q[0] += c[i]
        p = q
    p = p[: n + 1]
    return p


def trim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def rem(a, b):
    a = trim(a[:])
    while len(a) >= len(b):
        f = a[-1] / b[-1]
        s = len(a) - len(b)
        for i in range(len(b)):
            a[s + i] -= f * b[i]
        a = trim(a[:-1])
        if not a:
            break
    return a


def sturm(p):
    p = trim(p)
    s = [p, trim([i * c for i, c in enumerate(p)][1:])]
    while s[-1] and len(s[-1]) > 1:
        r = rem(s[-2], s[-1])
        if not r:
            break
        s.append([-x for x in r])
    return [q for q in s if q]


def var(vals):
    v = [x for x in vals if x != 0]
    return sum(1 for a, b in zip(v, v[1:]) if (a > 0) != (b > 0))


def roots_neg_pos(p):
    """numbers of distinct roots in (-oo,0) and (0,oo); needs p(0) != 0"""
    s = sturm(p)
    zero = var([q[0] for q in s])
    pinf = var([q[-1] for q in s])
    minf = var([q[-1] * (-1) ** (len(q) - 1) for q in s])
    return minf - zero, zero - pinf


# ---------------------------------------------------------------- certificates for (S)
def cert_sign(V, A, B):
    """A, B in V (as coefficient vectors), det A > 0 > det B, n even."""
    d, n = len(V), len(V[0])
    MA, MB = comb(A, V), comb(B, V)
    if not (det(MA) > 0 > det(MB)) or n % 2:
        return False
    k = 1
    while True:
        X = [[k * a + int(i == s) for i, a in enumerate(A)] for s in range(d)]
        if rank(X) == d and all(det(comb(x, V)) > 0 for x in X):
            break
        k *= 2
    for x in X:
        p = poly_det(MB, comb(x, V))
        neg, pos = roots_neg_pos(p)
        if neg < 1 or pos < 1:
            return False
    return True


def rational_span(V, trials=40, h=6):
    """dimension of the span of the X in V with X xi = 0, xi random integer: a lower bound for dim span Sigma_V"""
    d, n = len(V), len(V[0])
    S = []
    for _ in range(trials):
        xi = [random.randint(-h, h) for _ in range(n)]
        if not any(xi):
            continue
        cols = [app(M, xi) for M in V]
        for c in null(T(cols), d):
            S.append(c)
        S = rref(S)[0] if S else []
        if len(S) == d:
            break
    return len(S)


def find_signs(V, tries=400, h=4):
    d = len(V)
    P = N = None
    for _ in range(tries):
        c = [random.randint(-h, h) for _ in range(d)]
        s = det(comb(c, V))
        if s > 0 and P is None:
            P = c
        if s < 0 and N is None:
            N = c
        if P and N:
            break
    return P, N


# ================================================================= 1. expansions used in (b) and in the Lemma
print("== 1. det(A + tB) for corank A = r, basis free")
for n in (3, 4, 6):
    for r in range(1, n):
        good = True
        for _ in range(6):
            P, Q = rnd_inv(n), rnd_inv(n)
            D = [[int(i == j and i < n - r) for j in range(n)] for i in range(n)]
            A = mul(mul(P, D), Q)
            K, K1 = null(A, n), null(T(A), n)
            good &= len(K) == r and len(K1) == r
            ratio = set()
            for _ in range(5):
                B = rnd(n)
                p = poly_det(A, B)
                w = det([[sum(e * y for e, y in zip(eta, app(B, xi))) for xi in K] for eta in K1])
                good &= all(c == 0 for c in p[:r])
                if w != 0:
                    ratio.add(p[r] / w)
                else:
                    good &= p[r] == 0
            good &= len(ratio) == 1 and 0 not in ratio
        check(f"n={n} r={r}: coefficients 0..r-1 vanish, coefficient r = c det(w_B), c != 0 depends on A only", good)

print("== 1b. the minor in the Lemma: coefficient of t is b_ij, coefficient of t^0 is 0")
for rho in range(0, 5):
    good = True
    for _ in range(30):
        m = rho + 1
        B = rnd(m, 9)
        D = [[int(i == j and i < rho) for j in range(m)] for i in range(m)]
        p = poly_det(D, B)
        good &= p[0] == 0 and p[1] == B[rho][rho]
    check(f"rho={rho}", good)

# ================================================================= 2. claim (a)
print("== 2. claim (a): random integer subspaces on which det takes both signs")
for n, dims, N in ((2, (2, 3), 60), (4, (2, 3, 4, 5), 120), (6, (2, 3, 4), 60)):
    tested = bad = 0
    while tested < N:
        d = random.choice(dims)
        kind = random.choice("gsk")
        if kind == "g":
            V = [rnd(n) for _ in range(d)]
        elif kind == "s":          # near R I + Skew
            V = [eye(n)]
            for _ in range(d - 1):
                S = rnd(n)
                V.append(add(S, T(S), -1))
            u = [[random.randint(-2, 2)] for _ in range(n)]
            v = [[random.randint(-2, 2) for _ in range(n)]]
            V[-1] = add(V[-1], mul(u, v))
        else:                      # sparse
            V = [[[random.choice((0, 0, 0, 1, -1)) for _ in range(n)] for _ in range(n)] for _ in range(d)]
        if rank([flat(M) for M in V]) < d:
            continue
        A, B = find_signs(V, 60)
        if A is None or B is None:
            continue
        tested += 1
        if not cert_sign(V, A, B):
            bad += 1
    check(f"n={n}: {tested} subspaces, (S) certified by Sturm sequences in all", bad == 0)

# ================================================================= 3. the examples
print("== 3. examples of Section 0")


def realify(Z):
    """complex matrix given as (Re, Im) -> real 2m x 2m matrix"""
    X, Y = Z
    m = len(X)
    return [X[i] + [-y for y in Y[i]] for i in range(m)] + [Y[i] + X[i] for i in range(m)]


def cdet(Z):
    """complex determinant as (re, im), Leibniz formula"""
    X, Y = Z
    m = len(X)
    re = im = 0
    for s in itertools.permutations(range(m)):
        sg = 1
        for i in range(m):
            for j in range(i):
                if s[j] > s[i]:
                    sg = -sg
        a, b = sg, 0
        for i in range(m):
            x, y = X[i][s[i]], Y[i][s[i]]
            a, b = a * x - b * y, a * y + b * x
        re, im = re + a, im + b
    return re, im


for m in (2, 3):
    good = True
    for _ in range(40):
        Z = (rnd(m), rnd(m))
        a, b = cdet(Z)
        good &= det(realify(Z)) == a * a + b * b
    check(f"C^({m}x{m}): det_R = |det_C|^2", good)
    zero = [[0] * m for _ in range(m)]
    basis = [realify((unit(m, i, j), zero)) for i in range(m) for j in range(m)]
    basis += [realify((zero, unit(m, i, j))) for i in range(m) for j in range(m)]
    check(f"C^({m}x{m}): the 2m^2 matrices E_jk, iE_jk are singular and independent over R",
          all(det(M) == 0 for M in basis) and rank([flat(M) for M in basis]) == 2 * m * m)
    good = True
    for _ in range(40):
        xi = [random.randint(-5, 5) for _ in range(2 * m)]
        eta = [random.randint(-5, 5) for _ in range(2 * m)]
        x, y, u, v = xi[:m], xi[m:], eta[:m], eta[m:]
        # M = eta xi^*  has entries (u_j + i v_j)(x_k - i y_k)
        M = realify(([[u[j] * x[k] + v[j] * y[k] for k in range(m)] for j in range(m)],
                     [[v[j] * x[k] - u[j] * y[k] for k in range(m)] for j in range(m)]))
        good &= sum(e * z for e, z in zip(eta, app(M, xi))) == sum(t * t for t in xi) * sum(t * t for t in eta)
    check(f"C^({m}x{m}): (N) from eta^T (eta xi^*) xi = |xi|^2 |eta|^2", good)
print("     dim C^(m x m) = 2m^2 against the old bound n(n-1)/2 + 2, n = 2m:",
      [(m, 2 * m * m, m * (2 * m - 1) + 2) for m in range(2, 7)])
print("     dim of complex symmetric m x m matrices, m^2 + m, against the same bound:",
      [(m, m * m + m, m * (2 * m - 1) + 2) for m in range(2, 7)])
for m in (2, 3):
    zero = [[0] * m for _ in range(m)]
    sing = []
    for i in range(m):
        for j in range(i, m):
            w = [int(k in (i, j)) for k in range(m)]
            W = [[a * b for b in w] for a in w]
            sing += [realify((W, zero)), realify((zero, W))]
    check(f"complex symmetric {m}x{m}: w w^T and i w w^T are singular and span (dim m^2+m)",
          all(det(M) == 0 for M in sing) and rank([flat(M) for M in sing]) == m * m + m)

for n in (2, 4, 6):
    good = True
    for _ in range(60):
        S = rnd(n)
        S = add(S, T(S), -1)
        a = random.choice((-3, -2, -1, 1, 2, 3))
        good &= det(add(S, eye(n), a)) > 0 and det(S) >= 0
        xi = [random.randint(-5, 5) for _ in range(n)]
        eta = [random.randint(-5, 5) for _ in range(n)]
        B = [[eta[i] * xi[j] - xi[i] * eta[j] for j in range(n)] for i in range(n)]
        ip = sum(x * y for x, y in zip(xi, eta))
        good &= sum(e * z for e, z in zip(eta, app(B, xi))) == \
            sum(t * t for t in xi) * sum(t * t for t in eta) - ip * ip
    check(f"R I + Skew_{n}: det(aI+S) > 0 for a != 0, det S >= 0, and the identity that gives (N)", good)
S = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
check("R I + Skew_4 has a singular element of rank 2; Skew_2 has none except 0 (det = s^2)", rank(S) == 2)

# ================================================================= 4. the hypotheses are needed
print("== 4. the hypotheses of (b) are needed")
n = 4
J = [[int(j == i + 1) for j in range(n)] for i in range(n)]
check("no (N): R I_4 + NT_4 contains the Jordan block of rank 3, det(aI+T) = a^4, e_4^T B e_1 = 0 on it", rank(J) == 3)
good = True
for _ in range(40):
    Tm = [[random.randint(-4, 4) if j > i else 0 for j in range(n)] for i in range(n)]
    a = random.randint(-4, 4)
    good &= det(add(Tm, eye(n), a)) == a ** 4
check("   det(aI+T) = a^4", good)
good = True
for _ in range(40):
    s = [random.randint(-4, 4) for _ in range(3)]
    a = random.randint(-4, 4)
    M = [[a, -s[2], s[1]], [s[2], a, -s[0]], [-s[1], s[0], a]]
    good &= det(M) == a * (a * a + sum(x * x for x in s))
check("n odd: R I_3 + Skew_3 has (N) and elements of rank 2, det = a(a^2+|s|^2), so it is not spanned", good)


# ================================================================= 5. octonions
def cd_table(k):
    """structure constants of the Cayley-Dickson algebra of dimension 2^k: tab[i][j] = (sign, index) of e_i e_j"""
    if k == 0:
        return [[(1, 0)]]
    t = cd_table(k - 1)
    h = len(t)
    conj = [1] + [-1] * (h - 1)
    out = [[None] * (2 * h) for _ in range(2 * h)]
    for a in range(h):
        for b in range(h):
            # (a,b)(c,d) = (ac - d^* b, d a + b c^*)
            s, i = t[a][b]
            out[a][b] = (s, i)
            s, i = t[b][a]
            out[a][h + b] = (s, h + i)
            s, i = t[a][b]
            out[h + a][b] = (s * conj[b], h + i)
            s, i = t[b][a]
            out[h + a][h + b] = (-s * conj[b], i)
    return out


def restriction(tab, I, J):
    """basis M_k, (M_k)_{ji} = <e_i e_j, e_k>, i in I (xi), j in J (eta)"""
    N = len(tab)
    return [[[tab[i][j][0] if tab[i][j][1] == k else 0 for i in I] for j in J] for k in range(N)]


def normed(tab):
    N = len(tab)
    for _ in range(40):
        x = [random.randint(-6, 6) for _ in range(N)]
        y = [random.randint(-6, 6) for _ in range(N)]
        z = [0] * N
        for i in range(N):
            for j in range(N):
                s, k = tab[i][j]
                z[k] += s * x[i] * y[j]
        if sum(t * t for t in z) != sum(t * t for t in x) * sum(t * t for t in y):
            return False
    return True


H, O = cd_table(2), cd_table(3)
print("== 5. odd n: det = l g, g of one sign, g not identically 0 on Sigma_V, rank n-1 in Sigma_V")
check("quaternion and octonion tables are normed", normed(H) and normed(O))


def monomials(V):
    """det(sum c_k M_k) as a polynomial in c for matrices with at most one variable in every place"""
    n, d = len(V[0]), len(V)
    ent = [[[(k, V[k][i][j]) for k in range(d) if V[k][i][j]] for j in range(n)] for i in range(n)]
    out = {}
    for s in itertools.permutations(range(n)):
        sg = 1
        for i in range(n):
            for j in range(i):
                if s[j] > s[i]:
                    sg = -sg
        e = [0] * d
        for i in range(n):
            lst = ent[i][s[i]]
            if not lst:
                break
            k, c = lst[0]
            assert len(lst) == 1
            sg *= c
            e[k] += 1
        else:
            e = tuple(e)
            out[e] = out.get(e, 0) + sg
    return {e: c for e, c in out.items() if c}


def pmul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            e = tuple(i + j for i, j in zip(a, b))
            out[e] = out.get(e, 0) + x * y
    return {e: c for e, c in out.items() if c}


def var_poly(k, d):
    return {tuple(int(i == k) for i in range(d)): 1}


def norm2(d):
    return {tuple(2 * int(i == k) for i in range(d)): 1 for k in range(d)}


def ppow(p, m, d):
    out = {tuple([0] * d): 1}
    for _ in range(m):
        out = pmul(out, p)
    return out


for name, tab, idx in (("n=3, Im H", H, range(1, 4)), ("n=7, Im O", O, range(1, 8))):
    V = restriction(tab, list(idx), list(idx))
    n, d = len(V[0]), len(V)
    p = monomials(V)
    q = pmul(var_poly(0, d), ppow(norm2(d), (n - 1) // 2, d))
    sgn = 1 if p == q else (-1 if p == {e: -c for e, c in q.items()} else 0)
    c = [0] + [random.randint(-5, 5) or 1 for _ in range(d - 1)]
    check(f"{name}: det = {'+' if sgn > 0 else '-'} c_0 |c|^{n-1} as polynomials; rank {rank(comb(c, V))} on c_0 = 0",
          sgn != 0 and rank(comb(c, V)) == n - 1)

found = 0
for I in itertools.combinations(range(8), 5):
    for Jx in itertools.combinations(range(8), 5):
        Ic, Jc = [a for a in range(8) if a not in I], [b for b in range(8) if b not in Jx]
        if any({x ^ a for a in Ic} == set(Jc) for x in range(8)):
            found += 1
            if found in (1, 100, 300):
                V = restriction(O, list(I), list(Jx))
                p = monomials(V)
                lin = [k for k in range(8) if all(e[k] >= 1 for e in p)]
                ok = len(lin) == 1
                k0 = lin[0]
                g = {tuple(x - int(i == k0) for i, x in enumerate(e)): c for e, c in p.items()}
                g0 = {e: c for e, c in g.items() if e[k0] == 0}
                vals = []
                for _ in range(300):
                    c = [random.randint(-6, 6) for _ in range(8)]
                    s = 0
                    for e, a in g.items():
                        for ci, ei in zip(c, e):
                            a *= ci ** ei
                        s += a
                    vals.append(s)
                one = all(v >= 0 for v in vals) or all(v <= 0 for v in vals)
                c = [random.randint(1, 6) * random.choice((1, -1)) for _ in range(8)]
                c[k0] = 0
                check(f"n=5, I={I}, J={Jx}: l = c_{k0} divides det once, g|(c_{k0}=0) != 0, g has one sign in 300 "
                      f"points, rank {rank(comb(c, V))} on Sigma_V, rational span {rational_span(V)} of 8",
                      ok and bool(g0) and one and rank(comb(c, V)) == 4 and rational_span(V) == 7)
print("     number of n=5 coordinate pairs with J^c a translate of I^c:", found)

# ================================================================= 6. the remark on r(n), even n
print("== 6. the short proof of r(n) <= max(n#n, n+1) for even n, step by step")


def raise_rank(M, tau):
    """M = P diag(I_r,0) Q  ->  P diag(I_r, tau I, 0) Q of rank n-1;  returns the new matrix"""
    n = len(M)
    r = rank(M)
    # column space basis and complement: M = C F, C = pivot columns, F = rref rows
    F_, piv = rref(M)
    C = [[M[i][c] for c in piv] for i in range(n)]
    P, Q = [row[:] for row in C], [row[:] for row in F_]
    for i in range(n):
        if rank(T(P) + [eye(n)[i]]) > len(P[0]):
            for a in range(n):
                P[a].append(eye(n)[i][a])
        if rank(Q + [eye(n)[i]]) > len(Q):
            Q.append([Fr(x) for x in eye(n)[i]])
    D = [[(1 if i < r else tau if i < n - 1 else 0) if i == j else 0 for j in range(n)] for i in range(n)]
    D0 = [[1 if i == j and i < r else 0 for j in range(n)] for i in range(n)]
    assert mul(mul(P, D0), Q) == [[Fr(x) for x in row] for row in M]
    return mul(mul(P, D), Q)


def step(V, label, normed_basis):
    """V has (N), dim V > n.  Take xi, M in V with M xi = 0, raise its rank to n-1, test (b) on the new space."""
    n, d = len(V[0]), len(V)
    while True:
        xi = [random.randint(-3, 3) for _ in range(n)]
        if any(xi):
            break
    K = null(T([app(M, xi) for M in V]), d)
    c = K[0]
    M = comb(c, V)
    r0 = rank(M)
    cc = sum(x * x for x in c)
    tau = Fr(1, 8)
    while True:
        M1 = raise_rank(M, tau)
        R = add(M1, M, -1)
        if sum(x * x for x in flat(R)) < cc:
            break
        tau /= 2
    # new basis M_s + (c_s/|c|^2) R: contains M + R, and all X with <x,c> = 0 are unchanged
    W = [add(V[s], R, c[s] / cc) for s in range(d)]
    ok = rank([flat(X) for X in W]) == d and comb(c, W) == M1 and rank(M1) == n - 1
    # (N) for W: |B'(xi,eta)| >= (1 - |R|_F/|c|)|xi||eta| > 0, because |B(xi,eta)| = |xi||eta| for the normed basis
    okN = normed_basis and sum(x * x for x in flat(R)) < cc
    x0, e0 = null(M1, n)[0], null(T(M1), n)[0]
    s = next(s for s in range(d) if sum(e * y for e, y in zip(e0, app(W[s], x0))) != 0)
    t = Fr(1)
    while True:
        up = [ci + t * int(i == s) for i, ci in enumerate(c)]
        dn = [ci - t * int(i == s) for i, ci in enumerate(c)]
        a, b = det(comb(up, W)), det(comb(dn, W))
        if a * b < 0:
            break
        t /= 2
    A, B = (up, dn) if a > 0 else (dn, up)
    c1 = cert_sign(W, A, B)
    c2 = rational_span(W)
    before = rational_span(V)
    check(f"{label}: M of rank {r0} -> rank {n-1}; (N) kept (|R|_F^2 < |c|^2); before: span of singular elements >= "
          f"{before} of {d}; after: (S) by signs {c1}, by rational singular elements {c2} of {d}",
          ok and okN and c1 and c2 == d)
    return r0, before


# n = 4: left multiplications and one right multiplication, d = 5 = n + 1.
# x -> (L_x) is normed and L_1..L_k stay in the new space or are perturbed by less than |c|; the fifth basis
# element only adds to |B|, so the same estimate holds.
L = [[[H[k][j][0] if H[k][j][1] == i else 0 for j in range(4)] for i in range(4)] for k in range(4)]
Ri = [[H[j][1][0] if H[j][1][1] == i else 0 for j in range(4)] for i in range(4)]
V4 = L + [Ri]
good = True
for _ in range(60):
    x = [random.randint(-5, 5) for _ in range(5)]
    im, tt = x[1] ** 2 + x[2] ** 2 + x[3] ** 2, x[4] ** 2
    good &= det(comb(x, V4)) == (x[0] ** 2 + im + tt) ** 2 - 4 * im * tt
check("n=4, V = {L_x} + R R_i: det = (x0^2+|x'|^2+t^2)^2 - 4|x'|^2 t^2 >= 0, zero only for x0 = 0, |x'| = |t|: not spanned", good)
for a in range(3):
    r0, b = step(V4, f"n=4 d=5 run {a+1}", True)
    check("   before the change every singular element found had rank 2 and the span had dimension 4", r0 == 2 and b == 4)

# n = 6: octonions restricted to W x W, W = <e_0..e_5>
V6 = restriction(O, list(range(6)), list(range(6)))
p = monomials(V6)
hit = None
for a, b in itertools.combinations(range(8), 2):
    q = {}
    for k in (a, b):
        q[tuple(2 * int(i == k) for i in range(8))] = 1
    q = pmul(q, ppow(norm2(8), 2, 8))
    if p == q:
        hit = (a, b, "+")
    if p == {e: -c for e, c in q.items()}:
        hit = (a, b, "-")
check(f"n=6, V = octonions on <e_0..e_5>: det = {hit[2] if hit else '?'}(c_{hit[0] if hit else '?'}^2 + "
      f"c_{hit[1] if hit else '?'}^2)|c|^4 as polynomials: not spanned", hit is not None)
for a in range(3):
    r0, b = step(V6, f"n=6 d=8 run {a+1}", True)
    check("   before the change the singular element had rank 4 and the span had dimension 6", r0 == 4 and b == 6)

# ================================================================= 7. claim (b) for all odd coranks
print("== 7. claim (b): (N)-spaces {L_x} + span(extra matrices), one extra matrix of odd corank r")
for n, V0, runs in ((4, L, 25), (6, V6, 6)):
    for r in range(1, n, 2):
        bad = 0
        for _ in range(runs):
            P, Q = rnd_inv(n, 2), rnd_inv(n, 2)
            D = [[int(i == j and i < n - r) for j in range(n)] for i in range(n)]
            A = mul(mul(P, D), Q)
            V = V0 + [A]
            d = len(V)
            if rank([flat(M) for M in V]) < d:
                continue
            c = [0] * (d - 1) + [1]
            K, K1 = null(A, n), null(T(A), n)
            # the Lemma: some B in V with w_B nondegenerate
            for _ in range(200):
                b = [random.randint(-3, 3) for _ in range(d)]
                MB = comb(b, V)
                w = det([[sum(e * y for e, y in zip(eta, app(MB, xi))) for xi in K] for eta in K1])
                if w != 0:
                    break
            if w == 0:
                bad += 1
                continue
            t = Fr(1)
            for _ in range(60):
                up = [ci + t * bi for ci, bi in zip(c, b)]
                dn = [ci - t * bi for ci, bi in zip(c, b)]
                a1, a2 = det(comb(up, V)), det(comb(dn, V))
                if a1 * a2 < 0:
                    break
                t /= 2
            else:
                bad += 1
                continue
            A1, B1 = (up, dn) if a1 > 0 else (dn, up)
            if not cert_sign(V, A1, B1) or rational_span(V) != d:
                bad += 1
        check(f"n={n}, corank {r}: {runs} spaces of dimension {len(V0)+1}, sign change and (S) twice certified", bad == 0)

# even corank says nothing: both answers occur with (N)
print("== 8. even corank with (N): both answers occur")
zero = [[0, 0], [0, 0]]
C2 = [realify((unit(2, i, j), zero)) for i in range(2) for j in range(2)] + \
     [realify((zero, unit(2, i, j))) for i in range(2) for j in range(2)]
check(f"C^(2x2): coranks 2, rational span {rational_span(C2)} of 8; V4 above: coranks 2, span 4 of 5",
      rational_span(C2) == 8 and rational_span(V4) == 4)

print()
print("ALL CHECKS PASSED" if not FAIL else "FAILURES: " + "; ".join(FAIL))
