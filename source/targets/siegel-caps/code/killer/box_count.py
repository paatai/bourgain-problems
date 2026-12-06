#!/usr/bin/env python3
"""Number of integer y-Gram data (a2,a3,a4,G23,G24,G34) in the n=5 cap box for a given even cutoff s:
1 <= a_i, 2a_i <= s, 2a_i+2a_j-2G_ij <= s, Gram(y2,y3,y4) positive definite.  Depends on s only.
Usage: python3 box_count.py s1 s2 ..."""
import sys, itertools
import numpy as np

def box(s):
    amax = s // 2
    g = np.arange(-s, s + 1, dtype=np.int64)
    G23, G24, G34 = [t.ravel() for t in np.meshgrid(g, g, g, indexing='ij')]
    n = 0
    for a2, a3, a4 in itertools.product(range(1, amax + 1), repeat=3):
        ok = (2*a2 + 2*a3 - 2*G23 <= s) & (2*a2 + 2*a4 - 2*G24 <= s) & (2*a3 + 2*a4 - 2*G34 <= s)
        ok &= (G23*G23 < 4*a2*a3) & (G24*G24 < 4*a2*a4) & (G34*G34 < 4*a3*a4)
        dety = 2*a2*(4*a3*a4 - G34*G34) - G23*(G23*2*a4 - G34*G24) + G24*(G23*G34 - 2*a3*G24)
        n += int((ok & (dety > 0)).sum())
    return n

if __name__ == '__main__':
    for s in map(int, sys.argv[1:]):
        b = box(s)
        print(f"s={s} box={b} box/s^6={b/s**6:.5f}", flush=True)
