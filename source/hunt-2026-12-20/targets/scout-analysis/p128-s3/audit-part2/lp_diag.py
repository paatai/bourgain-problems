"""Where does the extremal measure of the tree family live? (audit of PART2.md)
For the worst sign pattern found: print the points that carry lambda (LP multipliers of the interpolation constraints, sum = 1),
then recompute C for the SAME set of gaps with only those points, and for only the k heaviest points.
usage: m eta lmin functions seconds
"""
import numpy as np, sys, time
from lp_core import metric
from lp_tree import Solver, tree

m = int(sys.argv[1]); eta = float(sys.argv[2]); lmin = float(sys.argv[3]); np_ = int(sys.argv[4]); tl = float(sys.argv[5])
rng = np.random.default_rng(7)
xs, a, h, size = tree(m, eta, lmin, rng)
D, H = metric(a, h, xs); n = len(xs)
print(f"m={m} eta={eta} lmin={lmin} np={np_}: n={n} gaps={len(a)} delta={min(D.min(), 2*H.min()):.3f}")
order = np.argsort(np.argsort(xs))
S = Solver(a, h, xs, np_)
b = S.search((-1.0) ** order, tmax=tl)
for k, s in enumerate(b[1]): S.set_sign(k, s)
s, C, lam, Fx, nrm = S.solve()
w = np.abs(lam); w /= w.sum()
print("C = %.2f, LP 1/s = %.2f, overshoot of the sup norm %.3f" % (C, 1 / s, nrm))
idx = np.argsort(-w)
print(" weight   x          cell size   sign")
for k in idx[:min(n, 14)]:
    print(" %.4f  %.6f   %.5f   %+d" % (w[k], xs[k], size[k], S.sig[k]))
print("sum over cells by generation (log2 1/size): ", {int(g): round(float(w[np.round(np.log2(1 / size)) == g].sum()), 3)
      for g in np.unique(np.round(np.log2(1 / size)))})
for kk in (3, 5, 8, 12):
    if kk < n:
        sel = idx[:kk]
        S2 = Solver(a, h, xs[sel], np_)
        for j, k in enumerate(sel): S2.set_sign(j, S.sig[k])
        q = S2.solve(); print("only the %2d heaviest points, same gaps: LP 1/s = %.2f" % (kk, 1 / q[0]))
