"""How many eigenvalues does a huge local change of the potential really move by more than eps in d = 2?  (Lemma 4 says: at most C (side of KK + log 1/eps)^2.)

2D torus of side M, finite differences.  Three backgrounds V: 0 (degenerate eigenvalues), random, and a deep circular valley around KK
(many states with angular momentum, exponentially small on KK: the case that needs the log(1/eps) in Lemma 4).
j(eps) = max_{E <= E0} [ N_H(E) - N_{H'}(E+eps) ],  H' = H + 10^4 on KK.
"""
import numpy as np, time
from scipy.linalg import eigh, eigvalsh
rng = np.random.default_rng(3)
def lap(n, dx):
    D = np.zeros((n, n)); i = np.arange(n)
    D[i, i] = 2 / dx**2; D[i, (i + 1) % n] = -1 / dx**2; D[i, (i - 1) % n] = -1 / dx**2
    I = np.eye(n); return np.kron(D, I) + np.kron(I, D)
def go(M, n, E0, name, rad):
    dx = M / n; x = (np.arange(n) + 0.5) * dx - M / 2
    X, Y = np.meshgrid(x, x, indexing="ij"); R = np.hypot(X, Y).ravel()
    if name == "zero": V = np.zeros(n * n)
    elif name == "random": V = rng.uniform(-1, 1, n * n)
    else: V = np.where((R > 2.5) & (R < 4.5), 0.0, 40.0)
    H = lap(n, dx) + np.diag(V)
    w = eigvalsh(H); on = R <= rad
    w2 = eigvalsh(H + np.diag(1e4 * on))
    L = w[w <= E0]
    j = [int(max(np.arange(1, len(L) + 1) - np.searchsorted(w2, L + eps, side="right"))) for eps in 10.0 ** -np.arange(0, 11)]
    print(f"M={M} grid={n}x{n} V={name:7s} KK=disc of radius {rad}: N_H(E0={E0})={len(L):4d}   j(eps), eps=1..1e-10: {j}")
t = time.time()
for name, E0 in (("zero", 20.0), ("random", 20.0), ("valley", 30.0)):
    for rad in (0.4, 1.5):
        go(12.0, 48, E0, name, rad)
print(f"time {time.time()-t:.0f}s")
