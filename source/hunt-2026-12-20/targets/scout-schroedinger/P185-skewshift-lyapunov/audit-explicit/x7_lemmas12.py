# Interface with Lemmas 1 and 2: |a_T| -> e^{s^2/8} and |F_T| -> 1 uniformly on compact s-intervals; size of T needed for (7.3).
# ODE for w = U_+^T in the slowly varying gauge, integrated by high order Taylor steps in mpmath-free numpy (RK8, small steps).
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import fresnel
def aT(s, T):
    # w1' = (is/2) e^{-i pi t^2} w2, w2' = -(is/2) e^{i pi t^2} w1, start (1,0) at -T; |w1(T)| = |a_T|
    f = lambda t, w: [0.5j * s * np.exp(-1j * np.pi * t * t) * w[1], -0.5j * s * np.exp(1j * np.pi * t * t) * w[0]]
    r = solve_ivp(f, (-T, T), [1 + 0j, 0j], method='DOP853', rtol=1e-11, atol=1e-30, max_step=.02)
    return abs(r.y[0, -1]), abs(r.y[1, -1])
print('2 log|a_T| - s^2/4 (must become <= .01), and |a|^2-|b|^2-1 relative to |a|^2')
for s in (35., 40., 50.):
    row = []
    for T in (10, 20, 40, 80):
        a, b = aT(s, T); row.append('%d: %+.4f' % (T, 2 * np.log(a) - s * s / 4))
    print('s=%.0f ' % s, '  '.join(row))
for T in (4, 8, 16, 32, 64):
    S, C = fresnel(np.sqrt(2) * T); print('T=%d  |F_T| - 1 = %+.5f' % (T, abs(np.sqrt(2) * (C + 1j * S)) - 1))
