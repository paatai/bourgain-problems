"""AUDIT-C: adversarial search for a violation of Lemma 9 (flat telescoping), independent of the author's script.

Setting.  X = D_1 + ... + D_N + Z as a vector space (coordinates), but the norm is arbitrary subject to (a),(b),(c).
Any norm satisfying (a),(b),(c) is of the form  |x| = max over a set of functionals.  I take
    |x| = max( max_{f in Phi} |f(x)| , 1/2 max_s M(P_s x), 1/2 ||z||_1 ),   M(x) = max_{f in Phi} |f(x)|
with an ARBITRARY finite set Phi for which M(zeta_j^t) <= 1.   P_s = projection onto D_1+...+D_s killing the rest and Z.
Then (a): |P_s x| <= 2|x| for x in D_1+..+D_N  (P_s P_r = P_min),   (b): |P_N x| <= 2|x|,  (c) lower 1/2 l_1, upper by M<=1 and 1/2 l_1.

For fixed data the basis constant of (g_j^t) is computed EXACTLY by linear programming (all functionals of the dual ball are
tried; the l_1 part by enumerating the signs, so the result is exact and not only a lower bound).
Then the data (Phi, v_j^t) are optimised by random hill climbing to make the constant as large as possible.
"""
import itertools, sys, time
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
T0 = time.time(); BUDGET = float(sys.argv[2]) if len(sys.argv) > 2 else 600.

def build(N, J, dims, Phi, V, eta):
    """returns L (rows = functionals f with |x| = max(|Lx|, 1/2||z||_1)), G (columns g_j^t, ordered by t then j)."""
    nd = sum(dims); nz = N*J; off = np.cumsum([0]+list(dims))
    P = Phi.copy()
    s = np.abs(P[:, nd:]).max(axis=1); P[:, nd:] /= np.maximum(1., s)[:, None]   # M(zeta) <= 1
    rows = [P]
    for k in range(1, N+1):
        Q = P.copy(); Q[:, off[k]:] = 0; rows.append(.5*Q)
    L = np.vstack(rows)
    def norm(x): return max(np.abs(L@x).max(), .5*np.abs(x[nd:]).sum())
    G = np.zeros((nd+nz, N*J))
    for t in range(N):
        for j in range(J):
            v = np.zeros(nd+nz); v[off[t]:off[t+1]] = V[t][j]
            nv = norm(v)
            if nv > 3*eta: v *= 3*eta/nv
            c = t*J+j
            G[:, c] = v; G[nd+t*J+j, c] += eta
            if t > 0: G[nd+(t-1)*J+j, c] -= eta
    return L, G, nd, nz, norm

def constant(L, G, nd, nz, cuts=None, full=True):
    m = G.shape[1]; A = L@G; Zc = G[nd:]
    Aub = np.vstack([np.hstack([A, np.zeros((len(A), nz))]), np.hstack([-A, np.zeros((len(A), nz))]),
                     np.hstack([Zc, -np.eye(nz)]), np.hstack([-Zc, -np.eye(nz)]),
                     np.hstack([np.zeros((1, m)), .5*np.ones((1, nz))])])
    bub = np.concatenate([np.ones(2*len(A)), np.zeros(2*nz), [1.]])
    bnd = [(None, None)]*m+[(0, None)]*nz
    best = 1.; arg = None
    for k in (cuts or range(1, m)):
        cut = (np.arange(m) < k).astype(float)
        objs = [A[i]*cut for i in range(len(A))]
        # partial sum up to k: z-part has coordinates only in the rows touched; signs enumerated if few, else skipped
        act = np.flatnonzero(np.abs(Zc*cut).max(axis=1) > 0)
        if full and len(act) <= 8:
            for sg in itertools.product([1., -1.], repeat=len(act)-1):
                w = np.zeros(nz); w[act] = (1.,)+sg; objs.append(.5*(w@Zc)*cut)
        for c in objs:
            if not np.any(c): continue
            r = linprog(-np.concatenate([c, np.zeros(nz)]), A_ub=Aub, b_ub=bub, bounds=bnd, method="highs")
            if r.status == 0 and -r.fun > best: best = -r.fun; arg = (k, r.x[:m].copy())
            elif r.status == 3: return np.inf, k
    return best, arg

def climb(N, J, dims, nf, eta, tmax):
    nd = sum(dims); nz = N*J
    Phi = rng.choice([-1., 1.], (nf, nd+nz))*rng.choice([1., 1., .3, 0.], (nf, nd+nz))
    V = [[rng.standard_normal(d) for _ in range(J)] for d in dims]
    def val(Phi, V):
        L, G, a, b, nrm = build(N, J, dims, Phi, V, eta)
        return constant(L, G, a, b)[0]
    cur = val(Phi, V); t0 = time.time(); step = 1.
    while time.time()-t0 < tmax:
        Q = Phi.copy(); W = [[v.copy() for v in r] for r in V]
        u = rng.random()
        if u < .6:
            for _ in range(rng.integers(1, 4)):
                i, j = rng.integers(nf), rng.integers(nd+nz); Q[i, j] = rng.choice([Q[i, j]+step*rng.standard_normal(), -Q[i, j], 0., 1., -1.])
        elif u < .9:
            t = rng.integers(N); j = rng.integers(J); W[t][j] = W[t][j]+step*rng.standard_normal(dims[t])
        elif u < .95:
            t = rng.integers(N); W[t][rng.integers(J)] = W[t][rng.integers(J)].copy()       # coincide
        else:
            t = rng.integers(N); W[t][rng.integers(J)] = np.zeros(dims[t])                  # vanish
        c = val(Q, W)
        if c >= cur: Phi, V, cur = Q, W, c
        step = max(.05, step*.995)
    return cur, Phi, V

if __name__ == "__main__":
    worst = (0,)
    configs = [(1, 2, (1,)), (1, 3, (2,)), (2, 2, (1, 1)), (2, 3, (1, 1)), (3, 2, (1, 1, 1)), (3, 1, (1, 1, 1)), (2, 2, (2, 1)), (4, 1, (1, 1, 1, 1)), (4, 2, (1, 1, 1, 1))]
    per = BUDGET/len(configs)/2
    for (N, J, dims) in configs:
        for eta in (1., .1):
            c, Phi, V = climb(N, J, dims, 5, eta, per)
            print(f"N={N} J={J} dims={dims} eta={eta}: largest exact basis constant found {c:.4f}  (Lemma 9: 28)", flush=True)
            if c > worst[0]: worst = (c, N, J, dims, eta, Phi, V)
    print("worst", worst[0], worst[1:5], "time", round(time.time()-T0))
    assert worst[0] <= 28
