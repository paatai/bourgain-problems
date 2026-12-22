#!/usr/bin/env python3
"""Sanity check of the telescoping lemma (Lemma 5 of the LATER version of CONSTRUCTOR.md, not part of the audited claim).

Model: X = E (+)_infty l_1^{I x q}; E = U_1+...+U_q with the monotone norm max_s ||w_1+...+w_s||_0, where ||.||_0 is a
polyhedral norm on R^m with m < |I|, so that the vectors u_i^t, i in I, are linearly dependent in every U_t.
Then (a), (b), (c) of the lemma hold. The basis constant of (g_i^t) is computed by linear programs
(one for each partial sum and each extreme functional of the dual ball). The lemma claims a bound 22.
One core.
"""
import itertools
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(20261222)


def basis_constant(I, q, m, nf):
    F = np.vstack([np.eye(m), rng.uniform(-1, 1, (nf, m))])          # functionals of ||.||_0
    u = rng.uniform(-1, 1, (q, I, m))
    u /= np.abs(u @ F.T).max(axis=2, keepdims=True)
    u *= rng.uniform(0.2, 2, (q, I, 1))                              # ||u_i^t|| <= 2
    n = I * q
    idx = lambda t, i: t * I + i
    # rows: functionals on E as linear forms in the coefficients b (order: t first, then i)
    E = []
    for s in range(1, q + 1):
        for f in F:
            row = np.zeros(n)
            for t in range(s):
                for i in range(I):
                    row[idx(t, i)] = f @ u[t, i]
            E.append(row)
    E = np.array(E)
    Z = np.zeros((n, n))                                             # coordinates b_i^t - b_i^{t+1} of the l_1 part
    for t in range(q):
        for i in range(I):
            Z[idx(t, i), idx(t, i)] = 1
            if t + 1 < q:
                Z[idx(t, i), idx(t + 1, i)] = -1
    # unit ball of span(g) (without the common factor 1/q): |E b| <= 1, sum |Z b| <= 1, with slack variables s >= |Z b|
    A = np.vstack([np.hstack([E, np.zeros((len(E), n))]), np.hstack([-E, np.zeros((len(E), n))]),
                   np.hstack([Z, -np.eye(n)]), np.hstack([-Z, -np.eye(n)]),
                   np.hstack([np.zeros((1, n)), np.ones((1, n))])])
    b = np.concatenate([np.ones(2 * len(E)), np.zeros(2 * n), [1]])
    bounds = [(None, None)] * n + [(0, None)] * n
    best = 1.0
    signs = list(itertools.product((1, -1), repeat=n - 1))
    for J in range(1, n):
        P = np.diag([1.0] * J + [0.0] * (n - J))
        for row in E:
            r = linprog(-np.concatenate([row @ P, np.zeros(n)]), A_ub=A, b_ub=b, bounds=bounds, method="highs")
            best = max(best, -r.fun)
        ZP = Z @ P
        for s in signs:
            c = np.array((1,) + s) @ ZP
            r = linprog(-np.concatenate([c, np.zeros(n)]), A_ub=A, b_ub=b, bounds=bounds, method="highs")
            best = max(best, -r.fun)
    return best


if __name__ == "__main__":
    for (I, q, m, nf, trials) in [(3, 2, 2, 2, 6), (2, 3, 1, 1, 6), (4, 2, 2, 2, 2), (3, 3, 2, 2, 1)]:
        vals = [basis_constant(I, q, m, nf) for _ in range(trials)]
        print(f"|I|={I} q={q} dim U_t<={m}: largest basis constant found {max(vals):.3f} (bound of the lemma: 22)")
        assert max(vals) <= 22 + 1e-6
