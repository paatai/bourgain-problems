#!/usr/bin/env python3
"""Exact representation numbers A(I_m, T) = #{X in Z^{m x n}: X^T X = T} by enumeration,
and an exact evaluator of the Bourgain-Demeter IMRN 2015 Prop 4.2 sum (and its m = n+2 variant).
Used by the siegel-caps KILLER tests (items c, d)."""
import itertools, math
from functools import lru_cache
import numpy as np

# ---------------- vectors of given norm in Z^m ----------------
@lru_cache(maxsize=None)
def vectors_of_norm(N, m=5):
    out = []
    def rec(prefix, rem, k):
        if k == m:
            if rem == 0:
                out.append(tuple(prefix))
            return
        if k == m - 1:
            r = math.isqrt(rem)
            if r * r == rem:
                out.append(tuple(prefix + [r]))
                if r: out.append(tuple(prefix + [-r]))
            return
        r = math.isqrt(rem)
        for x in range(-r, r + 1):
            rec(prefix + [x], rem - x * x, k + 1)
    rec([], N, 0)
    return np.array(out, dtype=np.int64).reshape(-1, m)

def orbit_reps(V):
    """orbit representatives of rows of V under signed permutations, with orbit sizes."""
    seen = {}
    m = V.shape[1]
    for v in V:
        key = tuple(sorted(abs(int(t)) for t in v))
        seen[key] = seen.get(key, 0) + 1
    reps = []
    for key, cnt in seen.items():
        reps.append((np.array(key, dtype=np.int64), cnt))
    return reps

def count_reps(T, m=5):
    """A(I_m, T) for symmetric positive (semi)definite integer T (n x n), exact."""
    T = [list(map(int, r)) for r in T]
    n = len(T)
    lists = [vectors_of_norm(T[i][i], m) for i in range(n)]
    if any(len(L) == 0 for L in lists):
        return 0
    total = 0
    for x1, orb in orbit_reps(lists[0]):
        # candidates for x^i (i>=2) filtered by dot with x1
        cands = [None] + [lists[i][lists[i] @ x1 == T[0][i]] for i in range(1, n)]
        total += orb * _extend([x1], cands, T, 1, n)
    return total

def _extend(chosen, cands, T, k, n):
    if k == n:
        return 1
    C = cands[k]
    if len(C) == 0:
        return 0
    if k == n - 1:
        mask = np.ones(len(C), dtype=bool)
        for j in range(1, k):
            mask &= (C @ chosen[j] == T[j][k])
        return int(mask.sum())
    cnt = 0
    # filter remaining candidate lists progressively
    mask = np.ones(len(C), dtype=bool)
    for j in range(1, k):
        mask &= (C @ chosen[j] == T[j][k])
    for x in C[mask]:
        newc = list(cands)
        for i in range(k + 1, n):
            newc[i] = cands[i][cands[i] @ x == T[k][i]]
        cnt += _extend(chosen + [x], newc, T, k + 1, n)
    return cnt

# ---------------- p-adic helpers ----------------
def vp(x, p):
    if x == 0:
        return 10**9
    x = abs(x); e = 0
    while x % p == 0:
        x //= p; e += 1
    return e

def det_int(A):
    import sympy
    return int(sympy.Matrix(A).det())

def minor(T, rows, cols):
    if len(rows) == 0:
        return 1
    return det_int([[T[r][c] for c in cols] for r in rows])

def prop42_sum(T, p, extra=0, orders=None):
    """BD Prop 4.2 bound  sum_{l: sum l_i <= o_p(det)} p^{beta_2+...+beta_n - extra*sum l_i},
    minimised over simultaneous row/column orderings.  extra = m-n-1 (0 for m=n+1)."""
    n = len(T)
    D = det_int(T)
    K = vp(D, p)
    if orders is None:
        orders = list(itertools.permutations(range(n)))
    # all l-tuples
    ls = np.array([l for l in itertools.product(range(K + 1), repeat=n) if sum(l) <= K], dtype=np.int64)
    best = None; best_order = None
    mcache = {}
    for sig in orders:
        P = [[T[sig[i]][sig[j]] for j in range(n)] for i in range(n)]
        mk = [0]
        for k in range(1, n):
            rows = list(range(k))
            key = (tuple(sorted(sig[:k])),)
            if key in mcache:
                mk.append(mcache[key]); continue
            v = min(vp(minor(P, rows, list(A)), p) for A in itertools.combinations(range(n), k))
            mcache[key] = v
            mk.append(v)
        cum = np.cumsum(ls, axis=1)  # cum[:,k-1] = l_1+..+l_k
        expo = -extra * ls.sum(axis=1)
        for i in range(2, n + 1):     # beta_i, 1-based i
            li = ls[:, i - 1]
            terms = [(i - 1) * li]
            for k in range(1, i):
                terms.append((i - 1 - k) * li + mk[k] - cum[:, k - 1])
            expo = expo + np.min(np.stack(terms), axis=0)
        s = float(np.sum(np.power(float(p), expo.astype(float))))
        if best is None or s < best:
            best = s; best_order = sig
    return best, best_order

def flag_bound_4(T, p):
    """exponent used in BD 'divisorcasefived': min over |A|=3, i in A of
    min_j o_p(T_ij) + min_{|B|=3} o_p(mu_{A,B})."""
    n = 4
    best = 10**9
    for A in itertools.combinations(range(n), 3):
        gA = min(vp(minor(T, list(A), list(B)), p) for B in itertools.combinations(range(n), 3))
        for i in A:
            r = min(vp(T[i][j], p) for j in range(n))
            best = min(best, r + gA)
    return best

def primes_of(D):
    import sympy
    return sorted(sympy.factorint(abs(D)).keys())
