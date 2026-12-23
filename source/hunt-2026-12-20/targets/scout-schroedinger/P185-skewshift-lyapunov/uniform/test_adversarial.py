"""Adversarial test of (A.3), (A.4): local search over (x,beta,beta') for the largest single and iterated sums, I={0..N-1}.
Starts: random, and coherent lines beta+beta' = -sigma a0 alpha (case (c3)). Floating point, not a proof."""
import numpy as np, math, numba as nb, sys
from scipy.optimize import minimize
@nb.njit(cache=True)
def sums(tri, N, x, b, bp, s, sp):
    B = 0j; T = 0j; S = 0j
    for n in range(N):
        t = tri[n] + n * x
        an = np.exp(2j * np.pi * (s * t + b * n)); T += an * B; S += an
        B += np.exp(2j * np.pi * (sp * t + bp * n))
    return abs(S), abs(T)
rng = np.random.default_rng(2)
print("ratios: max|S|/(sqrt N Lam), max|T|/(N Lam^2) for sigma'=sigma, sigma'=-sigma;  Lam=1+log(q/N)")
for p, q, name in [(987, 1597, "golden"), (10946, 17711, "golden"), (3050, 4857, "class M=5"), (876, 23809, "a_1=27"), (1, 17711, "p=1")]:
    al_eps = (1 / 64) / q ** 2
    n = np.arange(q, dtype=np.int64)
    tri = ((n * (n - 1) // 2 % q) * p % q) / q + al_eps * n * (n - 1) / 2
    line = f"{name:10s} {p}/{q}: "
    for N in (16, 64, 256, 1024):
        L = 1 + math.log(q / N); best = [0, 0, 0]
        for k in range(24):
            x0 = rng.random(3)
            fS = lambda v: -sums(tri, N, v[0], 0.0, 0.0, 1, 1)[0]
            r = minimize(fS, [x0[0]], method="Nelder-Mead", options=dict(initial_simplex=np.array([[x0[0]], [x0[0] + 0.3 / N]]), maxiter=60))
            best[0] = max(best[0], -r.fun / (math.sqrt(N) * L))
            for i, sp in ((1, 1), (2, -1)):
                y0 = x0.copy()
                if sp == -1:
                    a0 = int(rng.integers(1, N)); y0[2] = (-y0[1] - a0 * p / q) % 1
                fT = lambda v: -sums(tri, N, v[0], v[1], v[2], 1, sp)[1]
                sim = np.vstack([y0, y0 + np.diag([0.3 / N] * 3)])
                r = minimize(fT, y0, method="Nelder-Mead", options=dict(initial_simplex=sim, maxiter=150))
                best[i] = max(best[i], -r.fun / (N * L * L))
        line += f" | N={N}: {best[0]:.2f} {best[1]:.2f} {best[2]:.2f}"
    print(line, flush=True)
