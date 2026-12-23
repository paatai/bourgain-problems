"""Lemma 4(i) in a finite section.  H_u A = hA - Ah + u Pi A on N x N matrices.
In a finite section B has the kernel {constants} and H_u 1 = u 1.  The proof of Lemma 4 then says:
   dim ker(H_u - u) = 1 + dim ker(G_K - u),   G_K = P_K G_Q on K = ker B^*.
Test this equality for u in spec(G_K) and for other u, with V quasi-periodic / random, and W = f(n-m)."""
import numpy as np
rng = np.random.default_rng(1)
def ops(h, W):
    N = h.shape[0]; I = np.eye(N)
    G = np.kron(h, I) - np.kron(I, h) + np.diag(W.ravel())     # A -> hA - Ah + W o A, row-major vec
    diag = np.array([i * N + i for i in range(N)]); off = np.setdiff1d(np.arange(N * N), diag)
    return G, diag, off
def run(name, V, W, N):
    h = np.diag(V) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
    G, dg, of = ops(h, W)
    assert np.abs(G[np.ix_(dg, dg)]).max() == 0                 # Pi G Pi = 0
    B = G[np.ix_(of, dg)]; GQ = G[np.ix_(of, of)]
    U, s, _ = np.linalg.svd(B, full_matrices=True)
    r = int((s > 1e-10).sum()); assert r == N - 1
    K = U[:, r:]; ev = np.linalg.eigvalsh(K.T @ GQ @ K)
    s_ = np.linalg.eigvalsh(GQ)
    ok1 = ok2 = 0; n1 = n2 = 0; worst = 0
    def mult(u):
        H = G.copy(); H[dg, dg] += u
        e = np.linalg.eigvalsh(H); return int((np.abs(e - u) < 1e-9).sum())
    vals = np.unique(np.round(ev, 9))
    pick = rng.choice(vals, size=min(25, vals.size), replace=False)
    for u in pick:
        u0 = ev[np.argmin(abs(ev - u))]; dim = int((np.abs(ev - u0) < 1e-9).sum())
        n1 += 1; ok1 += mult(u0) == 1 + dim
    for u in rng.uniform(-8, 8, 25):
        n2 += 1; ok2 += mult(u) == 1
    print(f"{name:34s} N={N} dim K={K.shape[1]} spec(G_K) in [{ev[0]:+.3f},{ev[-1]:+.3f}] subset [s-,s+]=[{s_[0]:+.3f},{s_[-1]:+.3f}]"
          f"  u in spec(G_K): {ok1}/{n1} ok;  other u: {ok2}/{n2} ok")
N = 11; n = np.arange(N); om = (5 ** .5 - 1) / 2
Z = np.zeros((N, N))
f = lambda r: np.where(r == 0, 0, 1.7 / (1 + abs(r)))
W = f(n[:, None] - n[None, :])
run("lam=2.5 cos, W=0", 2.5 * np.cos(2 * np.pi * (n * om + .137)), Z, N)
run("lam=0.7 cos, W=0", 0.7 * np.cos(2 * np.pi * (n * om + .4)), Z, N)
run("random V in [-3,3], W=0", rng.uniform(-3, 3, N), Z, N)
run("lam=2.5 cos, W=f(n-m)", 2.5 * np.cos(2 * np.pi * (n * om + .137)), W, N)
run("random V, random symmetric W", rng.uniform(-3, 3, N), (lambda X: (X + X.T) * (1 - np.eye(N)))(rng.uniform(-1, 1, (N, N))), N)
