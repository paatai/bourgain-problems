"""Remark (general zonoids in R^3): numerical look at the Diophantine input.  alpha = (2^{1/6}, ..., 2^{5/6}); 1 and these
numbers are a basis of the real field Q(2^{1/6}), so alpha is badly approximable: q^{1/5} max_i ||q alpha_i|| >= c > 0.
Second part: with z_j restricted to the directions y_i (the only ones allowed when E < c/N) the best error
E_N = min over l and integers m_i, sum m_i = N, of sup_x |sum (a_i - l m_i) |<x,y_i>||, a = (alpha, 1), is compared with N^{-6/5}."""
import numpy as np
al = 2.0 ** (np.arange(1, 6) / 6)
best = 1
for a in range(1, 2 * 10 ** 7, 10 ** 6):
    q = np.arange(a, a + 10 ** 6, dtype=float)
    f = np.abs(q[:, None] * al - np.round(q[:, None] * al)).max(1) * q ** 0.2
    if f.min() < best:
        best = f.min()
        print(f'q={int(q[f.argmin()]):9d}  q^(1/5) max||q alpha|| = {best:.4f}')
rng = np.random.default_rng(5)
Y = rng.standard_normal((6, 3)); Y /= np.linalg.norm(Y, axis=1, keepdims=True)
X = rng.standard_normal((20000, 3)); X /= np.linalg.norm(X, axis=1, keepdims=True)
F = np.abs(X @ Y.T)
a = np.append(al, 1.0)
for Nmax in (100, 1000, 10000, 100000, 1000000):
    m6 = np.arange(1, int(1.2 * Nmax / a.sum()) + 1)
    best = (9, 0)
    dev = np.abs(m6[:, None] * al - np.round(m6[:, None] * al)).max(1)
    for q in m6[np.argsort(dev / m6)[:200]]:
        m = np.append(np.round(q * al), q)
        if not Nmax / 2 <= m.sum() <= Nmax:
            continue
        for l in np.linspace(0.999, 1.001, 41) / q if q > 50 else np.linspace(0.9, 1.1, 201) / q:
            e = np.abs(F @ (a - l * m)).max()
            best = min(best, (e, m.sum()))
    print(f'N <= {Nmax:8d}: E = {best[0]:.3e} at N = {int(best[1])},  E N^(6/5) = {best[0]*best[1]**1.2:.3f},  E N^(5/4) = {best[0]*best[1]**1.25:.3f}')
