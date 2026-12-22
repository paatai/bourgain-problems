"""Dimension of finite truncations E_N = {1,3,...,2N-1} (p = 2, one residue class) and of E_N u {b}, b even,
with the new (sign-character) resonance at q = 2: numerical illustration that FINITE alphabets with
delta > 4/5 have arbitrarily small gap at q = 2.  Usage: python3 finite_odd.py"""
import numpy as np
from scipy.optimize import brentq
from ap_dimension import op, x, interp

def top(M):
    e = np.linalg.eigvals(M); e = e[np.abs(e.imag) < 1e-9].real
    return e.max()
for N in [10, 50, 250]:
    E = list(range(1, 2 * N, 2))
    LE = lambda s: op(s, digits=E)
    dE = brentq(lambda s: top(LE(s)) - 1, 0.3, 1.2, xtol=1e-10)
    line = f"N={N}: delta(E_N)={dE:.6f}"
    for b in [10 ** 4, 10 ** 6]:
        Bb = lambda s: ((b + x) ** (-2 * s))[:, None] * interp(1 / (b + x))
        d = brentq(lambda s: top(LE(s) + Bb(s)) - 1, 0.3, 1.2, xtol=1e-11)
        t = brentq(lambda s: top(LE(s) - Bb(s)) - 1, 0.3, d, xtol=1e-11)
        line += f" | b={b}: delta_A={d:.7f}, new resonance {t:.7f}, gap<={d - t:.1e}"
    print(line, flush=True)
