"""Common tools for the numerical tests of the paper P412 (own code of the auditor).

The operator is taken in the ORIGINAL form (1.1) of the paper,
    H = Delta + lam*(v(n1*om+th1)+v(n2*om+th2)) + u*1_{n1=n2},   v = cos(2 pi .),
restricted to the strip |n1-n2| <= L, n1 in [-N,N] (Dirichlet cut).
"""
import numpy as np, scipy.sparse as sp
from scipy.special import jv

GOLD = (np.sqrt(5.0) - 1) / 2

def strip(N, L, lam, om, th1, th2, u, V=None):
    """sparse real symmetric matrix, list of sites (n1,n2)."""
    n1 = np.repeat(np.arange(-N, N + 1), 2 * L + 1)
    r = np.tile(np.arange(-L, L + 1), 2 * N + 1)
    n2 = n1 + r
    idx = lambda a, b: (a + N) * (2 * L + 1) + (b - a + L)
    dim = n1.size
    if V is None:
        pot = lam * (np.cos(2 * np.pi * (n1 * om + th1)) + np.cos(2 * np.pi * (n2 * om + th2)))
    else:                      # opposite potentials V(n1) - V(n2) from a function on Z
        pot = V(n1) - V(n2)
    pot = pot + u * (r == 0)
    rows, cols = [np.arange(dim)], [np.arange(dim)]
    vals = [pot]
    for d1, d2 in ((1, 0), (0, 1)):
        a, b = n1 + d1, n2 + d2
        ok = (np.abs(b - a) <= L) & (a <= N)
        i = np.nonzero(ok)[0]; j = idx(a[ok], b[ok])
        rows += [i, j]; cols += [j, i]; vals += [np.ones(i.size)] * 2
    H = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(dim, dim))
    return H, n1, n2, idx

class Cheb:
    """exp(-i t H) psi by Chebyshev expansion."""
    def __init__(self, H):
        d = H.diagonal()
        R = np.asarray(abs(H - sp.diags(d)).sum(axis=1)).ravel()
        lo, hi = (d - R).min(), (d + R).max()
        self.a, self.b = (lo + hi) / 2, (hi - lo) / 2 * 1.0001
        self.H = ((H - self.a * sp.identity(H.shape[0])) / self.b).tocsr()
    def step(self, psi, t):
        z = self.b * t
        K = int(z + 12 * z ** (1 / 3) + 25)
        c = 2 * (-1j) ** np.arange(K) * jv(np.arange(K), z); c[0] /= 2
        p0, p1 = psi, self.H @ psi
        out = c[0] * p0 + c[1] * p1
        for k in range(2, K):
            p0, p1 = p1, 2 * (self.H @ p1) - p0
            out += c[k] * p1
        return np.exp(-1j * self.a * t) * out
