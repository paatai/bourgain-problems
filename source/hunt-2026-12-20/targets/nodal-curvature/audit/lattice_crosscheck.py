"""Audit (AI-generated): the lattice examples of local_examples.py (part lattice, A = 1, beta = 0.3) measured with the constructor's marching-squares code."""
import sys
import numpy as np
sys.path.insert(0, "rerun")
from localtest import Func, measure

for n in (25, 50, 100, 200):
    d = 1 / np.sqrt(n); g = np.arange(-60, 61) * d
    b = (g[None, :] + 0.37 * d + 1j * (g[:, None] + 0.21 * d)).ravel(); b = b[np.abs(b) < 0.55]
    e = np.exp(0.3j)

    def P(z, n=n, b=b):
        u = e * np.exp(-1j * n * z)
        for x in b:
            u = u * (z - x)
        return u

    def dP(z, n=n, b=b):
        s = np.full(z.shape, -1j * n, complex)
        for x in b:
            s = s + 1 / (z - x)
        return P(z) * s

    measure(f"lattice n={n}, {np.sum(np.abs(b) < .5)} zeros", Func(P, dP), n=1500)
