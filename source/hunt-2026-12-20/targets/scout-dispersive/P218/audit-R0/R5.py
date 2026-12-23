# Tests for Theorem R5 of AUDIT2.md, written without using audit2/l_oneparam.py.  One core.
# U1  choice of S, L_0, q in Step 3: S = 144 d m r^(d-1), L_0 = r S, q = m(2+2d L_0^(d-1)): S^d/12 >= 2q+1, r <= 4m, L_0 <= C m^(d+1).
# U2  Step 1: number of pairs (I,t) with k.E_I(t) = c, and the integral of sum_I |f_I'| 1{|f_I-c_0|<=eta} dt, against m(n-1)...(n-m+1).
# U3  Step 2: E X_1(X_2-1)...(X_m-m+1) / prod(rho |A_j| n) for nested intervals; eps = 0 is the extreme case ((n-1)...(n-m+1)/n^(m-1)).
# U4  Step 2: P(prod_{j>=2}|E_1-E_j| <= pi for some m-tuple) against n^m pi (log)^(m-2).
# U5  Step 3/4 for m = 2, 3: min over tuples and signs k of max_y |sum k_j psi_j(y)^2| / (|k| prod of gaps): stays above a small power of the gaps.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import math, sys
from itertools import permutations, product
import numpy as np
rng = np.random.default_rng(3)

worst = {}
for d in (1, 2, 3, 4):
    for m in range(1, 401):
        r0 = -(-(m + 1) // 2); r = 2 * r0 + 1; S = 144 * d * m * r ** (d - 1); L0 = r * S; q = m * (2 + 2 * d * L0 ** (d - 1))
        assert S ** d >= 12 * (2 * q + 1) and r <= 4 * m and 2 * r0 - 2 >= m - 1
        worst[d] = max(worst.get(d, 0), L0 / m ** (d + 1))
print('U1: S^d/12 >= 2q+1, r <= 4m for d <= 4, m <= 400; largest L_0/m^(d+1):', {k: round(v) for k, v in worst.items()})

def H(n, V, eps, kind):
    A = np.zeros((n, n))
    if kind == 'path': A += eps * (np.eye(n, k=1) + np.eye(n, k=-1))
    if kind == 'grid':                                              # 2 x n/2
        for i in range(n):
            for j in range(n):
                if (abs(i // 2 - j // 2) + abs(i % 2 - j % 2)) == 1: A[i, j] = eps
    return A + np.diag(V)

mx = {}
for n, m, kind in ((4, 2, 'path'), (5, 2, 'path'), (6, 2, 'grid'), (4, 3, 'path'), (5, 3, 'path'), (6, 3, 'grid'), (5, 4, 'path')):
    deg = m * math.prod(range(n - m + 1, n)); best = 0; bi = 0
    for rep in range(40 if m < 4 else 12):
        V = rng.uniform(-1, 1, n); y = rng.integers(n); eps = rng.choice([0.05, 0.4, 1.0])
        k = [rng.normal(size=m), rng.integers(-2, 3, m).astype(float), np.where(np.arange(m) % 2, -1., 1.), np.ones(m)][rep % 4]
        if not np.any(k): k[0] = 1
        # one-parameter family; t from -T to T by a compactified grid (all solutions, not only |t| <= W)
        s = np.linspace(-1, 1, 6001)[1:-1]; t = 1.5 * s / (1 - s ** 2)
        A = np.repeat(H(n, V, eps, kind)[None], len(t), 0); A[:, y, y] = t
        E, U = np.linalg.eigh(A); I = np.array(list(permutations(range(n), m)))
        f = np.einsum('j,tIj->tI', k, E[:, I])                      # t x number of tuples
        dens = np.einsum('j,tIj->tI', k, (U[:, y, :] ** 2)[:, I])
        for c in list(rng.uniform(f.min() / 3, f.max() / 3, 12)) + list(rng.uniform(-1, 1, 8)):
            cnt = int(np.sum((f[:-1] - c) * (f[1:] - c) < 0)); best = max(best, cnt)
            eta = 0.05
            # integral over t of |f'| 1{|f-c|<=eta} = total variation of the function clipped to [c-eta,c+eta]
            bi = max(bi, float(np.abs(np.diff(np.clip(f, c - eta, c + eta), axis=0)).sum()) / (2 * eta))
        # derivative formula
        i = len(t) // 2 + 7; g = np.diff(E, axis=0)[i] / (t[i + 1] - t[i]); mid = (U[i, y, :] ** 2 + U[i + 1, y, :] ** 2) / 2
        assert np.allclose(g, mid, atol=5e-2)
    print(f'U2: n={n} m={m} {kind}: largest number of pairs (I,t) {best}, largest integral/(2 eta) {bi:.2f}; bound m(n-1)...(n-m+1) = {deg} <= m n^(m-1) = {m * n ** (m - 1)}')
    assert best <= deg and bi <= deg + 1e-6

for eps in (0.0, 0.3, 1.0):
    n = 8; W = 1.; rho = .5; out = []
    V = rng.uniform(-W, W, (150000, n)); A = V[:, :, None] * np.eye(n)[None] + eps * (np.eye(n, k=1) + np.eye(n, k=-1))[None]
    E = np.linalg.eigvalsh(A)
    for a in ((.1, .3, .8), (.3, .3, .3), (.05, .05, 1.)):
        c = rng.uniform(-.3, .3); X = [((E >= c - a_ / 2) & (E <= c + a_ / 2)).sum(1) for a_ in a]; pr = X[0] * (X[1] - 1) * (X[2] - 2)
        assert pr.min() >= 0
        out.append(float(pr.mean() / math.prod(rho * a_ * n for a_ in a)))
    print(f'U3: n=8, m=3, eps={eps}: E X_1(X_2-1)(X_3-2)/prod(rho|A_j|n) = ' + ' '.join(f'{x:.3f}' for x in out) + f'   ((n-1)(n-2)/n^2 = {7 * 6 / 64:.3f})')
    for m in (2, 3):
        gaps = np.sort(np.abs(E[:, :, None] - E[:, None, :]), axis=2)[:, :, 1:m].prod(2).min(1)
        print(f'U4:   m={m}: P(min prod gaps <= pi)/(n^m pi (1+log(1/pi))^(m-2)) for pi = 1e-1..1e-4: ' + ' '.join(f'{(gaps <= x).mean() / (n ** m * x * (1 + math.log(1 / x)) ** (m - 2)):.3f}' for x in (1e-1, 1e-2, 1e-3, 1e-4)))

L = 30; eps = 0.7
res = {2: [], 3: []}
for rep in range(1500):
    V = rng.uniform(-1, 1, L)
    if rep % 3 == 0: V = np.concatenate([V[:L // 2], V[:L // 2][::-1]]) + rng.uniform(-1, 1, L) * 10 ** rng.uniform(-8, -1)   # almost symmetric double wells
    E, U = np.linalg.eigh(H(L, V, eps, 'path')); P = U ** 2
    for m, sg in ((2, [(1, -1)]), (3, [(1, -1, 1), (1, 1, -1), (1, -2, 1)])):
        i0 = np.arange(L - m + 1)
        for s in sg:
            T = sum(s[j] * P[:, i0 + j] for j in range(m)); mxv = np.abs(T).max(0) / max(map(abs, s)); j0 = int(np.argmax(np.abs(s)))
            g = np.ones(len(i0))
            for j in range(m):
                if j != j0: g = g * np.abs(E[i0 + j0] - E[i0 + j])
            res[m] += list(zip(g, mxv))
for m in (2, 3):
    a = np.array(res[m]); q = []
    for lo in range(-9, 0):
        w = (a[:, 0] >= 10. ** lo) & (a[:, 0] < 10. ** (lo + 1))
        if w.sum() > 20: q.append(f'1e{lo}: {(a[w, 1] / a[w, 0]).min():.2f}')
    print(f'U5: d=1, 30 sites, m={m}, neighbouring eigenvalues, also almost symmetric V: min of max_y|sum k_j psi_j^2|/(|k| prod gaps), by the size of the product: ' + ', '.join(q))
