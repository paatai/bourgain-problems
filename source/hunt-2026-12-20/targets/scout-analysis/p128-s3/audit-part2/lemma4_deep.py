"""Continuation of lemma4_test.py: deeper binary trees (does the minimal ratio saturate?), Whitney depth 6, fewer grids."""
import numpy as np, sys
from lemma4_test import *
rng = np.random.default_rng(12)
print("binary tree a=.1 eta=.1: J, points, grids, min d_tree/int|f_b-f_b'| (and the levels of the pair), min d_tree(root)/int dist(k-1/2), max m(Q)")
for J0, ng in ((3, 200), (4, 200), (5, 200), (6, 100), (7, 40), (8, 10)):
    xs, a, h, lev = binary(J0, .1, .1, np.random.default_rng(5)); xs, a, h = xs * .5, a * .5, h * .5
    cW, wW = whitney(a, h, 6); Dm, Hm = metric_circle(a, h, xs, 6); np.fill_diagonal(Dm, np.nan)
    J = int(np.ceil(np.log2(TWO / np.min(np.abs(xs[:, None] - cW[None, :]))))) + 6
    r1 = r2 = np.inf; mm = 0; pr = None; all1 = []
    for _ in range(ng):
        Dt, root, m = tree_metric(xs, cW, wW, rng.uniform(0, TWO), J)
        q = Dt / Dm; v = np.nanmin(q); all1.append(v)
        if v < r1: r1 = v; k = np.unravel_index(np.nanargmin(q), q.shape); pr = (lev[k[0]], lev[k[1]])
        r2 = min(r2, np.min(root / Hm)); mm = max(mm, m.max())
    print("  %d  %4d  %4d   %.4f (levels %d,%d; median over grids %.4f)   %.4f   %.3f" % (J0, len(xs), ng, r1, pr[0], pr[1], np.median(all1), r2, mm), flush=True)
