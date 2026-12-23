"""Is the factor 1/(1-q) in Lemma 1 of the right order?  Not used in any proof.

Example: S = T with Lebesgue measure, F(x,s) = r-Poisson kernel P_r(x-s) >= 0, so U = int F ds = 1 and ||U||_P = 1.
R_- P_r(x) = 1/(1 - r e^{-ix}), so the left side of Lemma 1 is (int |1 - r e^{-ix}|^{-q} dx)^{1/q} for every P.
As r -> 1 it tends to (int |2 sin(x/2)|^{-q} dx)^{1/q}, and (1-q) times this should stay between two positive constants.
"""
import numpy as np
from scipy.special import gammaln

print("   q        limit r->1 of the left side   (1-q)*left side   numerical, 1-r=1e-9")
for q in [0.5, 0.75, 0.875, 0.95, 63 / 64, 191 / 192, 0.999, 0.9999]:
    # int |2 sin(x/2)|^{-q} dx/(2 pi) = Gamma(1-q)/Gamma(1-q/2)^2
    exact = np.exp((gammaln(1 - q) - 2 * gammaln(1 - q / 2)) / q)
    e = 1e-9
    u = np.linspace(0, np.arcsinh(np.pi / e), 400001)
    x = e * np.sinh(u)
    dx = e * np.cosh(u)
    f = ((e**2 + 4 * (1 - e) * np.sin(x / 2) ** 2) ** (-q / 2)) * dx
    num = (np.trapezoid(f, u) / np.pi) ** (1 / q)
    print(f"{q:8.5f}   {exact:14.4f}               {(1-q)*exact:8.4f}         {num:12.4f}")
