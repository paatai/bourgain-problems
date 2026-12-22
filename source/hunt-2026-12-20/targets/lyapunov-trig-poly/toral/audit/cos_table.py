"""Corollary 4 (i): cat map, 2 cos 2 pi x_1, L at several energies, and the minimum over E for lambda cos 2 pi x_1 (auditor's own program)."""
from numerics import lyap, minimum
cat = (2, 1, 1, 1)
g = {(1, 0): 1.0, (-1, 0): 1.0}
for E, L, e in lyap(cat, g, 1.0, [0, .25, .5, .75, 1, 1.5, 2, 3, 4], 4000000, 4, 1):
    print("2 cos 2 pi x_1: E = %.2f  L = %.4f +- %.4f" % (E, L, e), flush=True)
f = {(1, 0): 0.5, (-1, 0): 0.5}
for lam in (0.5, 1, 1.5, 2, 2.5):
    m = minimum(cat, f, lam)
    print("lambda = %.1f: min over E of L = %.4f +- %.4f at E = %.4f" % (lam, m[1], m[2], m[0]), flush=True)
