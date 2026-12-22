"""Lemma C.6: error of the cell matrix against the limit T->infinity, at fixed eta=q^2 eps, for growing q.
Uses the class Case of audit-bulk/B/own_cell.py (exact integer phases). Floating point, not a proof."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit-bulk", "B"))
import numpy as np
from math import pi, gcd
from own_cell import Case, nrm
rng = np.random.default_rng(11)
A = 5.0
rows = [(1, 0, "q=1"), (13, 8, "golden"), (144, 89, "golden"), (1597, 987, "golden"), (4181, 2584, "golden"), (17711, 10946, "golden"),
        (4857, 3050, "class M=5"), (14652, 13361, "class M=5"), (23809, 876, "a_1=27"), (4001, 1, "p=1"), (4001, 2000, "near 1/2")]
print("columns: median and maximum of ||T_ex - T_inf|| / ||T_inf|| over 8 random (x,y,K,kappa) with varrho in [0.1,0.4], tau=0.4")
for q, p, name in rows:
    assert gcd(p, q) == 1
    line = f"q={q:6d} p={p:6d} {name:10s}"
    for eta in (1e-2, 1e-3, 1e-4) if q < 5000 else (1e-2, 1e-3):
        err = []
        for i in range(8):
            r = 0.1 + 0.3 * rng.random(); h = int(q * (0.25 + 0.5 * rng.random()))
            kap = pi * (h + r) / q if q > 1 else pi * r
            c = Case(p, q, eta / q ** 2, A if q > 1 else 2.5 * 2 * np.sin(kap), kap=kap).random(rng, 0.4)
            L = c.limit(); err.append(nrm(c.Tex - L) / nrm(L))
        line += f" | eta={eta:.0e}: {np.median(err):.4f} {max(err):.4f}"
    print(line, flush=True)
