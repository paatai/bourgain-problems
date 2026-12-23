#!/usr/bin/env python3
"""AUDIT2, check 2: the exact best constant in (a) for small trees, over ALL real coefficient vectors.

F(l) = E_r ||sum_w l_w r_w x_w||_inf depends only on (|l_w|)_w, is convex and homogeneous, so
      gamma* = min { F(l) : l >= 0, sum l_w = 1 }
is a linear program. Its dual maximises min_w E_r[ r_w T_w(r) ] over all maps T: {-1,1}^V -> conv{x(omega)}.
The LP is solved in floating point; both solutions are then rounded to rationals and re-evaluated EXACTLY, which
gives a rigorous interval  lower <= gamma* <= upper.  A coefficient vector violating (a) would give gamma* < 1-D/B^2.
"""
import itertools
from fractions import Fraction as Fr

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

from a1_exact_small import rademacher_average, table


def solve(M, D, B, log):
    V, pos, X, G, S = table(M, D, B)
    n = len(V)
    P = [Fr(int(G[:, i].sum()), X.shape[0]) for i in range(n)]
    pts = np.unique(X, axis=0).astype(np.int64)
    # keep only points that are extreme for some sign pattern: a point dominated coordinatewise in modulus by another
    # point with the same signs is never needed
    keep = []
    aset = {tuple(p) for p in pts}
    for p in pts:
        dominated = False
        for q in pts:
            if (q * p >= p * p).all() and (np.abs(q) >= np.abs(p)).all() and (q != p).any():
                dominated = True
                break
        if not dominated:
            keep.append(p)
    ext = np.array(keep)
    R = np.array([r for r in itertools.product((1, -1), repeat=n) if r[0] == 1], dtype=np.int64)  # r ~ -r
    nr, nx = len(R), len(ext)
    # variables: l_0..l_{n-1}, t_0..t_{nr-1}
    rows, cols, vals = [], [], []
    k = 0
    for a in range(nr):
        A = R[a] * ext  # nx by n
        ii, jj = np.nonzero(A)
        rows.append(ii + k)
        cols.append(jj)
        vals.append(A[ii, jj].astype(float))
        rows.append(np.arange(nx) + k)
        cols.append(np.full(nx, n + a))
        vals.append(np.full(nx, -1.0))
        k += nx
    Aub = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(k, n + nr)).tocsr()
    c = np.concatenate([np.zeros(n), np.full(nr, 1.0 / nr)])
    Aeq = coo_matrix((np.ones(n), (np.zeros(n, dtype=int), np.arange(n))), shape=(1, n + nr)).tocsr()
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(k), A_eq=Aeq, b_eq=[1.0],
                  bounds=[(0, None)] * n + [(None, None)] * nr, method="highs")
    assert res.status == 0, res.message
    # exact upper bound
    den = 10 ** 6
    lam = [int(round(v * den)) for v in res.x[:n]]
    up = rademacher_average(X, lam) / sum(lam)
    # try small denominators for a clean optimum
    best = (up, lam)
    for q in range(1, 200):
        l2 = [int(round(v * q)) for v in res.x[:n]]
        if sum(l2):
            f = rademacher_average(X, l2) / sum(l2)
            if f <= best[0]:
                best = (f, l2)
                break
    # exact lower bound from the dual multipliers
    mu = -res.ineqlin.marginals.reshape(nr, nx) * nr
    mu = np.clip(mu, 0, None)
    corr = [Fr(0)] * n
    for a in range(nr):
        w = [int(round(v * den)) for v in mu[a]]
        tot = sum(w)
        assert tot > 0
        tw = [sum(w[b] * int(ext[b, i]) for b in range(nx) if w[b]) for i in range(n)]
        for i in range(n):
            corr[i] += Fr(int(R[a, i]) * tw[i], tot * nr)
    low = min(corr)
    proved = 1 - Fr(D, B * B)
    log(f"M={M} D={D} B={B} n={n}: {float(low):.6f} <= gamma* <= {float(best[0]):.6f}"
        f"  (upper = {best[0]} at l={best[1]});"
        f" min P(G_w=1) = {min(P)} = {float(min(P)):.4f}; claimed bound 1-D/B^2 = {proved} = {float(proved):.4f};"
        f" claim (a) {'HOLDS' if low >= proved else 'VIOLATED'}")
    assert low <= best[0]
    assert low >= min(P) - Fr(1, 10 ** 5)
    return low, best


def main():
    out = []

    def log(s):
        print(s, flush=True)
        out.append(s)

    log("Exact best Rademacher-Sidon constant gamma* over all real coefficient vectors (LP with rational certificates)")
    for M, D, B in [(1, 2, 2), (1, 4, 2), (1, 6, 2), (1, 6, 3), (1, 8, 3), (2, 2, 2), (3, 1, 2)]:
        solve(M, D, B, log)
    open("a2_lp_constant.out", "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
