"""Sanity check of the estimate in CHANGES-C.md, Section 7 (basis constant 3+eps). NOT part of the proof.

Space Y + D_1 + ... + D_N + Z, Z = l_1^{N*J} with unit vectors zeta_{sigma,t}.
Norm: ||x|| = max( max_{0<=s<=N} p(P_s x), ||z - L(y+w)||_1 ),  p(v) = max(p0(v), ||L v||_1),
P_s = projection onto Y+D_1+...+D_s, L : Y+D -> Z linear, p0 a polyhedral norm.
Then all initial projections (also the one that kills only Z) have norm 1 and ||z|| = ||z||_1 on Z, i.e.
(7.1) and (2.2) hold with constant 1. The proof gives in this situation: the partial sums of
g_sigma^t = h_sigma^t + (eta/e)(zeta_{sigma,t} - zeta_{sigma,t-1}),  ||h_sigma^t|| <= 3 eta,
taken together with the full earlier part y, satisfy ||x'|| <= (3 + 6 e) ||x||.
Lower bounds for the best constant are computed by linear programs.
"""
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(7)

def build(N, J, dy, dims, eta, e, mode):
    nd = dy + sum(dims); nz = N * J; n = nd + nz
    off = dy + np.cumsum([0] + list(dims))
    zi = lambda t, j: t * J + j
    L = np.zeros((nz, nd))
    if mode == "random":
        L = rng.standard_normal((nz, nd)); L /= np.abs(L).sum(axis=0).max()
    P0 = rng.standard_normal((8, nd)); P0 /= np.abs(P0).max()
    H = np.zeros((N, J, nd))
    for t in range(N):
        for j in range(J):
            H[t, j, off[t]:off[t + 1]] = rng.standard_normal(dims[t])
    if mode == "worst":                       # J = 1, all dims 1: L(y) = -zeta_1, L(h^t) = 3 eta (zeta_1 + mean)/2
        assert J == 1 and dy == 1 and set(dims) == {1}
        P0 *= 1e-6
        L[0, 0] = -1.0
        for t in range(N):
            H[t, 0] = 0; H[t, 0, off[t]] = 1.0
            L[:, off[t]] = 1.5 * eta / N; L[0, off[t]] += 1.5 * eta
    cuts = [dy] + [off[s] for s in range(1, N + 1)]
    def p(v): return max(np.abs(P0 @ v).max(), np.abs(L @ v).sum())
    for t in range(N):
        for j in range(J):
            H[t, j] *= 3 * eta / max(p(H[t, j]), 1e-300) if mode == "random" else 1.0
            assert p(H[t, j]) <= 3 * eta * (1 + 1e-9)
    G = np.zeros((n, dy + N * J))
    G[:dy, :dy] = np.eye(dy)
    for t in range(N):
        for j in range(J):
            c = dy + zi(t, j)
            G[:nd, c] = H[t, j]; G[nd + zi(t, j), c] += eta / e
            if t > 0: G[nd + zi(t - 1, j), c] -= eta / e
    lin = []; l1 = []                          # blocks: |lin a| <= 1, ||l1 a||_1 <= 1
    for c in cuts:
        Q = np.zeros((nd, nd)); Q[:c, :c] = np.eye(c)
        lin.append(P0 @ Q @ G[:nd]); l1.append(L @ Q @ G[:nd])
    l1.append(G[nd:] - L @ G[:nd])
    return np.vstack(lin), l1, dy

def constant(lin, l1, dy, cutlist=None, tries=4):
    m = lin.shape[1]; nz = l1[0].shape[0]; K = len(l1); nv = m + K * nz
    A = [np.hstack([lin, np.zeros((lin.shape[0], K * nz))]), np.hstack([-lin, np.zeros((lin.shape[0], K * nz))])]
    b = [np.ones(2 * lin.shape[0])]
    for k, M in enumerate(l1):
        S = np.zeros((nz, K * nz)); S[:, k * nz:(k + 1) * nz] = -np.eye(nz)
        A += [np.hstack([M, S]), np.hstack([-M, S])]; b += [np.zeros(2 * nz)]
        r = np.zeros((1, nv)); r[0, m + k * nz:m + (k + 1) * nz] = 1; A.append(r); b.append(np.ones(1))
    A = np.vstack(A); b = np.concatenate(b); bounds = [(None, None)] * m + [(0, None)] * (K * nz)
    best = 1.0
    for k in (cutlist or range(dy + 1, m)):
        cut = np.array([1.0] * k + [0.0] * (m - k))
        for M in l1:
            for _ in range(tries):
                sg = rng.choice([-1.0, 1.0], nz); old = 0
                for _ in range(10):
                    r = linprog(-np.concatenate([(sg @ M) * cut, np.zeros(K * nz)]), A_ub=A, b_ub=b, bounds=bounds, method="highs")
                    if r.status != 0: break
                    val = -r.fun; sg = np.where(M @ (r.x[:m] * cut) >= 0, 1.0, -1.0)
                    if val <= old + 1e-9: break
                    old = val
                best = max(best, old)
    return best

for (N, J, dy, dims) in [(3, 2, 1, (1, 2, 1)), (4, 2, 2, (1, 1, 1, 1))]:
    for eta in [0.5, 0.05]:
        for e in [0.1, 0.02]:
            c = constant(*build(N, J, dy, dims, eta, e, "random")); bd = 3 + 6 * e
            print(f"random N={N} J={J} eta={eta} e={e}: constant >= {c:.4f}   bound {bd:.2f}", flush=True); assert c <= bd + 1e-6
for (N, eta, e) in [(10, 0.1, 0.1), (20, 0.1, 0.1), (30, 0.05, 0.05)]:
    c = constant(*build(N, 1, 1, (1,) * N, eta, e, "worst"), cutlist=[2, 3], tries=3); bd = 3 + 6 * e
    print(f"worst  N={N} eta={eta} e={e}: constant >= {c:.4f}   bound {bd:.2f}", flush=True); assert c <= bd + 1e-6
