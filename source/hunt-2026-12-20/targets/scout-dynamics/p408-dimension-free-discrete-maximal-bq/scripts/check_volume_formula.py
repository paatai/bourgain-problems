# Monte Carlo check of |rho B^1 + eta [-1,1]^d| = sum_j C(d,j) (2 eta)^(d-j) (2 rho)^j / j!
# and of the lower bound 0.649 for the central section {sum x_i = 0} of the unit cube.
import numpy as np
from math import comb, factorial, sqrt
rng = np.random.default_rng(1)
for d, rho, eta in [(3, 1.0, 0.3), (4, 2.0, 0.25), (5, 1.5, 0.5)]:
    L = rho + eta; n = 4_000_000
    x = rng.uniform(-L, L, size=(n, d))
    frac = (np.maximum(np.abs(x) - eta, 0).sum(1) <= rho).mean()
    mc = frac * (2 * L) ** d
    ex = sum(comb(d, j) * (2 * eta) ** (d - j) * (2 * rho) ** j / factorial(j) for j in range(d + 1))
    print(f"d={d} rho={rho} eta={eta}: MC {mc:.4f} formula {ex:.4f}")
for d in (2, 3, 5, 10, 50):
    # density of the sum of d uniforms on [-1/2,1/2] at 0 (Irwin-Hall at d/2), times sqrt(d)
    g = sum((-1) ** k * comb(d, k) * (d / 2 - k) ** (d - 1) for k in range(int(d / 2) + 1)) / factorial(d - 1) if d <= 20 else None
    if g is None:
        m = 400000; s = rng.uniform(-.5, .5, size=(m, d)).sum(1); g = (abs(s) < .1).mean() / .2
    print(f"d={d}: section volume {sqrt(d) * g:.4f}  (lower bound used 0.649)")
