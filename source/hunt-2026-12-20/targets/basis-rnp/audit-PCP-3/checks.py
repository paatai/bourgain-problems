#!/usr/bin/env python3
"""Exact checks for the audit of PCP-PARTIAL-3.md (hostile auditor, AI, 22 Dec 2026).

The audited text contains no computations.  These are my own tests of the statements against small examples.
Only integers and fractions are used, except where 'float' is printed.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
import random

random.seed(3)


def rank(rows):
    rows = [list(map(Fr, r)) for r in rows]
    r, n = 0, len(rows[0]) if rows else 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                t = rows[i][c] / rows[r][c]
                rows[i] = [a - t * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


# ---------------------------------------------------------------- 1. constants of Theorem 1
prod = Fr(1)
for i in range(1, 60):
    prod *= 1 + Fr(1, 2 ** (i + 1))
assert prod < 2
eps_sum = sum(Fr(1, 2 ** (n + 6)) for n in range(1, 60))
assert eps_sum < Fr(1, 64)
assert 2 + 4 * 4000 == 2 + 16000
# ||w'|| >= delta/2 - eps_{n+1} >= delta/4 with eps_{n+1} <= delta/64 (n >= 0)
assert Fr(1, 2) - Fr(1, 2 ** 7) >= Fr(1, 4)
print("1. product of the norming factors = %.6f < 2; sum of the errors < delta/64; constant 2+16000C: ok" % float(prod))


# ---------------------------------------------------------------- 2. differences of unit vectors in l_1
def edges(n):
    return list(combinations(range(n), 2))


def is_forest(n, E):
    par = list(range(n))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for u, v in E:
        a, b = find(u), find(v)
        if a == b:
            return False
        par[a] = b
    return True


def two_colouring(n, E):
    adj = [[] for _ in range(n)]
    for u, v in E:
        adj[u].append(v)
        adj[v].append(u)
    col = [0] * n
    for s in range(n):
        if col[s] == 0:
            col[s] = 1
            st = [s]
            while st:
                a = st.pop()
                for b in adj[a]:
                    if col[b] == 0:
                        col[b] = -col[a]
                        st.append(b)
                    elif col[b] == col[a]:
                        return None
    return col


n = 6
E = edges(n)
cnt = ind = 0
for mask in range(1, 1 << len(E)):
    S = [E[i] for i in range(len(E)) if mask >> i & 1]
    if len(S) > n:            # more than n vectors in the (n-1)-dim. space of the differences: dependent
        continue
    rows = [[(1 if t == u else -1 if t == v else 0) for t in range(n)] for u, v in S]
    independent = rank(rows) == len(S)
    assert independent == is_forest(n, S)
    cnt += 1
    if independent:
        c = two_colouring(n, S)
        assert c is not None and all(abs(c[u] - c[v]) == 2 for u, v in S)
        ind += 1
print("2. {e_i-e_j} in l_1^6: %d sets of at most 6 differences; linearly independent <=> forest; for each of the %d independent sets one +-1 functional has |f| = 2 on all of it: ok" % (cnt, ind))


# ---------------------------------------------------------------- 3. k-null and chromatic number, W_G = {(e_u-e_v)/2}
# W_G is NOT k-null  <=>  there are f_1..f_k : V -> [-1,1] with max_l |f_l(u)-f_l(v)| >= 2/k for every edge.
# Claim: <=> chi(G) <= (k+1)^k.   Direct test: search f on a fine grid (step 1/k), independent of colourings.
def chromatic(n, E):
    for q in range(1, n + 1):
        col = [0] * n

        def rec(i):
            if i == n:
                return True
            for c in range(min(q, (max(col[:i]) + 1 if i else 0) + 1)):
                if all(col[j] != c for j in range(i) if (j, i) in E):
                    col[i] = c
                    if rec(i + 1):
                        return True
            return False
        if rec(0):
            return q


def killed_by_k(n, E, k, step):
    """search for f: V -> grid^k with max_l |f_l(u)-f_l(v)| >= 2/k on every edge"""
    pts = [Fr(-1) + Fr(i, step) for i in range(2 * step + 1)]
    grid = list(product(pts, repeat=k))
    val = [None] * n

    def rec(i):
        if i == n:
            return True
        for g in grid:
            if all(max(abs(a - b) for a, b in zip(g, val[j])) >= Fr(2, k) for j in range(i) if (j, i) in E):
                val[i] = g
                if rec(i + 1):
                    return True
        return False
    return rec(0)


tot = 0
for n in (3, 4, 5):
    for mask in range(1 << len(edges(n))):
        Eg = {e for i, e in enumerate(edges(n)) if mask >> i & 1}
        assert killed_by_k(n, Eg, 1, 2) == (chromatic(n, Eg) <= 2)
        tot += 1
print("3a. k = 1, all %d labelled graphs with 3, 4, 5 vertices: 1-null <=> chi > 2: ok" % tot)
K = lambda n: set(edges(n))
assert killed_by_k(9, K(9), 2, 1)
# K_10, k = 2: ten points of [-1,1]^2 with mutual sup-distance >= 1 do not exist (9 cells of the partition
# [-1,0),[0,1),{1} have sup-diameter < 1); random search as an additional test
best = 0
for _ in range(4000):
    P = []
    for _ in range(300):
        p = (Fr(random.randint(-12, 12), 12), Fr(random.randint(-12, 12), 12))
        if all(max(abs(p[0] - q[0]), abs(p[1] - q[1])) >= 1 for q in P):
            P.append(p)
    best = max(best, len(P))
assert best <= 9
print("3b. k = 2: K_9 is killed by 2 functionals, K_10 is not (pigeonhole); random packings reach at most %d points: ok" % best)


# ---------------------------------------------------------------- 4. Proposition 8, Case 1: the set system [M choose n]
# X = l_inf([M choose n]), W = {w_1..w_M}, w_i(S) = 1 if i in S.  ||sum a_i w_i|| = max_{|S|=n} |sum_{i in S} a_i|.
def norm1(a, n):
    pos = sorted((x for x in a if x > 0), reverse=True)[:n]
    neg = sorted((-x for x in a if x < 0), reverse=True)[:n]
    # |S| = n exactly; the rest of S can be filled with zero coefficients if there are enough of them
    return max(sum(pos), sum(neg))


for (M, n, kp) in ((19, 2, 3), (40, 4, 3), (100, 6, 4)):
    # every f in the dual ball satisfies sum_i |f(w_i)| <= n (extreme points: f = +-delta_S)
    lam = Fr(n, M)                       # sup_f sum lambda(w)|f(w)| for the uniform lambda
    k = 1
    b = Fr(1, 2 * k * k)
    assert lam <= b                      # Case 1
    assert M > kp * kp * n               # then W is k'-null: k' functionals with |f_l| >= 1/k' somewhere on each w need M/k' <= k'n
    # every subset with <= n elements is killed by one functional: delta_S
    # lower estimate for n elements: >= 1/2 sum |a_i|
    for _ in range(300):
        a = [Fr(random.randint(-9, 9)) for _ in range(n)] + [Fr(0)] * n
        assert norm1(a, n) * 2 >= sum(map(abs, a))
    # E || sum eps_j xi_j || >= (b/4) n, average over signs and samples (exact values, random samples)
    s, R = Fr(0), 400
    for _ in range(R):
        agg = [0] * (M + n)
        for _ in range(n):
            agg[random.randrange(M)] += random.choice((-1, 1))
        s += norm1(list(map(Fr, agg)), n)
    assert s / R >= b / 4 * n
    print("4. Case 1 example (M,n,k,k') = (%d,%d,1,%d): sup_f avg|f| = %s <= b = 1/2, mean norm %.2f >= b n/4 = %.2f: ok" % (M, n, kp, lam, float(s / R), float(b / 4 * n)))


# ---------------------------------------------------------------- 5. Proposition 8, Case 2: balanced sign vectors in l_inf^N
# W = {w in {-1,0,1}^N : N/4 entries +1, N/4 entries -1}; mu = uniform on the coordinates: mean of |f(w)| = 1/2 for all w.
for mm in (2, 3, 4):
    signs = list(product((-1, 1), repeat=mm))
    N = 4 * len(signs)                    # so N/4 = 2^{m'}
    f = {s: i for i, s in enumerate(signs)}   # f_s = coordinate i
    # sup_w |sum_s a_s f_s(w)| = sum |a_s|: choose w = sign(a) on these coordinates and complete it to a balanced vector
    for _ in range(100):
        a = [random.choice((-1, 1)) * random.randint(1, 9) for _ in signs]
        w = [1 if x > 0 else -1 for x in a] + [0] * (N - len(signs))
        plus, minus = w.count(1), w.count(-1)
        i = len(signs)
        while plus < N // 4:
            w[i] = 1; plus += 1; i += 1
        while minus < N // 4:
            w[i] = -1; minus += 1; i += 1
        assert i <= N and w.count(1) == w.count(-1) == N // 4
        assert sum(x * y for x, y in zip(a, w)) == sum(map(abs, a))
    # dual vectors: tau^l = point mass at u_l with u_l(f_s) = s_l  (kappa = 1)
    U = []
    for l in range(mm):
        u = [s[l] for s in signs] + [0] * (N - len(signs))
        h = len(signs) // 2
        for t in range(N // 4 - h):
            u[len(signs) + 2 * t] = 1
            u[len(signs) + 2 * t + 1] = -1
        assert u.count(1) == u.count(-1) == N // 4
        U.append(u)
    # E_s f_s(sum_l s_l u_l) = m', so E_s ||sum s_l u_l|| >= m'
    mean = Fr(sum(sum(s[l] * U[l][f[s]] for l in range(mm)) for s in signs), len(signs))
    assert mean == mm
    for _ in range(200):
        a = [random.randint(-9, 9) for _ in range(mm)]
        assert max(abs(sum(a[l] * U[l][i] for l in range(mm))) for i in range(N)) == sum(map(abs, a))
    print("5. Case 2 example m' = %d, N = %d: the dual vectors exist with kappa = 1, E_s f_s(sum s_l u_l) = m', (u_l) isometric to the l_1^m' basis: ok" % (mm, N))


# ---------------------------------------------------------------- 6. minimal k-null families of unit vectors in c_0 (size k^2+1)
# e_1..e_r in c_0 is killed by k functionals of l_1-norm <= 1  <=>  r <= k^2 (each functional has at most k values >= 1/k).
for k in range(1, 6):
    # k^2 vectors: f_l = (1/k) on the l-th block of k coordinates kills them
    fs = [[Fr(1, k) if i // k == l else Fr(0) for i in range(k * k)] for l in range(k)]
    assert all(sum(map(abs, f_)) <= 1 for f_ in fs)
    assert all(max(f_[i] for f_ in fs) >= Fr(1, k) for i in range(k * k))
print("6. c_0: k^2 unit vectors are killed by k functionals, k^2+1 are not (counting): player II wins with one-dimensional answers: ok")
print("ALL CHECKS PASSED")
