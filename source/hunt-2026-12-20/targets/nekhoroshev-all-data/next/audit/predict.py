#!/usr/bin/env python3
"""Predictions of section 6 (audit).  Single link: detuned two-mode system
   V_m' = -i g_d V_m - i g e^{-i F t} V_N,  V_N' = -i g_d V_N - i g e^{i F t} V_m,  g = a_10 mu rho^(2q),
   max |V_N|/eta = 2g/sqrt(4g^2+F^2),  F = lam (I_+ + I_- - 2 I_0) + lam^2 * [second order, formula of select_configs.py]."""
import sys, math
from fractions import Fraction as Fr
def om2(n, I):
    s = 0.0
    for b, Ib in I.items():
        if b != n: s += 2 * I.get(n, 0.0) * Ib / (n - b) ** 2 + Ib ** 2 / (n - b) ** 2
    return -s / 2
def F(lam, x0, xp, xm, m0, m1, I):
    f1 = I[xp] + I[xm] - 2 * I[x0]
    f2 = om2(m1, I) - om2(m0, I) + 2 * om2(x0, I) - om2(xp, I) - om2(xm, I)
    return lam * f1 + lam ** 2 * f2
def tuned(lam, rho, conf):
    x0, xp, xm, m0, m1 = conf
    lo, hi = -0.3, 0.3
    g = lambda nu: F(lam, *conf, {x0: rho ** 2, xp: rho ** 2 * (1 + nu), xm: rho ** 2}) / lam
    for _ in range(200):
        mid = (lo + hi) / 2
        if g(mid) > 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2
if __name__ == '__main__':
    lam, mu, rho, a10, q = -2.0, 0.04, 0.2, 96, 3
    conf = (0, 5, -4, 20, 21)
    g = a10 * mu * rho ** (2 * q)
    nu = tuned(lam, rho, conf)
    print(f'conf {conf} lam={lam} mu={mu} rho={rho}: g={g:.6e}, tuned nu={nu:.6f}, amplitude factor {math.sqrt(1+nu):.6f}, quarter period {math.pi/2/g:.1f}')
    for nu1 in (-0.03, -0.0186, -0.01, 0.0, 0.01, 0.0186, nu, 2 * nu):
        I = {0: rho ** 2, 5: rho ** 2 * (1 + nu1), -4: rho ** 2}
        f = F(lam, *conf, I); w = math.sqrt(4 * g * g + f * f)
        print(f'nu={nu1:+.6f} amp5={rho*math.sqrt(1+nu1):.8f} F={f:+.4e} predicted max {2*g/w:.4f} at t={math.pi/w:.1f}')
