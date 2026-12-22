# Auditor's test of Theorem C (ii) in ITS OWN regime: lam below the smallest relevant divisor of the potential (floating point, one core).
# Same setting as check_longer_times.py (N = 41, hopping 1, V uniform in [-2.5,2.5], u(0) = delta at the middle site, w = e^{0.05|x|}).
# All couplings of one line are run together up to the same time T. Prediction: max_{t<=T} sum_n w_n ||q_n(t)|-|q_n(0)|| / lam tends to a constant <= 2 Maj (check_first_order_constant.txt).
# Strang splitting with step 0.2: numerical resonances need |Om| = 2 pi/0.2 = 31.4, but |Om| <= 4||H|| < 18.
import os, sys
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
N = 41; mid = N // 2; a = 0.05; dt = 0.2; T = 4.0e6
lam = np.array([4e-3, 1e-3, 5e-4, 2.5e-4, 1.25e-4])
for seed in (6, 4):
    V = np.random.default_rng(seed).uniform(-2.5, 2.5, N)
    E, U = np.linalg.eigh(np.diag(V) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1))
    xn = np.argmax(np.abs(U), axis=0); w = np.exp(a * np.abs(xn - mid))[:, None]
    S = (U * np.exp(-1j * E * dt / 2)) @ U.T; S2 = S @ S; back = U.T @ S
    u = np.zeros((N, len(lam)), complex); u[mid] = 1; q0 = np.abs(U.T @ u); mx = np.zeros(len(lam)); u = S @ u
    steps = int(T / dt); marks = {int(steps * f): f for f in (0.001, 0.01, 0.1, 1.0)}
    c = -1j * lam * dt
    for k in range(1, steps + 1):
        u = u * np.exp(c * (u.real ** 2 + u.imag ** 2))
        if k % 37 == 0:
            mx = np.maximum(mx, (w * np.abs(np.abs(back @ u) - q0)).sum(axis=0))
        u = S2 @ u
        if k in marks:
            print('seed %d  T = %.0e : ' % (seed, k * dt) + '  '.join('%.3f (lam %g)' % (m / l, l) for m, l in zip(mx, lam)), flush=True)
