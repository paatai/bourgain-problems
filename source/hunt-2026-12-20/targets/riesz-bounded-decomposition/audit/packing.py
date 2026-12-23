#!/usr/bin/env python3
"""Hostile numerical test of the packing inequality of Section 4 (d = 2, one dyadic grid, one thread).

sum_Q l(Q) g(Q) m(Q) <= C Per(U),   m(Q) = min(|U n Q|, |Q \\ U|)/|Q|,
for the two end point cases with p = 1:
  (B)  sum_{Q in R} l(Q) g(Q) <= l(R) for all dyadic R            (B^1_{1,1}),
  (F)  int_R sup_{x in Q in R} g(Q)/l(Q) dx <= l(R) for all R     (F^1_{1,infinity}).
For a given set U the best g is computed exactly: (B) by the greedy algorithm (laminar constraints), (F) by linear
programming (HiGHS).  Printed: the best constant  max_g sum / Per_1(U),  Per_1 = l^1 perimeter in R^2 (U in [0,1]^2).
"""
import sys, time
import numpy as np


def pyramid(U):
    """m(Q) for all dyadic Q; level k = side 2^-k."""
    L = int(np.log2(U.shape[0]))
    a = U.astype(float)
    P = [a]
    for _ in range(L):
        a = 0.25 * (a[::2, ::2] + a[1::2, ::2] + a[::2, 1::2] + a[1::2, 1::2])
        P.append(a)
    P = P[::-1]
    return [np.minimum(p, 1 - p) for p in P]


def per(U):
    V = np.pad(U.astype(int), 1)
    return (np.abs(np.diff(V, axis=0)).sum() + np.abs(np.diff(V, axis=1)).sum()) / U.shape[0]


def best_B(U):
    M = pyramid(U)
    items = [(m, k, i, j) for k, P in enumerate(M) for (i, j), m in np.ndenumerate(P) if m > 0]
    items.sort(reverse=True)
    room = [np.full(P.shape, 2.0 ** (-k)) for k, P in enumerate(M)]
    tot = 0.0
    for m, k, i, j in items:
        w = min(room[l][i >> (k - l), j >> (k - l)] for l in range(k + 1))
        if w > 0:
            for l in range(k + 1):
                room[l][i >> (k - l), j >> (k - l)] -= w
            tot += w * m
    return tot / per(U)


def best_F(U):
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    M = pyramid(U)
    L = len(M) - 1
    n = 2 ** L
    off_v = np.cumsum([0] + [4 ** k for k in range(L + 1)])
    nv = off_v[-1]
    # variables: v_Q = g(Q)/l(Q) for all Q; V_{l,x} for levels l and leaves x
    c = np.zeros(nv + (L + 1) * n * n)
    for k, P in enumerate(M):
        c[off_v[k]:off_v[k + 1]] = -(4.0 ** (-k)) * P.ravel()
    I, J = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    leaf = (I * n + J).ravel()
    rows, cols, vals, b = [], [], [], []
    r = 0
    for l in range(L + 1):
        s = L - l
        q = off_v[l] + ((I >> s) * 2 ** l + (J >> s)).ravel()
        Vl = nv + l * n * n + leaf
        rr = r + np.arange(n * n)
        rows += [rr, rr]; cols += [q, Vl]; vals += [np.ones(n * n), -np.ones(n * n)]   # v_Q <= V_l
        r += n * n
        if l < L:
            rr = r + np.arange(n * n)
            rows += [rr, rr]; cols += [Vl + n * n, Vl]; vals += [np.ones(n * n), -np.ones(n * n)]  # V_{l+1} <= V_l
            r += n * n
    nb0 = r
    for l in range(L + 1):
        s = L - l
        R = ((I >> s) * 2 ** l + (J >> s)).ravel()
        rows.append(r + R); cols.append(nv + l * n * n + leaf); vals.append(np.full(n * n, 1.0 / (n * n)))
        r += 4 ** l
    b = np.zeros(r)
    p = nb0
    for l in range(L + 1):
        b[p:p + 4 ** l] = 2.0 ** (-l)
        p += 4 ** l
    A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(r, c.size)).tocsr()
    ub = np.concatenate([np.full(4 ** k, 2.0 ** k) for k in range(L + 1)] + [np.full((L + 1) * n * n, np.inf)])
    sol = linprog(c, A_ub=A, b_ub=b, bounds=np.c_[np.zeros(c.size), ub], method="highs-ipm")
    return -sol.fun / per(U)


def families(L, rng):
    n = 2 ** L
    x = (np.arange(n) + 0.5) / n
    X, Y = np.meshgrid(x, x, indexing="ij")
    yield "disc", (X - .5) ** 2 + (Y - .5) ** 2 < .3 ** 2
    yield "left half", X < .5
    yield "one third", X < 1 / 3
    yield "small disc", (X - .5) ** 2 + (Y - .5) ** 2 < .06 ** 2
    U = np.zeros((n, n), bool)
    for k in range(1, L):                       # one square at every scale near the origin
        a = 2.0 ** (-k)
        U |= (X > a) & (X < 1.5 * a) & (Y > a) & (Y < 1.5 * a)
    yield "squares at all scales", U
    for dens in (0.1, 0.25):                    # hierarchical random set: at every level keep / fill at random
        A = np.full((1, 1), -1)
        for k in range(L):
            A = np.kron(A, np.ones((2, 2), int))
            z = rng.random(A.shape)
            A = np.where((A < 0) & (z < dens), 1, np.where((A < 0) & (z > 1 - dens), 0, A))
        yield f"random tree {dens}", A == 1
    U = np.zeros((n, n), bool)                  # teeth of all widths on a line
    for k in range(1, L - 1):
        a = 2.0 ** (-k)
        U |= (X > a) & (X < 2 * a) & (np.floor(Y / a * 2) % 2 == 0)
    yield "teeth of all scales", U
    U = np.zeros((n, n), bool)
    for k in range(1, L - 1):                   # sparse dust: at scale 2^-k few squares, density 2^-k
        a = 2.0 ** (-k)
        for _ in range(int(2 ** k / k ** 2) + 1):
            i, j = rng.random(2) * (1 - a)
            U |= (X > i) & (X < i + a / 2) & (Y > j) & (Y < j + a / 2)
    yield "dust", U


if __name__ == "__main__":
    mode, Ls = sys.argv[1], [int(a) for a in sys.argv[2].split(",")]
    f = {"B": best_B, "F": best_F}[mode]
    for L in Ls:
        rng = np.random.default_rng(1)
        for name, U in families(L, rng):
            t0 = time.time()
            print(f"({mode}) L={L} {name:24s} Per={per(U):8.3f} best constant={f(U):.4f}  time={time.time() - t0:.1f}s", flush=True)
        if mode == "B" or L <= 4:               # hill climbing over sets U made of 8x8 or 16x16 cells
            n = 8 if mode == "F" else 16
            n = min(n, 2 ** L)
            best = 0
            for trial in range(4):
                U = rng.random((n, n)) < 0.5
                cur = f(U)
                for step in range(150 if mode == "F" else 400):
                    V = U.copy()
                    k = rng.integers(0, 3)
                    a = 2 ** k
                    i, j = rng.integers(0, n // a, 2) * a
                    V[i:i + a, j:j + a] ^= True
                    if per(V) == 0:
                        continue
                    new = f(V)
                    if new >= cur:
                        U, cur = V, new
                best = max(best, cur)
            print(f"({mode}) hill climbing on {n}x{n} cells: best constant={best:.4f}", flush=True)
