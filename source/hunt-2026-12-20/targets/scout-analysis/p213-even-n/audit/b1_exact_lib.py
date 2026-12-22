#!/usr/bin/env python3
"""Library part of b1_exact.py (copied, no test is run on import).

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
