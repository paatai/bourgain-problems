#!/usr/bin/env python3
"""
AUDITOR2 (monotone-pnt): adversarial test of Proposition A (BLIND1.md) over ALL monotone F.

For fixed G >= 0 on {0,1}^m, sup over monotone F with values in [0,1] of |E[GF] - EG EF| = |E[(G-EG)F]| is
attained at an up-set indicator, and max over up-sets U of sum_{y in U} w(y) is a maximum-weight-closure problem,
solved exactly by a minimum cut (source->y cap w>0, y->sink cap -w>0, y->y+e_j infinite). Weights are scaled
to integers, so the optimum is exact for the scaled weights (relative rounding < 1e-6).
Compares sup_F LHS with min over delta of the Prop. A right-hand side
    RHS(delta) = EG sqrt((1+delta^2)^m - 1)/2 + sqrt(sum_{T != 0} (1-delta)^{|T|} hatG(T)^2)/2.
Also reports, for the true G = Lambda on odd x < 2^n, the exact worst-case error
    max_f |sum_{0<x<2^n} Lambda(x) f(x) - 2^{n+1} mu| / 2^n   over monotone f supported on odd x,
for n <= 17 (NUMERICAL; floating Lambda rounded to 1e-6 relative).
"""
import math
import time

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow


def popcounts(M):
    idx = np.arange(1 << M, dtype=np.int64)
    c = np.zeros(1 << M, dtype=np.int64)
    for j in range(M):
        c += (idx >> j) & 1
    return c


def fwht(a):
    a = np.array(a, dtype=np.float64)
    n = a.size
    h = 1
    while h < n:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]
        y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1)
        h *= 2
    return a


def max_closure(wint, m):
    """max over up-sets U of sum_{y in U} wint[y] (integers); returns (value, indicator)."""
    N = 1 << m
    s, t = N, N + 1
    pos = wint > 0
    total_pos = int(wint[pos].sum())
    INF = total_pos + 1
    assert INF < 2 ** 31 - 1
    rows, cols, caps = [], [], []
    ys = np.nonzero(pos)[0]
    rows.append(np.full(ys.size, s)); cols.append(ys); caps.append(wint[ys])
    yn = np.nonzero(wint < 0)[0]
    rows.append(yn); cols.append(np.full(yn.size, t)); caps.append(-wint[yn])
    y = np.arange(N, dtype=np.int64)
    for j in range(m):
        src = y[((y >> j) & 1) == 0]
        rows.append(src); cols.append(src | (1 << j)); caps.append(np.full(src.size, INF))
    r = np.concatenate(rows); c = np.concatenate(cols); cap = np.concatenate(caps).astype(np.int32)
    g = csr_matrix((cap, (r, c)), shape=(N + 2, N + 2))
    res = maximum_flow(g, s, t, method="dinic")
    flow = res.flow
    resid = (g - flow).tocsr()
    resid.data = np.maximum(resid.data, 0)
    resid.eliminate_zeros()
    # reverse edges with positive flow are residual too
    fT = flow.transpose().tocsr()
    fT.data = np.maximum(fT.data, 0)
    R = (resid + fT).tocsr()
    R.eliminate_zeros()
    seen = np.zeros(N + 2, dtype=bool)
    stack = [s]
    seen[s] = True
    indptr, indices = R.indptr, R.indices
    while stack:
        u = stack.pop()
        for v in indices[indptr[u]:indptr[u + 1]]:
            if not seen[v]:
                seen[v] = True
                stack.append(v)
    U = seen[:N]
    val = total_pos - res.flow_value
    assert int(wint[U].sum()) == val, (int(wint[U].sum()), val)
    return val, U


def is_upset(U, m):
    y = np.arange(1 << m, dtype=np.int64)
    for j in range(m):
        lo = y[((y >> j) & 1) == 0]
        if np.any(U[lo] & ~U[lo | (1 << j)]):
            return False
    return True


def sup_lhs(G, m):
    N = 1 << m
    w = G - G.mean()
    scale = (2 ** 30) / (np.abs(w).sum() + 1e-300)
    wi = np.round(w * scale).astype(np.int64)
    v1, U1 = max_closure(wi, m)
    v2, U2 = max_closure(-wi, m)
    assert is_upset(U1, m) and is_upset(U2, m)
    e1 = float((G[U1] - G.mean()).sum()) / N        # exact E[(G-EG)1_U] for the found up-sets
    e2 = float((G.mean() - G[U2]).sum()) / N
    return (e1, U1) if e1 >= e2 else (e2, U2)


def min_rhs(G, m, pcs):
    hat = fwht(G) / (1 << m)
    W = np.bincount(pcs, weights=hat ** 2, minlength=m + 1)
    EG = hat[0]
    best = (1e300, None)
    for d in np.concatenate([np.linspace(1e-4, 0.05, 200), np.linspace(0.05, 0.999, 800)]):
        V = (W[1:] * (1 - d) ** np.arange(1, m + 1)).sum()
        r = 0.5 * EG * math.sqrt((1 + d * d) ** m - 1) + 0.5 * math.sqrt(max(V, 0.0))
        if r < best[0]:
            best = (r, d)
    return best


def lambda_odd(n):
    X = 1 << n
    s = np.ones(X, dtype=bool)
    s[:2] = False
    for p in range(2, int(X ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = False
    lam = np.zeros(X)
    ps = np.nonzero(s)[0]
    lam[ps] = np.log(ps)
    for p in ps[ps * ps < X]:
        pk = int(p) ** 2
        while pk < X:
            lam[pk] = math.log(int(p))
            pk *= int(p)
    return lam[1::2]


def main():
    t0 = time.time()
    rng = np.random.default_rng(11)
    print("Prop. A vs exact sup over monotone F (ratio must be <= 1)")
    worst = 0.0
    for m in (6, 8, 10, 12):
        pcs = popcounts(m)
        y = np.arange(1 << m, dtype=np.int64)
        maj = (pcs >= (m + 1) // 2).astype(float)
        Gs = {
            "uniform": rng.integers(0, 21, 1 << m).astype(float),
            "sparse_heavy": np.where(rng.random(1 << m) < 0.1, rng.integers(1, 4 * m, 1 << m), 0).astype(float),
            "pareto": np.floor(rng.pareto(1.1, 1 << m) + 1),
            "lambda_odd(n=m+1)": lambda_odd(m + 1),
            "1+0.9*(2Maj-1)": 1 + 0.9 * (2 * maj - 1),
            "1+0.9*w_{1}": 1 + 0.9 * (1 - 2 * (y & 1)),
            "1+w_[m] (parity)": 1 + (-1.0) ** pcs,
            "point mass": np.where(y == (1 << m) - 1, float(1 << m), 0.0),
        }
        for name, G in Gs.items():
            lhs, U = sup_lhs(G, m)
            rhs, d = min_rhs(G, m, pcs)
            ratio = lhs / rhs if rhs > 0 else 0.0
            worst = max(worst, ratio)
            print(f"  m={m:2d} {name:20s} sup_F LHS={lhs:.5f}  min_delta RHS={rhs:.5f} (delta={d:.4f})  ratio={ratio:.4f}")
    print(f"  max ratio = {worst:.4f}")

    print("Exact worst-case error for the true Lambda: max_f |sum Lambda f - 2^{n+1} mu| / 2^n (monotone f, odd support)")
    for n in range(8, 18):
        m = n - 1
        G = lambda_odd(n)
        lhs, U = sup_lhs(G, m)
        pcs = popcounts(m)
        err = lhs / 2.0                       # 2^m * LHS / 2^n
        mu = U.mean() / 2
        print(f"  n={n:2d}: worst error/2^n = {err:.4f}   (n^-1/2 = {n ** -0.5:.4f}, ratio {err * math.sqrt(n):.3f});"
              f"  maximiser: mu={mu:.4f}, min |y| on support={int(pcs[U].min()) if U.any() else -1}")
    print(f"time {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
