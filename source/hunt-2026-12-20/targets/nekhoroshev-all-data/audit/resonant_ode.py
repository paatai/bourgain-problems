#!/usr/bin/env python3
"""
The normal form system (1.5) without R, in the regime of the theorem (rho -> 0, eta/rho^2 up to 8).

Modes: X = {0, K xi, K (1-xi)}, m, N and every further mode that is reached from them by one resonant
5-tuple with at most one entry outside X (these are the only ones that matter at order eta).
Scaled variables: v_n = rho V_n, tau = rho^4 t:
    i V_n' = -(lam/rho^2) |V_n|^2 V_n + sum_res mu_{n1..n5} V V~ V V~ V .
The coefficients mu + lam^2 c are taken from the formulas of Lemma 1 (own code), K = 1.
The table shows |V_N(tau)| / (tau eta/rho), which Proposition 3 bounds below by 4|mu| for small tau
(leading order: 6|mu|).
"""
import itertools, sys
import numpy as np
from scipy.integrate import solve_ivp
from check_integrable_sum import c

def system(xi, lam, mu, K=1):
    X = [0, K * xi, K * (1 - xi)]; m = K * (xi * xi - xi); N = m + K
    S = X + [m, N]
    # modes reached with exactly one entry outside X
    new = set()
    for pos in range(5):
        for z in (m, N):
            for q in itertools.product(X, repeat=4):
                t = list(q); t.insert(pos, z)
                n = t[0] - t[1] + t[2] - t[3] + t[4]
                if n * n == t[0]**2 - t[1]**2 + t[2]**2 - t[3]**2 + t[4]**2: new.add(n)
    S = S + sorted(new - set(S))
    idx = {n: i for i, n in enumerate(S)}
    terms = []
    for t in itertools.product(S, repeat=5):
        n = t[0] - t[1] + t[2] - t[3] + t[4]
        if n in idx and n * n == t[0]**2 - t[1]**2 + t[2]**2 - t[3]**2 + t[4]**2:
            terms.append([idx[n]] + [idx[s] for s in t] + [mu + lam**2 * float(c(n, t))])
    A = np.array([r[:6] for r in terms]); co = np.array([r[6] for r in terms])
    return S, A, co, N, m

def run(xi, lam, mu, rho, ratio, taus):
    S, A, co, N, m = system(xi, lam, mu)
    n = len(S); V0 = np.zeros(n, complex); V0[:3] = 1; V0[3] = ratio * rho      # eta/rho = ratio * rho
    L = lam / rho**2
    # gauge: V_n = exp(i L g_n tau) W_n with g_n = 1 on X and 0 elsewhere removes the common fast phase
    g = np.zeros(n); g[:3] = 1
    ex = g[A[:, 1]] - g[A[:, 2]] + g[A[:, 3]] - g[A[:, 4]] + g[A[:, 5]] - g[A[:, 0]]
    def f(tau, W):
        P = co * W[A[:, 1]] * W[A[:, 2]].conj() * W[A[:, 3]] * W[A[:, 4]].conj() * W[A[:, 5]] * np.exp(1j * L * ex * tau)
        s = np.bincount(A[:, 0], P.real, n) + 1j * np.bincount(A[:, 0], P.imag, n)
        return -1j * (-L * (abs(W)**2 - g) * W + s)
    ms = 0.2 / max(1.0, abs(L)) if lam else np.inf
    sol = solve_ivp(f, (0, taus[-1]), V0, method='DOP853', rtol=1e-9, atol=1e-13, t_eval=taus, max_step=ms)
    iN = S.index(N)
    return S, [abs(sol.y[iN, j]) / (taus[j] * ratio * rho) for j in range(len(taus))], [abs(abs(sol.y[i, -1]) - 1) for i in range(3)]

if __name__ == '__main__':
    taus = [0.0025, 0.005, 0.01, 0.02, 0.03, 0.04]
    print('columns: |v_N|/(tau eta) at tau =', taus, ' (Proposition 3: >= 4|mu| for tau = tau_0 small; leading order 6|mu|)')
    for xi in (3, 4, 9):
        for lam in (1, -1, 0):
            for rho in (0.05, 0.02):
                for ratio in ((1, 4, 8) if lam else (1, 8)):
                    S, r, dx = run(xi, lam, 1.0, rho, ratio, taus)
                    print('xi=%d lam=%2d rho=%.3f eta/rho^2=%d modes %s :' % (xi, lam, rho, ratio, len(S)), ' '.join('%.3f' % x for x in r),
                          '| change of |v_n|/rho on X: %.1e' % max(dx), flush=True)
