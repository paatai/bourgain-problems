# Auditor's illustration of Theorem C (ii) on longer time scales than code/check3_simulation.py (there: up to 10 lam^-2). Floating point, one core.
# i u_t = Hu + lam|u|^2u on 41 sites, hopping 1, V uniform in [-2.5,2.5], u(0) = delta at the middle site, weight e^{0.05|x|}.
# Printed: max_{t<=T} sum_n w(x_n) | |q_n(t)|-|q_n(0)| | / lam for T = lam^-2, lam^-3, lam^-4. Theorem C predicts: bounded in lam for each power (for small lam).
# Splitting scheme (symplectic, linear part exact) with two step sizes for one case, to see that the step is not the reason of the result.
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
N = 41; mid = N // 2; a = 0.05


def run(seed, lam, dt):
    V = np.random.default_rng(seed).uniform(-2.5, 2.5, N)
    H = np.diag(V) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
    E, U = np.linalg.eigh(H); xn = np.argmax(np.abs(U), axis=0); w = np.exp(a * np.abs(xn - mid))
    S = (U * np.exp(-1j * E * dt / 2)) @ U.T; S2 = S @ S
    marks = [lam ** -2, lam ** -3, lam ** -4]; steps = int(marks[-1] / dt); every = max(1, int(1 / dt))
    u = np.zeros(N, complex); u[mid] = 1; q0 = np.abs(U.T @ u); mx = 0; res = []; u = S @ u
    for k in range(1, steps + 1):
        u = u * np.exp(-1j * lam * (u.real ** 2 + u.imag ** 2) * dt)
        if k % every == 0:
            mx = max(mx, float(np.sum(w * np.abs(np.abs(U.T @ (S @ u)) - q0))))
        u = S2 @ u
        if len(res) < 3 and k * dt >= marks[len(res)] - dt:
            res.append(mx / lam)
    return res


for seed in (4, 5, 6):
    for lam in (0.4, 0.2, 0.1, 0.07):
        print('seed %d lam %.3f : ratios at T = lam^-2, lam^-3, lam^-4 : %s' % (seed, lam, ' '.join('%.3f' % r for r in run(seed, lam, 0.05))))
print('step size test, seed 4, lam 0.2: dt = 0.05: %s ; dt = 0.0125: %s' % tuple(' '.join('%.3f' % r for r in run(4, 0.2, h)) for h in (0.05, 0.0125)))
