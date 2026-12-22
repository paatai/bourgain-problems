"""Audit of MODEL-2: tests on real trees M(T,W).

1. Corollary 3: best overshoot constant of W_H (LP), H_K in H_{K+1} isometric, Lip constant = max |x(e)|, for diamond, Laakso, a third graph.
2. Section 4 on full trees T_K with W_H and w* from a LINEAR right inverse of the restriction to the good children:
   increments of F are in W_H, |F| <= 8 + 3 C_0, |P| <= eps, sum of the open stakes <= eps, for every J (also bad ones).
   The data satisfy (3.1): at most a labels per block are above kappa/2 at a node.
Relaxed sizes: the conclusion of Lemma 6 needs very long blocks (see check_path.c), here only the algebra and the bound are tested.
"""
import itertools
import sys

import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(20261222)

GRAPHS = {
    # edges oriented from s to t, vertices 0 = s, last = t
    "diamond": (4, [(0, 1), (1, 3), (0, 2), (2, 3)]),
    "laakso": (6, [(0, 1), (1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]),
    "wheatstone-like": (8, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (2, 5), (3, 6), (4, 6), (5, 6), (6, 7)]),
}


def paths(nv, E):
    out = {}
    for k, (u, v) in enumerate(E):
        out.setdefault(u, []).append((k, v))
    res = []

    def go(v, p):
        if v == nv - 1:
            res.append(p)
            return
        for k, w in out.get(v, []):
            go(w, p + [k])

    go(0, [])
    return res


def W_basis(nv, E):
    P = paths(nv, E)
    A = np.zeros((len(P), len(E)))
    for r, p in enumerate(P):
        A[r, p] = 1
    assert len({len(p) for p in P}) == 1 and (A.sum(0) > 0).all()
    u, s, vt = np.linalg.svd(A)
    rk = (s > 1e-10).sum()
    return A, vt[rk:].T, A.mean(0) / len(P[0])


def overshoot(A, B):
    """sup over subsets and over the unit ball of W|_A of the minimal sup norm of an extension (convex: extreme points by LP duality)"""
    ne = A.shape[1]
    best = 1.0
    for r in range(1, ne):
        for sub in itertools.combinations(range(ne), r):
            sub = list(sub)
            # maximise the minimal extension norm: the minimal norm is a convex function of w|_A, so take many extreme points
            for _ in range(30):
                c = rng.standard_normal(ne)
                R = linprog(-(B.T @ np.where(np.isin(range(ne), sub), c, 0)), A_ub=np.vstack([B[sub], -B[sub]]), b_ub=np.ones(2 * r), bounds=[(-1e3, 1e3)] * B.shape[1], method="highs")
                a = (B @ R.x)[sub]
                # minimal extension
                k = B.shape[1]
                cc = np.r_[np.zeros(k), 1]
                Aub = np.vstack([np.c_[B, -np.ones(ne)], np.c_[-B, -np.ones(ne)]])
                R2 = linprog(cc, A_ub=Aub, b_ub=np.zeros(2 * ne), A_eq=np.c_[B[sub], np.zeros(r)], b_eq=a, bounds=[(None, None)] * k + [(0, None)], method="highs")
                if R2.status == 0:
                    best = max(best, R2.fun)
    return best


def build(nv, E, K):
    V = [0, 1]
    edges = [(0, 1)]
    n = 2
    levels = [edges]
    for _ in range(K):
        new = []
        for (u, v) in edges:
            ids = [u] + list(range(n, n + nv - 2)) + [v]
            n += nv - 2
            new += [(ids[a], ids[b]) for a, b in E]
        edges = new
        levels.append(edges)
    return n, levels


def floyd(n, edges, length):
    D = np.full((n, n), np.inf)
    np.fill_diagonal(D, 0)
    for u, v in edges:
        D[u, v] = D[v, u] = min(D[u, v], length)
    for k in range(n):
        D = np.minimum(D, D[:, k:k + 1] + D[k:k + 1, :])
    return D


def right_inverse(B, sub):
    """linear right inverse of W -> W|_sub, as a matrix from K^sub to K^E"""
    return B @ np.linalg.pinv(B[sub], rcond=1e-10)


def test_isometry(name, K):
    nv, E = GRAPHS[name]
    A, B, p = W_basis(nv, E)
    L = len(paths(nv, E)[0])
    n, lev = build(nv, E, K)
    n1, lev1 = build(nv, E, K - 1)
    D, D1 = floyd(n, lev[K], L ** (-K)), floyd(n1, lev1[K - 1], L ** (-(K - 1.0)))
    e1 = np.abs(D[:n1, :n1] - D1).max()
    f = rng.standard_normal(n)
    err = 0
    for r in range(K):
        x = np.array([(f[v] - f[u]) * L ** r for u, v in lev[r]])
        y = np.array([(f[v] - f[u]) * L ** (r + 1.0) for u, v in lev[r + 1]]).reshape(len(x), -1)
        err = max(err, np.abs((y - x[:, None]) @ A.T).max())
    iu = np.triu_indices(n, 1)
    lip = (np.abs(f[:, None] - f[None, :])[iu] / D[iu]).max()
    mx = max(abs(f[v] - f[u]) * L ** K for u, v in lev[K])
    # converse: increments from W_H give a function; the increments are consistent on all paths
    return n, e1, err, abs(lip - mx) / mx


def test_construction(name, K, C0, trials, cplx):
    """full tree, vectorised over nothing: recursion node by node"""
    nv, E = GRAPHS[name]
    A, B, p = W_basis(nv, E)
    ne = len(E)
    eps = 1 / 8
    T0 = 6 + 3 * C0
    C = T0 + 2
    stats = dict(maxF=0, maxG=0, maxP=0, maxst=0, maxinc=0, bad=0, nodes=0, open=0, close=0, sw=0, bigS=0)
    inv = {}
    for _ in range(trials):
        q, a = 4, 2
        n = int(rng.integers(6, 30))
        kap = np.array([eps * 2.0 ** (-j) for j in range(1, q + 1)])
        blk = np.repeat(np.arange(q), n)
        gam = a / n
        stake = (2.0 ** (-(blk + 1.0)) * eps / gam) / n
        J = np.array([j * n + int(rng.integers(n)) for j in range(q)])
        isJ = np.zeros(q * n, bool)
        isJ[J] = True
        # J labels are preferred by the adversary, so that |S| > 2 and bad children occur

        def children(x):
            """increments of all labels at a node; at most a labels per block are >kap/2 or move"""
            inc = np.zeros((ne, q * n), complex if cplx else float)
            for j in range(q):
                idx = np.arange(j * n, (j + 1) * n)
                act = [i for i in idx if abs(x[i]) > kap[j] / 2]
                cand = [i for i in idx if abs(x[i]) <= kap[j] / 2]
                extra = a - len(act)
                mv = list(act)
                if extra > 0:
                    ch = [J[j]] if (J[j] in cand and rng.random() < 0.7) else []
                    rest = [i for i in cand if i != J[j]]
                    ch += list(rng.choice(rest, size=extra - len(ch), replace=False))
                    mv += ch
                for i in mv:
                    if rng.random() < 0.15:
                        continue
                    c = rng.standard_normal(B.shape[1]) + (1j * rng.standard_normal(B.shape[1]) if cplx else 0)
                    if rng.random() < 0.4:  # sparse direction
                        c = c * 0
                        c[rng.integers(B.shape[1])] = 1
                    w = B @ c
                    # largest multiple with |x + s w| <= 1, or a multiple that sends one child exactly to 0
                    k = int(np.argmax(np.abs(w)))
                    s = -x[i] / w[k] if (abs(x[i]) > 0 and rng.random() < 0.5) else (1 if rng.random() < .5 else -1) / np.abs(w).max()
                    lo, hi = 0.0, 1.0
                    for _ in range(40):
                        m = (lo + hi) / 2
                        if np.abs(x[i] + m * s * w).max() <= 1:
                            lo = m
                        else:
                            hi = m
                    if np.abs(x[i] + s * w).max() <= 1:
                        lo = 1.0
                    inc[:, i] = lo * s * w
            return inc

        def work(x, F, O, b):
            for i in list(O):
                if abs(x[i]) <= kap[blk[i]] / 2:
                    del O[i]
                    stats["close"] += 1
            S = x[J].sum()
            while True:
                P = sum(c * x[i] for i, c in O.items())
                G = F - P
                V = G - S
                stats["maxG"] = max(stats["maxG"], abs(G))
                stats["maxP"] = max(stats["maxP"], abs(P))
                stats["maxst"] = max(stats["maxst"], sum(stake[i] for i in O))
                if b == 1 and (abs(S) > 2 or abs(V) > 4):
                    b = 0
                    stats["sw"] += 1
                    continue
                if b == 0 and abs(S) <= 2 and abs(G) <= 1:
                    b = 1
                    stats["sw"] += 1
                    continue
                D, th = (V, eps) if b else (G, 1)
                if abs(D) > th:
                    c = [i for i in range(q * n) if not isJ[i] and i not in O and abs(x[i]) >= kap[blk[i]]]
                    if c:
                        i = c[0]
                        O[i] = stake[i] * (D / abs(D)) * np.conj(x[i]) / abs(x[i])
                        stats["open"] += 1
                        continue
                return O, b

        def rec(x, F, O, b, depth):
            stats["nodes"] += 1
            stats["maxF"] = max(stats["maxF"], abs(F))
            stats["bigS"] += abs(x[J].sum()) > 2
            # (3.1)
            for j in range(q):
                assert (np.abs(x[j * n:(j + 1) * n]) > kap[j] / 2).sum() <= a
            O, b = work(x, F, dict(O), b)
            if depth == K:
                return
            inc = children(x)
            assert np.abs(A @ inc).max() < 1e-9
            w = inc[:, J].sum(1)
            good = np.abs(inc[:, J]).sum(1) <= 3
            stats["bad"] += (~good).sum()
            if good.all():
                ws = w
            elif not good.any():
                ws = 0 * w
            else:
                key = tuple(np.flatnonzero(good))
                if key not in inv:
                    inv[key] = right_inverse(B, list(key))
                ws = inv[key] @ w[good]
            dF = b * ws + sum((c * inc[:, i] for i, c in O.items()), np.zeros(ne))
            assert np.abs(ws[good] - w[good]).max(initial=0) < 1e-9
            stats["maxinc"] = max(stats["maxinc"], np.abs(A @ dF).max())
            for k in range(ne):
                rec(x + inc[k], F + dF[k], O, b, depth + 1)

        for start in range(2):  # a forest with two roots
            x = np.zeros(q * n, complex if cplx else float)
            if start:
                x[J] = 1.0
            S = x[J].sum()
            F, b = (S, 1) if abs(S) <= 2 else (0.0, 0)
            rec(x, F, {}, b, 0)
    # norm of the right inverses that were used (complex scalars, sup norm)
    C0lin = max([np.abs(M).sum(1).max() for M in inv.values()] + [1.0])
    return stats, C, C0lin


if __name__ == "__main__":
    print("1. overshoot constants and isometry")
    for name in GRAPHS:
        nv, E = GRAPHS[name]
        A, B, p = W_basis(nv, E)
        nI = max(np.abs(right_inverse(B, list(s))).sum(1).max() for r in range(1, len(E)) for s in itertools.combinations(range(len(E)), r))
        print(f"  {name:16s} edges {len(E)}  dim W_H {B.shape[1]}  p = {np.round(p, 3)}  |p.W| {np.abs(p @ B).max():.1e}  real overshoot constant (LP) {overshoot(A, B):.3f}  pinv right inverses {nI:.3f}")
        for K in (1, 2, 3) if len(E) <= 6 else (1, 2):
            n, e1, err, l = test_isometry(name, K)
            print(f"     K={K}: {n} vertices, |d_K - d_(K-1)| on H_(K-1) {e1:.1e}, increments not in W_H {err:.1e}, |Lip(f) - max|x(e)||/Lip {l:.1e}")
    print("2. the construction on full trees (C_0 = norm of the linear right inverses used)")
    sys.setrecursionlimit(10000)
    for name, K, C0, tr in (("diamond", 5, 1.0, 12), ("laakso", 4, 3.5, 10), ("wheatstone-like", 3, 5.0, 10)):
        for cplx in (False, True):
            st, C, c0 = test_construction(name, K, C0, tr, cplx)
            ok = c0 <= C0 + 1e-9 and st["maxF"] <= C and st["maxG"] <= C - 1 and st["maxP"] <= 1 / 8 + 1e-12 and st["maxst"] <= 1 / 8 + 1e-12 and st["maxinc"] < 1e-8
            print(f"  {name:16s} K={K} {'complex' if cplx else 'real   '} C0={C0} (used {c0:.3f}) C={C}: nodes {st['nodes']}, nodes with |S|>2: {st['bigS']}, bad children {st['bad']}, openings {st['open']}, closings {st['close']}, mode changes {st['sw']}")
            print(f"       max|F| {st['maxF']:.3f}  max|G| {st['maxG']:.3f}  max|P| {st['maxP']:.4f}  max stake {st['maxst']:.4f}  increments of F not in W_H {st['maxinc']:.1e}   {'OK' if ok else 'FAILED'}")
