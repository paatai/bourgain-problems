"""Correction of shape_old.py (auditor's own program). For the potentials 4-6 of S4 randtest2.py has the printed coefficient at k_s = (0,-1)
and its conjugate at (0,1); shape_old.py put it at (0,1). So the three potentials tested there were other ones. Here the right ones."""
import cmath, math, re
import numpy as np
from numerics import lyap
from critf import zeros_f
from crit import Aut

cat = (2, 1, 1, 1)
rows = [l for l in open("out_randtest2.txt") if "phases [" in l]
for j, l in enumerate(rows):
    p = [cmath.exp(2j * math.pi * float(x)) for x in re.findall(r"'(-?[\d.]+)'", l)]
    f = {}
    for k, c in zip(((1, 0), (0, 1), (2, 1), (3, 2)), p):
        f[k], f[(-k[0], -k[1])] = c, c.conjugate()
    if j >= 3:
        f[(0, -1)], f[(0, 1)] = p[3], p[3].conjugate()
    E = float(l.split("at E =")[1])
    old = float(l.split("min L =")[1].split("at")[0])
    for h, n in ((0.02, 41), (0.002, 21), (0.0002, 11)):
        r = lyap(cat, f, 1.0, (n, E - h, E + h), 400000, 1, 21)
        E = r[int(np.argmin(r[:, 1])), 0]
    H = (0.02, 0.002, 0.0002)
    c = lyap(cat, f, 1.0, [E] + [E + s * h for h in H for s in (1, -1)], 1500000, 2, 33)[:, 1]
    D = []
    for i, h in enumerate(H):
        u = [lyap(cat, f, 1 + s * h, [E], 1500000, 2, 33)[0, 1] for s in (1, -1)]
        D.append((c[1 + 2 * i] + c[2 + 2 * i] + sum(u)) / 4 - c[0])
    print("S4 number %d: L = %.4f at E = %+.5f (randtest2: %.4f)  D(.02) = %.5f D(.002) = %.5f D(.0002) = %.5f  (c): %s" % (
        j + 1, c[0], E, old, D[0], D[1], D[2], zeros_f(Aut(*cat), f)), flush=True)
