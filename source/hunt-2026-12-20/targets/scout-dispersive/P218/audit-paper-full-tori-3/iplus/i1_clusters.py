#!/usr/bin/env python3
"""Theorem I+ (BLIND13-RATES, 6(b), 6(e)): cluster lengths and the count, brute force on small random sets of modes.
 d(n,l) = max(1, min(|x_n-x_l|, l_{min([n],[l])-1})) for |[n]-[l]| <= 1, no edge otherwise; w(A) = minimal Steiner tree.
 (1) (6.4): w monotone, w(A u A') <= w(A)+w(A') if A and A' meet;
 (2) list inequality: first-visit order of a minimal tree gives sum w({n_h,n_{h+1}}) <= 2 w(A);
 (3) sum_k e^{-y|k|_N} (exact, over all k in Z^S) <= 1 + sum_j 2^j sum_lists prod alpha prod e^{-c w} (matrix form).
 (4) star estimate of 6(c)1: w({n_i}) <= sum(1+2 min(|x-x_i|, l_{[n_i]-1})) for modes in the rings [x],[x]+1."""
import itertools, math, random
import numpy as np
random.seed(5)


def make(npts, dim):
    ell = {0: 2.0, 1: 4.0, 2: 9.0, 3: 20.0}
    pts = []
    for _ in range(npts):
        r = random.choice([1, 2, 3])
        R = {1: (0, 10), 2: (10, 40), 3: (40, 160)}[r]
        rad = random.uniform(*R)
        v = np.random.default_rng(random.randrange(10**9)).normal(size=dim)
        v = v / np.max(np.abs(v)) * rad
        pts.append((r, np.round(v)))
    d = np.full((npts, npts), np.inf)
    for i in range(npts):
        d[i, i] = 0
        for j in range(npts):
            if i != j and abs(pts[i][0] - pts[j][0]) <= 1:
                d[i, j] = max(1.0, min(float(np.max(np.abs(pts[i][1] - pts[j][1]))), ell[min(pts[i][0], pts[j][0]) - 1]))
    return pts, d, ell


def mst(d, B):
    B = list(B); inn = [B[0]]; out = B[1:]; tot = 0.0; edges = []
    while out:
        best = min(((d[i, j], i, j) for i in inn for j in out))
        if best[0] == np.inf:
            return np.inf, None
        tot += best[0]; edges.append((best[1], best[2])); inn.append(best[2]); out.remove(best[2])
    return tot, edges


def steiner(d):
    n = d.shape[0]; W = {}; T = {}
    full = [tuple(b) for k in range(1, n + 1) for b in itertools.combinations(range(n), k)]
    val = {b: mst(d, b) for b in full}
    for a in full:
        sa = set(a); best = (np.inf, None)
        for b in full:
            if sa <= set(b) and val[b][0] < best[0]:
                best = (val[b][0], b)
        W[frozenset(a)] = best[0]; T[frozenset(a)] = best[1]
    W[frozenset()] = 0.0
    return W, T, val


def first_visit(edges, root):
    adj = {}
    for i, j in edges:
        adj.setdefault(i, []).append(j); adj.setdefault(j, []).append(i)
    order = []; seen = set()
    def go(v):
        seen.add(v); order.append(v)
        for u in adj.get(v, []):
            if u not in seen:
                go(u)
    go(root)
    return order


bad = [0, 0, 0, 0]; cnt = [0, 0, 0, 0]; worst = [0, 0, 0, 0]
for trial in range(12):
    n = 7; dim = random.choice([1, 2])
    pts, d, ell = make(n, dim)
    if len({p[0] for p in pts}) == 2 and 2 not in {p[0] for p in pts}:
        continue
    W, T, val = steiner(d)
    subs = [s for s in W if len(s) > 0]
    for A in subs:
        for B in subs:
            if A & B and W[A] < np.inf and W[B] < np.inf:
                cnt[0] += 1
                r = W[A | B] - W[A] - W[B]
                if r > 1e-9 or (A <= B and W[A] > W[B] + 1e-9):
                    bad[0] += 1
    for A in subs:
        if len(A) >= 2 and W[A] < np.inf:
            e = val[T[A]][1]
            for root in A:
                o = [v for v in first_visit(e, root) if v in A]
                s = sum(W[frozenset((o[h], o[h + 1]))] for h in range(len(o) - 1))
                cnt[1] += 1; worst[1] = max(worst[1], s / (2 * W[A]))
                if s > 2 * W[A] + 1e-9:
                    bad[1] += 1
    for y, D0, g in [(1.0, 1.6, 0.3), (0.5, 4.0, 0.2), (1.0, 3.0, 0.05)]:
        Del = np.array([D0 * (1 + 0.2 * p[0]) for p in pts])
        exact = 1.0
        for A in subs:
            if W[A] < np.inf:
                exact += np.prod([2 / (math.exp(y * Del[i]) - 1) for i in A]) * math.exp(-y * g * W[A])
        al = np.exp(-y * Del)
        K = np.array([[math.exp(-y * g * W[frozenset((i, j))] / 2) if i != j else 1.0 for j in range(n)] for i in range(n)])
        M = 2 * K * al[None, :]
        rho = max(abs(np.linalg.eigvals(M)))
        if rho < 1:
            bound = 1 + 2 * al @ np.linalg.solve(np.eye(n) - M, np.ones(n))
            cnt[2] += 1; worst[2] = max(worst[2], exact / bound)
            if exact > bound * (1 + 1e-12):
                bad[2] += 1
    for _ in range(300):
        rx = random.choice([1, 2]); idx = [i for i in range(n) if pts[i][0] in (rx, rx + 1)]
        if len(idx) < 2:
            continue
        A = random.sample(idx, random.randint(2, min(5, len(idx))))
        base = pts[random.choice(idx)][1]
        x = base + np.array([random.randint(-6, 6) for _ in range(dim)])
        s = sum(1 + 2 * min(float(np.max(np.abs(x - pts[i][1]))), ell[pts[i][0] - 1]) for i in A)
        cnt[3] += 1; worst[3] = max(worst[3], W[frozenset(A)] / s)
        if W[frozenset(A)] > s + 1e-9:
            bad[3] += 1
for t, name in enumerate(['(6.4)', 'list inequality', 'generating function', 'star estimate']):
    print('%-20s tests %7d  violations %d  worst quotient %.3f' % (name, cnt[t], bad[t], worst[t]))
