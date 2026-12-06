"""KILLER (NUMERICAL only): is the unperturbed 16-dim space of 10x10 matrices from Yiu's [10,10,16] formula
spanned by its singular elements?  kv5 found exactly 14 independent singular coefficient vectors (exact arithmetic,
80 random integer kernels).  Here: 20000 random real xi, numerical nullspaces of the 10 x 16 matrix [L^(k) xi]_k,
projected onto the orthogonal complement of the span found; if the projection is ~0 for all samples, the singular
set very probably lies in a 14-dim subspace (the space is then NOT generated, like the octonion hyperplane
restrictions for n = 7).
"""
import numpy as np

from kv5_n10_certificate import matrices, N, R

L0 = np.array(matrices(), dtype=float)
rng = np.random.default_rng(1)
basis = []
for _ in range(400):
    xi = rng.standard_normal(N)
    Mx = np.einsum("kij,j->ik", L0, xi)
    _, s, vt = np.linalg.svd(Mx)
    basis.append(vt[N:])
B = np.vstack(basis)
u, s, vt = np.linalg.svd(B)
rank = int((s > 1e-8 * s[0]).sum())
perp = vt[rank:]
worst = 0.0
for _ in range(20000):
    xi = rng.standard_normal(N)
    Mx = np.einsum("kij,j->ik", L0, xi)
    _, sv, vt2 = np.linalg.svd(Mx)
    ns = vt2[N:]
    worst = max(worst, np.abs(ns @ perp.T).max() if perp.size else 0.0)
print(f"numerical span of singular coefficient vectors: {rank}; max |projection onto complement| over 20000 random"
      f" kernels: {worst:.2e}")
