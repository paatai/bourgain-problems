"""Audit check of Lemmas 1, 2, 3, 4 of CONSTRUCTOR.md on discretized tori in d = 1 and d = 2.

Written independently of lemma_check.py.  Finite differences on a periodic grid; H = -Laplace_h + V, V piecewise constant random,
|V| <= K.  Cells, Lam, h', a, theta, CC, Ht exactly as in Section 4.
(L1) smallest eigenvalue of  sym(theta^2 Ht) - (Lam-K-1) theta^2 + e^{-2am}   (claim: >= 0 up to the discretization error)
(L3) norm of theta^2 on ran 1_{<=E0}(Ht), divided by e^{-2am}/2               (claim: <= 1)
(L2) for the best (worst) phi with P_c phi = 0 on CC:  sup of ||theta phi||^2 - e^{-2am}||phi||^2 - ||(H-E)phi||^2/4  (claim: <= 0)
(L4) N_{H'}(E + C_1 e^{-am}) >= N_H(E) - #CC for all E <= E0, with the explicit constant that the proof gives,
     C_1 = 2 sqrt2 (max(K,E0)+Lam) + 4 + 4 max(K,E0),
     for changes V' - V on KK of size up to 1e6 (both signs: V' >= -K is kept).
     Also printed: the true number  j(eps) = max_{E<=E0} [ N_H(E) - N_{H'}(E+eps) ]  for several eps.
"""
import numpy as np, sys, time
from scipy.linalg import eigh, eigvalsh, null_space
rng = np.random.default_rng(20261222)
pi = np.pi

def torus_dist(coord, lo, hi, M):
    """distance (one coordinate) on the circle of length M to the arc [lo,hi]"""
    t = (coord - lo) % M
    w = hi - lo
    return np.where(t <= w, 0.0, np.minimum(t - w, M - t))

def setup(d, M, K, E0, pts, boxes, m, vcell=0.5):
    Lam = max(pi**2, E0 + K + 3); h = pi / np.sqrt(Lam); a = (2 + 16 * pi**2 * d) ** -0.5
    nc = int(np.ceil(M / h)); n1 = nc * pts; dx = M / n1
    x1 = (np.arange(n1) + 0.5) * dx
    D = np.zeros((n1, n1)); i = np.arange(n1)
    D[i, i] = 2 / dx**2; D[i, (i + 1) % n1] = -1 / dx**2; D[i, (i - 1) % n1] = -1 / dx**2
    P1 = np.kron(np.eye(nc), np.ones((pts, pts)) / pts)
    if d == 1:
        lap = D; X = x1[:, None]; cell = i // pts
    else:
        I = np.eye(n1); lap = np.kron(D, I) + np.kron(I, D)
        X = np.array(np.meshgrid(x1, x1, indexing="ij")).reshape(2, -1).T
        c1 = i // pts; cell = (c1[:, None] * nc + c1[None, :]).ravel()
    # random potential, constant on cubes of side about vcell
    nv = int(np.ceil(M / vcell)); vals = rng.uniform(-K, K, size=(nv,) * d)
    idx = tuple(np.minimum((X[:, k] / M * nv).astype(int), nv - 1) for k in range(d))
    V = vals[idx]
    # maximum norm distance to the union of boxes [lo,hi]^d
    rho = np.full(len(X), np.inf)
    for b in boxes:
        rho = np.minimum(rho, np.max([torus_dist(X[:, k], b[k][0], b[k][1], M) for k in range(d)], axis=0))
    theta = np.maximum(0, np.exp(-a * rho) - np.exp(-a * m))
    ncell = cell.max() + 1
    incc = np.zeros(ncell, bool); incc[cell[rho < m]] = True
    return dict(d=d, Lam=Lam, h=h, a=a, H=lap + np.diag(V), V=V, rho=rho, theta=theta, cell=cell, incc=incc, pts=pts, X=X)

def run(d, M, K, E0, pts, boxes, m, jumps, do_l2=True):
    t0 = time.time()
    S = setup(d, M, K, E0, pts, boxes, m)
    H, V, th, a, Lam = S["H"], S["V"], S["theta"], S["a"], S["Lam"]; n = len(V)
    Z = np.zeros((n, S["incc"].sum())); cc = np.flatnonzero(S["incc"])
    for q, c in enumerate(cc):
        w = S["cell"] == c; Z[w, q] = 1 / np.sqrt(w.sum())
    Ht = H + Lam * Z @ Z.T
    em = np.exp(-a * m)
    T2 = th**2
    A = T2[:, None] * Ht; A = (A + A.T) / 2; A[np.diag_indices(n)] += em**2 - (Lam - K - 1) * T2
    l1 = eigvalsh(A, subset_by_index=[0, 0])[0]
    w, U = eigh(Ht, subset_by_value=[-np.inf, E0])
    l3 = eigvalsh((U.T * T2) @ U)[-1] / (em**2 / 2) if len(w) else float("nan")
    l2 = float("nan")
    if do_l2:
        # orthogonal complement of the cell functions, cell by cell
        N = null_space(Z.T); l2 = -np.inf
        for E in (E0, E0 - 0.7, 0.3):
            B = (N.T * T2) @ N - em**2 * np.eye(N.shape[1]) - (N.T @ (H - E * np.eye(n))) @ ((H - E * np.eye(n)) @ N) / 4
            l2 = max(l2, eigvalsh((B + B.T) / 2)[-1])
    lam = eigvalsh(H, subset_by_value=[-np.inf, E0 + 3])
    C1 = 2 * np.sqrt(2) * (max(K, E0) + Lam) + 4 + 4 * max(K, E0)
    print(f"d={d} M={M} K={K} E0={E0} grid={n} cells={S['incc'].size} m={m} |KK|={np.sum(S['rho']==0)/n*M**d:.2f} #CC={len(cc)} N_H(E0)={np.sum(lam<=E0)} dim ran1(Ht)={len(w)}")
    print(f"   (L1) min eig = {l1:+.3e}   (L2) max = {l2:+.3e}   (L3) ratio = {l3:.3e}   C1 e^(-am) = {C1*em:.3g}")
    on = S["rho"] == 0
    for name, newV in jumps.items():
        Vp = V.copy(); Vp[on] = newV if np.isscalar(newV) else rng.uniform(newV[0], newV[1], on.sum())
        Hp = H + np.diag(Vp - V)
        mu = eigvalsh(Hp, subset_by_value=[-np.inf, E0 + 3 + 2 * C1 * em]) if C1 * em < 50 else eigvalsh(Hp)
        L = lam[lam <= E0]
        def j(eps):   # max over E<=E0 of N_H(E)-N_H'(E+eps); the maximum is attained at eigenvalues of H
            return int(max(np.arange(1, len(L) + 1) - np.searchsorted(mu, L + eps, side="right"), default=0))
        ok = j(C1 * em) <= len(cc)
        print(f"   (L4) V' on KK = {str(newV):>12}: claim j(C1 e^-am) = {j(C1*em)} <= #CC = {len(cc)}: {ok};  true j(eps), eps=1e-1..1e-8: {[j(10.0**-k) for k in range(1,9)]}")
        assert ok
    print(f"   time {time.time()-t0:.1f}s"); sys.stdout.flush()

J = {"wall": 1e6, "big": 50.0, "well": None}
def jumps(K): return {"wall": 1e6, "high": 50.0, "low": -K, "random": (-K, 1e4)}
if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "1d"
    if part == "1d":
        run(1, 60, 1.0, 2.0, 10, [[(20.0, 23.0)]], 10, jumps(1.0))
        run(1, 120, 2.0, 4.0, 10, [[(20.0, 23.0)], [(70.3, 71.0)]], 20, jumps(2.0))
        run(1, 200, 0.5, 1.0, 10, [[(50.0, 50.4)]], 70, jumps(0.5), do_l2=False)
        run(1, 320, 1.0, 1.5, 8, [[(50.0, 58.0)]], 120, jumps(1.0), do_l2=False)
        run(1, 30, 1.0, 2.0, 12, [[(0.0, 29.0)]], 25, jumps(1.0))      # KK almost everything, m > M/2
    else:
        run(2, 8, 1.0, 2.0, 5, [[(3.0, 4.0), (3.0, 4.0)]], 2, jumps(1.0), do_l2=True)
        run(2, 12, 1.0, 2.0, 4, [[(3.0, 4.0), (3.0, 4.0)]], 2.5, jumps(1.0), do_l2=False)
        run(2, 14, 0.5, 1.5, 4, [[(3.0, 5.0), (3.0, 4.0)], [(10.0, 10.5), (9.0, 9.5)]], 1.5, jumps(0.5), do_l2=False)
        run(2, 6, 1.0, 2.0, 6, [[(0.0, 5.0), (0.0, 5.0)]], 5, jumps(1.0), do_l2=True)
