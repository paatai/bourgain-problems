"""Audit (AI-generated): an explicit polynomial with K/N^2 larger than the value 0.31 quoted in Section 7 of CONSTRUCTOR.md.

A short search (optimise_local.py) gives candidates; the coefficients are rounded to 3 decimals and K is then computed by three methods:
roots of P = i tau (optimise_local.py), crossings with lines and exact curvature (local_examples.py), marching squares (the constructor's localtest.py).
"""
import sys
import numpy as np
sys.path.insert(0, "rerun")
from optimise_local import curv, growth, search
from local_examples import Poly, curvature
from localtest import PolyC, measure

rng = np.random.default_rng(11)
sec = float(sys.argv[1]) if len(sys.argv) > 1 else 40
for n in (3, 5):
    val, c = search(n, lambda c: curv(c) / growth(c) ** 2, sec, rng)
    c = c / np.abs(c).max()
    c = np.round(c.real, 3) + 1j * np.round(c.imag, 3)
    N, K1 = growth(c), curv(c)
    K2, _ = curvature(Poly(c), 6000)
    print(f"degree {n}: c_0,...,c_n =", ", ".join(f"{x.real:+.3f}{x.imag:+.3f}i" for x in c))
    print(f"   N = {N:.3f}; K = {K1:.3f} (roots), {K2:.3f} (lines); K/N^2 = {K2 / N ** 2:.3f}", flush=True)
    measure("   marching squares", PolyC(c), n=3000)
