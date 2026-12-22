# Auditor's quantitative test of Theorem C (i)/(ii): the constant C is, to first order, computable from V alone.
# From q = Phi_1(v) with Phi_1 = 1 + X_{F_1} + ...: | |q_n(t)|-|q_n(0)| | <= |X_{F_1}(v(t))_n| + |X_{F_1}(v(0))_n| + higher order, and |v_n(t)| = |v_n(0)| + higher order.
# So sum_n w_n | |q_n(t)|-|q_n(0)| | <= 2 |lam| Maj + O(lam^2) with
#   Maj = 2 sum_k w_k sum_{n1,n2,m; {n1,n2} != {k,m}} |P_{n1n2,km}| / |E_n1+E_n2-E_k-E_m| |q_n1 q_n2 q_m|,   P = (1/2) sum_y psi_n1 psi_n2 psi_k psi_m.
# Same weight and data as in check_longer_times.py and in code/check3_simulation.py (N = 41, hopping 1, u(0) = delta at the middle site, w = e^{0.05|x|}).
# Output: 2 Maj, the smallest divisor that contributes, and the part of 2 Maj that comes from divisors |Om| > lam (only these are perturbative at the given lam).
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
N = 41; mid = N // 2; a = 0.05
for seed in (1, 2, 3, 4, 5, 6):   # 1, 2, 3 are the potentials of code/check3_simulation.py, 4, 5, 6 those of check_longer_times.py
    V = np.random.default_rng(seed).uniform(-2.5, 2.5, N)
    E, U = np.linalg.eigh(np.diag(V) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1))
    xn = np.argmax(np.abs(U), axis=0); w = np.exp(a * np.abs(xn - mid)); q = np.abs(U[mid])
    pr = (U[:, :, None] * U[:, None, :]).reshape(N, N * N)
    P = 0.5 * np.abs(pr.T @ pr); s = (E[:, None] + E[None, :]).ravel()
    Om = np.abs(s[:, None] - s[None, :])
    i, j = np.divmod(np.arange(N * N), N); lo, hi = np.minimum(i, j), np.maximum(i, j)
    Om[(lo[:, None] == lo[None, :]) & (hi[:, None] == hi[None, :])] = np.inf
    left = np.outer(q, q).ravel(); right = np.outer(w, q).ravel()
    T = 4 * P / Om * left[:, None] * right[None, :]
    big = T > 1e-3 * T.sum()
    print('seed %d: 2 Maj = %.2f ; smallest divisor among the terms above 0.1%% of the sum: %.1e ; part of 2 Maj with |Om| > lam: %s'
          % (seed, T.sum(), Om[big].min(), ', '.join('%.2f (lam %g)' % (T[Om > l].sum(), l) for l in (0.4, 0.2, 0.1, 0.07, 0.025))))
