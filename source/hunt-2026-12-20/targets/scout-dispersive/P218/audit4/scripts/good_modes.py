#!/usr/bin/env python3
"""How restrictive is 'theta_p-good'?  Fraction of sites that are centres of theta_p-good modes, V uniform on [-1,1].
Lower bound for the hopping range in d = 1: a good mode at x forces |eps|((1-th)^(1/2)-3 th^(1/2)) <= 2 W th^(1/2)."""
from math import factorial, sqrt
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng = np.random.default_rng(1)
ths = {p: 1 / (200 * 3**p * factorial(p + 1)) for p in (1, 2, 3)}
print('theta_p:', {p: f'{t:.2e}' for p, t in ths.items()})
print('d=1 upper bound for |eps|/W:', {p: round(2 * sqrt(t) / (sqrt(1 - t) - 3 * sqrt(t)), 4) for p, t in ths.items()})
for eps in (0.0001, 0.001, 0.003, 0.01, 0.02, 0.03, 0.05, 0.1):
    n = 3000
    out = np.zeros(3)
    for _ in range(3):
        E, U = eigh_tridiagonal(rng.uniform(-1, 1, n), np.full(n - 1, eps))
        mx = (U**2).max(axis=0)
        out += [np.mean(mx >= 1 - ths[p]) / 3 for p in (1, 2, 3)]
    print(f'd=1 eps={eps}: fraction of good modes p=1: {out[0]:.4f}  p=2: {out[1]:.4f}  p=3: {out[2]:.4f}')
for eps in (0.0001, 0.001, 0.003, 0.01, 0.02):
    m = 40
    N = m * m
    idx = np.arange(N).reshape(m, m)
    H = np.diag(rng.uniform(-1, 1, N))
    for a, b in ((idx[1:], idx[:-1]), (idx[:, 1:], idx[:, :-1])):
        H[a.ravel(), b.ravel()] = eps
        H[b.ravel(), a.ravel()] = eps
    E, U = np.linalg.eigh(H)
    mx = (U**2).max(axis=0)
    print(f'd=2 eps={eps}: fraction of good modes', ' '.join(f'p={p}: {np.mean(mx >= 1 - ths[p]):.4f}' for p in (1, 2, 3)))
