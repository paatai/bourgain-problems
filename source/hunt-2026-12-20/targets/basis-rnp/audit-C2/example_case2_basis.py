#!/usr/bin/env python3
"""Case 2 of CONSTRUCTOR-C in one concrete space, first two groups H_0, H_1 of the basis of X_2.

Space: L_1({-1,1}^10) + l_1^260 (l_1-sum).  Tree of example_L1_branching.py:
    x_o = 1,   children of s:  x_s (1 + (-1)^j rho_{s,i}),  i = 0,1 (copy), j = 1,2, weights 1/2.
Here w_t = 0, d_t = (-1)^j x_s rho_{s,i}, D_s = span(x_s rho_{s,0}, x_s rho_{s,1}), u = empty, k = 0.
The vectors zeta_{sigma,s} are unit vectors of the l_1-part, so (2.2) holds with the constant 1.

(1) exact identities (integers over 4): (3.4), (3.5), (5.1), Q_2 = (Y_2 - Y_0) + R_2, all 64 selections;
(2) lower bounds for the basis constant: for a cut position k maximize ||P_k x|| subject to ||x|| <= 1 by
    linearization of the convex function (a linear program in each step).  Bound of the text: 114 (28 for one group).
"""
import itertools
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, identity, vstack

PTS = np.array(list(itertools.product([-1, 1], repeat=10)), dtype=np.int64)   # 1024 points
S1 = [(i, j) for i in (0, 1) for j in (1, 2)]                                 # lexicographic order
RHO = {("o", 0): PTS[:, 0], ("o", 1): PTS[:, 1]}
for a, s in enumerate(S1):
    RHO[(s, 0)], RHO[(s, 1)] = PTS[:, 2 + 2 * a], PTS[:, 3 + 2 * a]
ONE = np.ones(len(PTS), dtype=np.int64)
X = {"o": ONE}
for s in S1:
    X[s] = ONE + (-1) ** s[1] * RHO[("o", s[0])]
D = {s: (-1) ** s[1] * RHO[("o", s[0])] for s in S1}                          # d_t, t in S_1
D2 = {(s, i, j): (-1) ** j * X[s] * RHO[(s, i)] for s in S1 for i in (0, 1) for j in (1, 2)}

SEL1 = list(itertools.product((1, 2), repeat=2))                              # (j_0, j_1)
SEL2 = [(p, q) for p in SEL1 for q in itertools.product((1, 2), repeat=4)]    # q = (j_00, j_01, j_10, j_11)
NZ = len(SEL1) + len(SEL2) * len(S1)
z0 = {p: a for a, p in enumerate(SEL1)}
z1 = {(sg, s): len(SEL1) + a * len(S1) + b for a, sg in enumerate(SEL2) for b, s in enumerate(S1)}


def e(i, c):
    v = np.zeros(NZ, dtype=np.int64)
    v[i] = c
    return v


# all vectors are stored as 4 * (function part, l_1 part)
G, label = [], []
for p in SEL1:
    h = 2 * (D[(0, p[0])] + D[(1, p[1])])                                     # 4 * 1/2 (d_{s(0)} + d_{s(1)})
    G.append(np.concatenate([h, e(z0[p], 4)]))
    label.append(("n=0", p, "o"))
g1 = {}
for b, s in enumerate(S1):
    for sg in SEL2:
        p, q = sg
        node = {0: (0, p[0]), 1: (1, p[1])}                                   # sigma(v), |v| = 1
        h = np.zeros(len(PTS), dtype=np.int64)
        for v in (0, 1):
            if node[v] == s:
                h = h + D2[(s, 0, q[2 * v])] + D2[(s, 1, q[2 * v + 1])]       # 4 * 1/2 * 1/2 (d + d)
        zz = e(z1[(sg, s)], 2) - (e(z1[(sg, S1[b - 1])], 2) if b else 0)      # 4 * eta (zeta^t - zeta^{t-1})
        g1[(sg, s)] = np.concatenate([h, zz])
        G.append(g1[(sg, s)])
        label.append(("n=1", sg, s))
G = np.array(G)

# (1) exact identities
M = len(PTS)
for sg in SEL2:
    p, q = sg
    s0, s1 = (0, p[0]), (1, p[1])
    Y0 = 4 * X["o"]
    Y1 = 2 * (X[s0] + X[s1])
    Y2 = (X[s0] + D2[(s0, 0, q[0])]) + (X[s0] + D2[(s0, 1, q[1])]) + (X[s1] + D2[(s1, 0, q[2])]) + (X[s1] + D2[(s1, 1, q[3])])
    ht0 = G[SEL1.index(p)]
    ht1 = sum(g1[(sg, s)] for s in S1)
    assert (ht0[:M] == Y1 - Y0).all() and (ht0[M:] == e(z0[p], 4)).all()
    assert (ht1[:M] == Y2 - Y1).all() and (ht1[M:] == e(z1[(sg, S1[-1])], 2)).all()
    Q2 = ht0 + ht1
    assert (Q2[:M] == Y2 - Y0).all() and np.abs(Q2[M:]).sum() == 6            # R_2 = zeta + zeta'/2, norm 3/2
print("identities (3.4), (3.5), (5.1) and Q_2 = Y_2 - Y_0 + R_2: exact for all", len(SEL2), "selections")

# (2) basis constant
A = G.T / 4.0
scale = np.concatenate([np.full(M, 1.0 / M), np.ones(NZ)])
B = (A.T * scale).T                                                          # norm of x = l_1-norm of B a
# points with the same row up to sign can be put together
keys = {}
for r in B[:M]:
    c = r * np.sign(r[np.flatnonzero(r)[0]]) if r.any() else r
    k = tuple(np.round(c, 12))
    keys[k] = keys.get(k, 0) + 1
B = np.vstack([np.array([np.array(k) * m for k, m in keys.items() if any(k)]), B[M:]])
R, n = B.shape
print("basis vectors:", n, " rows of the norm after identification:", R, " rank:", np.linalg.matrix_rank(B))
Bs = csr_matrix(B)
I = identity(R, format="csr")
Aub = vstack([hstack([Bs, -I]), hstack([-Bs, -I]), hstack([csr_matrix((1, n)), csr_matrix(np.ones((1, R)))])], format="csr")
bub = np.concatenate([np.zeros(2 * R), [1.0]])
bnds = [(None, None)] * n + [(0, None)] * R


def norm(a):
    return np.abs(B @ a).sum()


def climb(k, rng, starts, steps):
    best = 0.0
    for q in range(starts):
        a = rng.normal(size=n) * (rng.random(n) < rng.choice([0.02, 0.1, 0.3, 1.0]))
        if q % 3 == 1:                       # random combination of complete sums h~_sigma, disturbed
            a = a * 0.05
            for m in rng.choice(len(SEL2), size=rng.integers(1, 6), replace=False):
                a[[4 + b * 64 + m for b in range(4)]] += rng.normal()
        if q % 3 == 2:                       # rapidly varying coefficients near the cut
            a[max(0, k - 8):k + 8] += 5 * rng.normal(size=len(a[max(0, k - 8):k + 8]))
        val = 0.0
        for _ in range(steps):
            Pa = np.where(np.arange(n) < k, a, 0.0)
            f = np.sign(B @ Pa)
            f[f == 0] = rng.choice([-1, 1], size=(f == 0).sum())
            c = np.concatenate([-np.where(np.arange(n) < k, f @ B, 0.0), np.zeros(R)])
            r = linprog(c, A_ub=Aub, b_ub=bub, bounds=bnds, method="highs")
            a = r.x[:n]
            new = norm(np.where(np.arange(n) < k, a, 0.0)) / norm(a)
            if new <= val + 1e-7:
                break
            val = new
        best = max(best, val)
    return best


rng = np.random.default_rng(20261222)
cuts = [1, 2, 3, 4, 5, 20, 36, 52, 68, 69, 84, 100, 116, 132, 133, 164, 196, 197, 228, 250, 259]
top = 0.0
for k in cuts:
    v = climb(k, rng, 18, 15)
    top = max(top, v)
    print(f"cut after vector {k:3d} {label[k-1]}: ||P_k|| >= {v:.4f}", flush=True)
print(f"largest value: {top:.4f} (bound of the text: 114)")
sys.exit(0)
