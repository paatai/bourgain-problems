"""Numerical illustration of Theorem B at p = 2 with thick alphabets (P350).
A = {odd digits} u {b}, b even.  mod 2 the sign character chi of SL_2(F_2) = S_3 gives
chi(M_a) = +1 for a odd (3-cycle), -1 for a even (transposition); on the chi-isotypic part of the new space the
two-step operator is the square of the one-step twisted operator L_chi = L^odd_s - B_b.
Prints delta_A (top eigenvalue of L^odd_s + B_b equals 1) and the largest real s with top eigenvalue of
L^odd_s - B_b equal to 1 (a new resonance).  Infinite set of odd digits handled as in ap_dimension.py.
"""
import numpy as np
from scipy.optimize import brentq
from ap_dimension import op, x, interp

def branch(b, s):
    return ((b + x) ** (-2 * s))[:, None] * interp(1 / (b + x))

def top(M):
    e = np.linalg.eigvals(M)
    e = e[np.abs(e.imag) < 1e-9].real
    return e.max()

for b in [2, 4, 10, 30, 100, 1000, 10000]:
    f = lambda s, sg: top(op(s, r=1, p=2) + sg * branch(b, s)) - 1
    d = brentq(f, 0.55, 1.2, args=(1,), xtol=1e-11)
    t = brentq(f, 0.55, d, args=(-1,), xtol=1e-11)
    print(f"A = odd u {{{b}}}: delta_A = {d:.8f}, new resonance s = {t:.8f}, delta_A - s = {d - t:.2e}")
print(f"limit: odd digits, delta = {brentq(lambda s: top(op(s, r=1, p=2)) - 1, 0.55, 1.2, xtol=1e-11):.8f}")
