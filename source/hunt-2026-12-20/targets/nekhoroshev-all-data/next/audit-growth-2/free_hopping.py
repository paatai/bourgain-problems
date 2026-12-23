#!/usr/bin/env python3
"""Audit 2: closed form for the transport when the background is frozen (Gamma_r = 1, no detuning, J = infinity).

i z_j' = 6(z_{j-1} + z_{j+1}), j >= 0, z_j(0) = eta delta_{j0}  =>  z_j = eta (-i)^j 2(j+1) J_{j+1}(12 t)/(12 t)
(images: J_j + J_{j+2}).  Mean of j and of j^2 at t = J/80, compared with the full nonlinear system (2.3)
(prop6_check.py) and with the bounds of Proposition 6.  Limits for t -> infinity: <j> ~ (32/pi) t, <j^2> ~ 108 t^2."""
import numpy as np
from scipy.special import jv
from prop6_check import run
for J in (5, 6, 10, 20, 40, 80):
    t = J / 80; x = 12 * t; j = np.arange(0, 400)
    w = (2 * (j + 1) * jv(j + 1, x) / x) ** 2
    ts, dg, _ = run(J, 1, 1 / (40 * J), t, npts=2)
    e2 = (1 / (40 * J)) ** 2
    print('J=%2d: mass %.12f | <j> frozen %.6f, full system %.6f, bound J/200 = %.4f | <j^2> frozen %.6f, full %.6f, bound J^2/200 = %.4f' % (
        J, w.sum(), (j * w).sum(), dg[-1]['mean'] / e2, J / 200, (j * j * w).sum(), dg[-1]['X'] / e2, J * J / 200))
print('large J, frozen: <j>/(J/200) -> %.2f, <j^2>/(J^2/200) -> %.3f' % (32 / np.pi / 80 * 200, 108 / 6400 * 200))
