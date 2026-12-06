"""Minimal-gap statistics of R for Haar-random coins (level repulsion / codimension of the degenerate set).
For a family of Hermitian matrices without symmetry (GUE-like, beta = 2) one expects
P(min gap < delta) ~ const * delta^3, i.e. degeneracies of codimension 3 in coin space."""
import sys
import json
import numpy as np
from qwR import *

M = int(sys.argv[1]) if len(sys.argv) > 1 else 128
ntr = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
rng = np.random.default_rng(31)
out = {}
for lat, V, d in [("square", SQUARE, 4), ("tri", TRI, 3)]:
    g = []
    for t in range(ntr):
        C = haar_unitary(d, rng)
        ev = eig_R(R_partial(first_return(moments(C, V, M=M)))[-1])
        w = ev.max() - ev.min()
        g.append(np.diff(np.sort(ev)).min() / max(w, 1e-12))
    g = np.array(g)
    out[lat] = g.tolist()
    ds = np.array([0.02, 0.05, 0.1, 0.2, 0.3])
    F = np.array([(g < x).mean() for x in ds])
    ok = F > 0
    slope = np.polyfit(np.log(ds[ok]), np.log(F[ok]), 1)[0] if ok.sum() >= 2 else np.nan
    print("%s (n=%d, M=%d): min normalized gap = %.4f ; P(gap<delta) for delta=%s : %s ; log-log slope %.2f"
          % (lat, ntr, M, g.min(), ds, np.round(F, 4), slope))
json.dump(out, open("/agent/work/qw_doubling/spacing_M%d_n%d.json" % (M, ntr), "w"))
