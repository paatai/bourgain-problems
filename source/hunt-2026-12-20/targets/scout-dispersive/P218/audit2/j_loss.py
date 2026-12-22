# Audit 2 of P218 (CONSTRUCTOR2.md): is a loss in the centres necessary in Theorem B (iii), and of which size? Monte Carlo, evidence only. One core.
# d = 1, eps = 0.5, V uniform on [-1,1], path with 600 sites (centres near the origin of a long chain behave as in infinite volume).
# For the eigenvalues with a maximum of |psi| at |x| <= L:   gap(L) = min |E_1-E_2|   and   q(L) = min |E_1+E_2-E_3-E_4| over four distinct eigenvalues.
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng = np.random.default_rng(5); n = 600; eps = 0.5; x = np.arange(n) - n // 2; Ls = [4, 8, 16, 32, 64, 128]; G = {L: [] for L in Ls}; Q = {L: [] for L in Ls}; cent = []
for rep in range(60):
    E, U = eigh_tridiagonal(rng.uniform(-1, 1, n), np.full(n - 1, eps)); P = U ** 2; c = np.abs(x[P.argmax(axis=0)])
    # definition of a centre in the claim: |psi(x)|^2 >= c_1 (1+|x|)^(-2), c_1 = 1/sum_x (1+|x|)^(-2)
    w = 1 / (1 + np.abs(x)) ** 2.0; w /= w.sum(); own = np.where(P >= w[:, None], np.abs(x)[:, None], 10 ** 6).min(axis=0); cent.append(np.max(own / (1 + c)))
    for L in Ls:
        e = np.sort(E[c <= L]); G[L].append(np.min(np.diff(e)))
        i, j = np.triu_indices(len(e), 1); s = e[i] + e[j]; o = np.argsort(s); s, i, j = s[o], i[o], j[o]; best = 9.
        for k in (1, 2, 3):
            ok = (i[k:] != i[:-k]) & (i[k:] != j[:-k]) & (j[k:] != i[:-k]) & (j[k:] != j[:-k]); d = (s[k:] - s[:-k])[ok]; best = min(best, d.min()) if len(d) else best
        Q[L].append(best)
mg = [np.median(G[L]) for L in Ls]; mq = [np.median(Q[L]) for L in Ls]
print('L          ' + ' '.join('%9d' % L for L in Ls)); print('median gap ' + ' '.join('%9.1e' % t for t in mg)); print('median q   ' + ' '.join('%9.1e' % t for t in mq))
f = lambda m: np.polyfit(np.log(Ls[2:]), np.log(m[2:]), 1)[0]
print('slopes (L >= 16): gap %.2f (Poisson heuristics: -2), four eigenvalues %.2f (heuristics: -4). Pigeonhole: at most L^-1 and L^-2 up to constants, so some polynomial loss cannot be avoided.' % (f(mg), f(mq)))
print('largest quotient (smallest centre in the sense of the claim)/(1 + |site of the maximum|) in 60 x 600 eigenfunctions: %.2f' % max(cent))
