# Lemma 23 (b), exact formula of blocks3.py, for d = 1 and hopping that is not small (Remark 2): larger rings, wider shells.
import numpy as np
from blocks3 import run
print(" d   eps   L ell seed |Y| | exact max|dmu/dV-psi_c^2|  max|Err|  ring gap  block gap", flush=True)
for eps in (.2, .5):
    for seed in (0, 1, 2):
        for ell in (10, 20, 40, 60, 80, 100):
            n, ex, er, g, gb, w, fd = run(1, 200, ell, eps, seed)
            print("%2d %.3f %3d %3d %2d %4d | %.1e  %.1e  %.1e  %.1e" % (1, eps, 200, ell, seed, n, ex, er, g, gb), flush=True)
