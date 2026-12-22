#!/usr/bin/env python3
"""Checks of the two mathematical additions of version 2 (changes 7 and 14).

A  extension of f from Gamma_K to Gamma_{K+M}, affine in the distance from e^- on
   the copy that replaces e: same Lipschitz constant (exact arithmetic).
B  the map of Gamma_{K+M} to the metric graph |Gamma_K| is 1-Lipschitz, every
   point of a copy lies on a geodesic from e^- to e^+, and the preimages of the
   open stars have diameter at most 2 L^{-K}.
C  projection constants of Lip_0(D_n), Lip_0(L_n) for small n by linear
   programming, compared with (2n+1)/3 and (3n-5)/8, (n+3)/2.
D  Hausdorff dimension: law of the relative distance to the end points of the
   copy of generation K (exact), needed for the Borel-Cantelli argument.
"""
import itertools
import random
from collections import deque
from fractions import Fraction as Fr

random.seed(20261222)
ok = True


def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" | " + info if info else ""))


DIAMOND = (2, 4, [(0, 2), (2, 1), (0, 3), (3, 1)])                       # s=0, t=1
LAAKSO = (4, 6, [(0, 2), (2, 3), (3, 4), (2, 5), (5, 4), (4, 1)])


def refine(nv, edges, tags, G):
    L, n, gam = G
    new, ntags = [], []
    for (u, v), tag in zip(edges, tags):
        loc = {0: u, 1: v}
        for k in range(2, n):
            loc[k] = nv
            nv += 1
        for a, b in gam:
            new.append((loc[a], loc[b]))
            ntags.append(tag)
    return nv, new, ntags


def build(G, K, M):
    nv, E, tags = 2, [(0, 1)], [0]
    for _ in range(K):
        nv, E, tags = refine(nv, E, tags, G)
    coarse, nc = list(E), nv
    tags = list(range(len(E)))
    for _ in range(M):
        nv, E, tags = refine(nv, E, tags, G)
    return nc, coarse, nv, E, tags


def dists(nv, E):
    adj = [[] for _ in range(nv)]
    for u, v in E:
        adj[u].append(v)
        adj[v].append(u)
    D = []
    for s in range(nv):
        d = [-1] * nv
        d[s] = 0
        q = deque([s])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if d[y] < 0:
                    d[y] = d[x] + 1
                    q.append(y)
        D.append(d)
    return D


for name, G, K, M in (("diamond", DIAMOND, 2, 2), ("diamond", DIAMOND, 1, 3), ("Laakso", LAAKSO, 1, 2), ("Laakso", LAAKSO, 2, 1)):
    L = G[0]
    nc, C, nv, E, tags = build(G, K, M)
    D = dists(nv, E)                         # unit: L^-(K+M); edges of Gamma_K have length L^M
    U = L ** M
    where = [[] for _ in range(nv)]
    for (u, v), t in zip(E, tags):
        for x in (u, v):
            if t not in where[x]:
                where[x].append(t)
    pos = {(x, t): D[C[t][0]][x] for x in range(nv) for t in where[x]}
    geo = all(D[C[t][0]][x] + D[x][C[t][1]] == U for x in range(nv) for t in where[x])
    ends = all((pos[x, t] == 0) == (x == C[t][0]) and (pos[x, t] == U) == (x == C[t][1]) for x in range(nv) for t in where[x])
    bad = 0
    for _ in range(20):
        f = [Fr(0)] + [Fr(random.randint(-50, 50)) for _ in range(nc - 1)]
        lip = max(abs(f[a] - f[b]) / D[a][b] for a in range(nc) for b in range(a))
        g = [None] * nv
        for x in range(nv):
            vals = {f[C[t][0]] + (f[C[t][1]] - f[C[t][0]]) * Fr(pos[x, t], U) for t in where[x]}
            bad += len(vals) != 1
            g[x] = vals.pop()
        bad += any(g[x] != f[x] for x in range(nc))
        lip2 = max(abs(g[a] - g[b]) / D[a][b] for a in range(nv) for b in range(a))
        bad += lip2 != lip
    check(f"A {name} Gamma_{K} in Gamma_{K+M}: extension keeps the Lipschitz constant", bad == 0, f"{nc} and {nv} vertices")

    def dist_graph(p, q):
        (s, a), (t, b) = p, q
        best = abs(a - b) if s == t else 10 ** 9
        for i, da in ((0, a), (1, U - a)):
            for j, db in ((0, b), (1, U - b)):
                best = min(best, da + D[C[s][i]][C[t][j]] + db)
        return best
    lip1 = all(dist_graph((where[x][0], pos[x, where[x][0]]), (where[y][0], pos[y, where[y][0]])) <= D[x][y]
               for x in range(nv) for y in range(x))
    dm = 0
    for v in range(nc):
        star = {x for x in range(nv) for t in where[x] if v in C[t] and (x == v or 0 < pos[x, t] < U)}
        dm = max(dm, max(D[x][y] for x in star for y in star))
    check(f"B {name} Gamma_{K+M} -> |Gamma_{K}|: 1-Lipschitz, geodesics, end points, stars", lip1 and geo and ends and dm <= 2 * U,
          f"largest star preimage has diameter {Fr(dm, U)} L^-K")

try:
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix

    def projection_constant(G, n):
        """min ||P||, P a projection of l_inf(E) onto {x_f}: LP in P = I - Z R."""
        nv, E, _ = refine(2, [(0, 1)], [0], G) if n == 1 else (None, None, None)
        if n > 1:
            nv, E, t = 2, [(0, 1)], [0]
            for _ in range(n):
                nv, E, t = refine(nv, E, t, G)
        m = len(E)
        B = np.zeros((m, nv))
        for k, (u, v) in enumerate(E):
            B[k, v] += 1
            B[k, u] -= 1
        u, s, vt = np.linalg.svd(B)
        r = int((s > 1e-9).sum())
        R = u[:, r:].T                                   # rows: relations, R B = 0
        c = m - r
        # variables: Z (m x c), T (m x m) >= |I - Z R|, w; minimise w
        nZ, nT = m * c, m * m
        rows, cols, vals, rhs = [], [], [], []
        k = 0
        for i in range(m):
            for j in range(m):
                for sg in (1, -1):                       # sg*(I-ZR)_ij <= T_ij
                    for a in range(c):
                        if abs(R[a, j]) > 1e-12:
                            rows.append(k); cols.append(i * c + a); vals.append(-sg * R[a, j])
                    rows.append(k); cols.append(nZ + i * m + j); vals.append(-1.0)
                    rhs.append(-sg * (i == j))
                    k += 1
        for i in range(m):
            for j in range(m):
                rows.append(k); cols.append(nZ + i * m + j); vals.append(1.0)
            rows.append(k); cols.append(nZ + nT); vals.append(-1.0)
            rhs.append(0.0)
            k += 1
        A = coo_matrix((vals, (rows, cols)), shape=(k, nZ + nT + 1))
        er, ec, ev, eb = [], [], [], []
        q = 0
        for a in range(c):                               # R Z = I_c, so that R P = 0
            for b in range(c):
                for i in range(m):
                    if abs(R[a, i]) > 1e-12:
                        er.append(q); ec.append(i * c + b); ev.append(R[a, i])
                eb.append(float(a == b))
                q += 1
        Aeq = coo_matrix((ev, (er, ec)), shape=(q, nZ + nT + 1))
        cost = np.zeros(nZ + nT + 1)
        cost[-1] = 1
        res = linprog(cost, A_ub=A, b_ub=rhs, A_eq=Aeq, b_eq=eb, bounds=[(None, None)] * nZ + [(0, None)] * (nT + 1), method="highs")
        return res.fun if res.status == 0 else None

    d = [projection_constant(DIAMOND, n) for n in (1, 2)]
    l = [projection_constant(LAAKSO, n) for n in (1,)]
    check("C diamond: projection constants grow and respect the lower bound (2n+1)/3",
          all(v is not None and v >= (2 * n + 1) / 3 - 1e-7 for n, v in enumerate(d, 1)) and d[1] > d[0] + 0.05,
          "n=1,2: " + ", ".join(f"{v:.5f}" for v in d))
    check("C Laakso: (3n-5)/8 <= projection constant <= (n+3)/2 for n=1",
          all(v is not None and (3 * n - 5) / 8 - 1e-7 <= v <= (n + 3) / 2 + 1e-7 for n, v in enumerate(l, 1)),
          "n=1: " + ", ".join(f"{v:.5f}" for v in l))
except ImportError:
    print("SKIP C (no scipy)")

for name, G in (("diamond", DIAMOND), ("Laakso", LAAKSO)):
    L, n, gam = G
    D1 = dists(n, gam)
    first = sum(1 for a, b in gam if D1[0][a] == 0)
    last = sum(1 for a, b in gam if D1[0][a] == L - 1)
    p = Fr(max(first, last), len(gam))
    # P(relative distance to e^- is < L^-m) = p^m; with L^-m about K^-2 this is about K^(-2 log(1/p)/log L)
    import math
    expo = 2 * math.log(1 / p) / math.log(L)
    dim = math.log(len(gam)) / math.log(L)
    check(f"D {name}: P(dist to an end point < K^-2 L^-K) is summable", expo > 1, f"about K^-{expo:.2f}; dimension log{len(gam)}/log{L} = {dim:.4f}")

print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
