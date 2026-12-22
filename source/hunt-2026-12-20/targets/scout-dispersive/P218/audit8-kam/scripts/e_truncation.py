# one oscillator with a linear force, in polar coordinates, with (rho+y)^(1/2) replaced by its Taylor polynomial of degree k in y:
# H = Delta*y + 2a T_k(y) cos(psi), Delta = 0.82.  Frequency of the orbit with action I = rho (mean of y over the angle variable = 0). Exact: Delta.
import numpy as np
from scipy.special import binom
from scipy.optimize import brentq
Delta, rho = 0.82, 1.0
def T(y, k): return sum(binom(0.5, i) * y ** i for i in range(k + 1))
psi = (np.arange(64) + 0.5) * 2 * np.pi / 64
def action(E, a, k):  # y(psi) on the level H = E, Newton; action = mean over psi
    y = np.full_like(psi, E / Delta)
    for _ in range(60):
        f = Delta * y + 2 * a * T(y, k) * np.cos(psi) - E; h = 1e-7
        d = Delta + 2 * a * np.cos(psi) * (T(y + h, k) - T(y - h, k)) / (2 * h); y = y - f / d
    return y.mean()
for g in (0.04, 0.02, 0.016):
    a = g * Delta
    out = []
    for k in (2, 3, 4):
        E0 = brentq(lambda E: action(E, a, k), -1, 1, xtol=1e-15, rtol=1e-15); h = 1e-3
        out.append(2 * h / (action(E0 + h, a, k) - action(E0 - h, a, k)) - Delta)
    print("forced amplitude g = %.3f: frequency error for Taylor degree 2, 3, 4 in y: %.2e %.2e %.2e;  Delta g^2 = %.1e, Delta g^4 = %.1e" % (g, *out, Delta * g ** 2, Delta * g ** 4))
