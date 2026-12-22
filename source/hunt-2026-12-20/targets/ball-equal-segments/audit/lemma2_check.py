"""Usage: lemma2_check.py [name of one cell] [number of clusters] [solver].  Without arguments: all cells, 200/600/1500/2500.
Numerical look at Bourgain-Lindenstrauss, Lemma 2, for n = 3: is the uniform measure of a cell a convex combination
of L-point clusters with the exact barycentre?  Cell [phi0-u,phi0+u] x [z0-w,z0+w]; draw m random clusters, and find
by an LP the weights minimising  sup_g |sum_i lam_i int g dsigma_i - mean of g over the cell|  over test functions
g = |<x,.>| for 300 planes x crossing the cell and all monomials of degree <= 6 in the cell coordinates.
The printed error (in units of the cell size) is the true residual of the LP solution.  It is 0 up to rounding as soon as the
mean of the cell lies in the convex hull of the m clusters, as tested on these 328 functions."""
import sys
import numpy as np
from scipy.optimize import linprog
from partition_s2 import partition, cluster, point
rng = np.random.default_rng(3)
only = sys.argv[1] if len(sys.argv) > 1 else None
sizes = (int(sys.argv[2]),) if len(sys.argv) > 2 else (200, 600, 1500, 2500)
solver = sys.argv[3] if len(sys.argv) > 3 else 'highs-ipm'


def tests(cell, X):
    phi0, u, z0, w = cell
    side = np.sqrt(u * w)

    def f(phi, z):
        Y = point(phi, z)
        a = (phi - phi0) / u
        b = (z - z0) / w
        out = [np.abs(Y @ X.T) / side]
        out.append(np.stack([a ** i * b ** j for i in range(7) for j in range(7 - i)], -1))
        return np.concatenate(out, -1)
    return f


M = 1024
phi0, u, z0, w, good = partition(M)
idx = np.flatnonzero(good)
up = idx[z0[idx] > 0]
for name, p in (('equator', up[0]), ('middle', up[len(up) // 2]), ('last ring before the cap', up[-1])):
    if only and only != name:
        continue
    cell = (phi0[p], u[p], z0[p], w[p])
    a, b = rng.uniform(-1, 1, (2, 300)), rng.uniform(-1, 1, (2, 300))
    A1, A2 = point(cell[0] + cell[1] * a[0], cell[2] + cell[3] * b[0]), point(cell[0] + cell[1] * a[1], cell[2] + cell[3] * b[1])
    X = np.cross(A1, A2)
    X /= np.linalg.norm(X, axis=1, keepdims=True)
    f = tests(cell, X)
    g, gw = np.polynomial.legendre.leggauss(60)
    # the kinks of |<x,.>| make product Gauss only accurate to ~1e-4, so use a fine midpoint rule
    n = 700
    t = (2 * np.arange(n) + 1) / n - 1
    mean = np.zeros(300 + 28)
    for s in t:
        mean += f(cell[0] + cell[1] * t, np.full(n, cell[2] + cell[3] * s)).mean(0)
    mean /= n
    # exact means of the monomials; the midpoint rule is off by 1/(3 n^2) = 7e-7, and the exact barycentres would see that
    mean[300:] = [(0 if i % 2 or j % 2 else 1 / ((i + 1) * (j + 1))) for i in range(7) for j in range(7 - i)]
    for L in (8,):
        for m in sizes:
            V = []
            for _ in range(m):
                Y = cluster(cell, L, rng)
                z = Y[:, 2]
                ph = np.arctan2(Y[:, 1], Y[:, 0])
                ph = cell[0] + (ph - cell[0] + np.pi) % (2 * np.pi) - np.pi
                V.append(f(ph, z).mean(0))
            V = np.array(V).T - mean[:, None]                  # tests x clusters
            k = V.shape[0]
            c = np.zeros(m + 1); c[-1] = 1
            G = np.vstack([np.hstack([V, -np.ones((k, 1))]), np.hstack([-V, -np.ones((k, 1))])])
            res = linprog(c, A_ub=G, b_ub=np.zeros(2 * k), A_eq=np.hstack([np.ones((1, m)), [[0]]]), b_eq=[1],
                          bounds=[(0, None)] * m + [(0, None)], method=solver)
            lam = np.clip(res.x[:-1], 0, None)
            lam /= lam.sum()                                   # true residual, not the solver's objective
            print(f'{name:26s} L={L:2d} m={m:5d}: max error {np.abs(V @ lam).max():.2e}   (equal weights: {np.abs(V.mean(1)).max():.2e})   '
                  f'[solver objective {res.fun:.2e}, status {res.status}]', flush=True)
