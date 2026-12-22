"""Sanity check of the CLAIM in Step 3:  int c(x)^2 dmu(x) <= C q^2 K^{2-1/d}, q = M^{1-1/d} (S = 1),
c(x) = #{p in J : |<x,y_p>| <= D}, #J = K M, for d = 2 (cells of partition_s2.py) and d = 3 (random points, one per
'cell' of measure 1/M on average).  J = cap, band, random set, thin band piece.  The integral over x is a Monte Carlo
mean over X random directions, stratified by nothing; also printed: max_tau mu{c >= tau q} tau^2 / K^{2-1/d}."""
import numpy as np
from partition_s2 import partition, point
rng = np.random.default_rng(1)


def sphere(n, dim):
    g = rng.standard_normal((n, dim))
    return g / np.linalg.norm(g, axis=1, keepdims=True)


def counts(Y, w, X):
    c = np.zeros(len(X))
    for i in range(0, len(X), 2000):
        c[i:i + 2000] = (np.abs(X[i:i + 2000] @ Y.T) <= w).sum(1)
    return c


for d, Ms in ((2, (1024, 4096, 16384)), (3, (4096, 32768))):
    worst = {}
    for M in Ms:
        D = M ** (-1 / d)
        q = M ** (1 - 1 / d)
        if d == 2:
            phi0, u, z0, w, good = partition(M)
            Y = point(phi0, z0)
        else:
            Y = sphere(M, 4)
        for K in (1.0, 0.1, 0.01, 0.001, 10.0 / M, 1.0 / M):
            k = max(1, int(round(K * M)))
            Kt = k / M
            e = np.zeros(d + 1); e[0] = 1
            sets = {'cap': np.argsort(-Y[:, 0])[:k],
                    'two caps': np.argsort(-np.abs(Y[:, 0]))[:k],
                    'band': np.argsort(np.abs(Y[:, -1]))[:k],
                    'random': rng.permutation(M)[:k]}
            near = np.argsort(np.abs(Y[:, -1]))[:max(k, int(M * D))]      # band of width ~ D, then a piece of it
            sets['band piece'] = near[np.argsort(-Y[near, 0])[:k]]
            row = []
            for name, J in sets.items():
                X = sphere(8000 if K > 0.05 else 40000, d + 1)
                # importance: add directions almost orthogonal to points of J is not needed; plain Monte Carlo
                c = counts(Y[J], D, X)
                I2 = (c ** 2).mean() / (q ** 2 * Kt ** (2 - 1 / d))
                v = np.sort(c[c > 0])[::-1] / q
                tail = (np.arange(1, len(v) + 1) / len(c) * v ** 2).max() / Kt ** (2 - 1 / d) if len(v) else 0
                row.append(f'{name}: {I2:.2f}/{tail:.2f}')
                worst[name] = max(worst.get(name, 0), I2)
            print(f'd={d} M={M:6d} K={Kt:.2e}  ' + '  '.join(row))
    print('worst ratio', {a: round(b, 2) for a, b in worst.items()})
