"""Sanity check of Lemma 9 of CONSTRUCTOR-C.md (flat telescoping). NOT part of the proof.

X = D_1 + ... + D_N + Z with coordinates; Z has the coordinates of the vectors zeta_j^t.
Norm: N(x) = max( N0(x), 1/2 max_s N0(P_s x), 1/2 ||z(x)||_1 ), N0 = max of |random functionals|, N0(zeta) <= 1,
P_s x = the part of x in D_1+...+D_s. Then (a), (b), (c) of Lemma 9 hold (checked below by the construction:
N(P_s x) <= 2 N(x); 1/2 sum|a| <= N(sum a zeta) <= sum|a|).
For random (partly zero, partly equal) vectors v_j^t with N(v_j^t) <= 3 eta the basis constant of (g_j^t) is
computed from below by linear programs. Lemma 9 says: it is at most 28.
"""
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(20261222)

def instance(N, J, dims, nf, eta, mode):
    nd = sum(dims); nz = N * J; n = nd + nz
    off = np.cumsum([0] + list(dims))
    F = rng.standard_normal((nf, n))
    if mode == "coherent":            # functionals that see all v and zeta with large values of the same sign
        F[: nf // 2] = np.sign(F[: nf // 2])
    F[:, nd:] /= np.maximum(1.0, np.abs(F[:, nd:]).max(axis=1))[:, None]     # N0(zeta) <= 1
    rows = [F]
    for s in range(1, N + 1):
        G = F.copy(); G[:, off[s]:] = 0.0
        rows.append(0.5 * G)
    L = np.vstack(rows)               # |L x| <= N(x)
    def norm(x):
        return max(np.abs(L @ x).max(), 0.5 * np.abs(x[nd:]).sum())
    V = np.zeros((N, J, n))
    for t in range(N):
        for j in range(J):
            v = np.zeros(n); v[off[t]:off[t + 1]] = rng.standard_normal(dims[t])
            v *= 3 * eta / norm(v)
            V[t, j] = v
        if mode == "coincide" and J > 1:
            V[t, 1] = V[t, 0]
        if mode == "zeros":
            V[t, rng.integers(J)] = 0
    g = np.zeros((N, J, n))
    for t in range(N):
        for j in range(J):
            g[t, j] = V[t, j]
            g[t, j, nd + t * J + j] += eta
            if t > 0:
                g[t, j, nd + (t - 1) * J + j] -= eta
    B = g.reshape(N * J, n).T         # columns in the order: first t, then j
    return L, B, nd, nz, norm

def basis_constant(L, B, nd, nz, norm):
    m = B.shape[1]
    A = L @ B; Zc = B[nd:, :]
    # variables: a (m, free), p (nz, >=0) with |Zc a| <= p, 1/2 sum p <= 1
    A_ub = np.vstack([np.hstack([A, np.zeros((A.shape[0], nz))]), np.hstack([-A, np.zeros((A.shape[0], nz))]),
                      np.hstack([Zc, -np.eye(nz)]), np.hstack([-Zc, -np.eye(nz)]),
                      np.hstack([np.zeros((1, m)), 0.5 * np.ones((1, nz))])])
    b_ub = np.concatenate([np.ones(2 * A.shape[0]), np.zeros(2 * nz), [1.0]])
    bounds = [(None, None)] * m + [(0, None)] * nz
    best = 1.0
    for k in range(1, m):
        cut = np.array([1.0] * k + [0.0] * (m - k))
        objs = [A[i] * cut for i in range(A.shape[0])]
        for c in objs:
            r = linprog(-np.concatenate([c, np.zeros(nz)]), A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
            if r.status == 0: best = max(best, -r.fun)
        for _ in range(6):            # the l_1 part: alternating maximization over the signs
            sg = rng.choice([-1.0, 1.0], nz); old = 0
            for _ in range(8):
                c = 0.5 * (sg @ Zc) * cut
                r = linprog(-np.concatenate([c, np.zeros(nz)]), A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
                val = -r.fun; a = r.x[:m]; sg = np.where((Zc @ (a * cut)) >= 0, 1.0, -1.0)
                if val <= old + 1e-9: break
                old = val
            best = max(best, old)
    return best

worst = 0
for mode in ["random", "coherent", "coincide", "zeros"]:
    for (N, J, dims) in [(2, 2, (1, 1)), (3, 2, (1, 2, 1)), (4, 2, (1, 1, 1, 1)), (3, 3, (2, 1, 1))]:
        for eta in [1.0, 0.25, 0.03]:
            L, B, nd, nz, norm = instance(N, J, dims, 14, eta, mode)
            c = basis_constant(L, B, nd, nz, norm); worst = max(worst, c)
            print(f"{mode:9s} N={N} J={J} dims={dims} eta={eta:5.2f}  basis constant >= {c:6.3f}  (bound 28)", flush=True)
print("largest value found:", round(worst, 3))
assert worst <= 28
