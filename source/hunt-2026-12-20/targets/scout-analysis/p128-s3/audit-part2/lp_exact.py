"""LP values (best signs found) for the exactly self-similar binary trees of tree_operator.py, for comparison with the operator norms N(J)
(audit of PART2.md).  usage: "a eta" pairs separated by ;  functions  levels  seconds"""
import numpy as np, sys, time
import lp_core
from lp_tree import Solver
from tree_operator import tree
cfg = [tuple(float(v) for v in q.split()) for q in sys.argv[1].split(";")]; np_ = int(sys.argv[2]); Js = [int(v) for v in sys.argv[3].split(",")]; tl = float(sys.argv[4])
lp_core.NG = 11 if np_ <= 3 else 2 * np_ + 7
for a, eta in cfg:
    rho = .5 - a - eta; d = a + eta + rho / 2; print(f"a={a} eta={eta}, {np_} functions per gap: levels, points, delta, LP 1/s (best signs found), with overshoot factor of the sup norm", flush=True)
    for J in Js:
        X, Y, Z = tree(J, d, rho); al, h = [], []
        for s in (1, -1):
            lo, hi = X + s * Y * a, X + s * Y * (a + eta); al += list(np.minimum(lo, hi)); h += list(Y * eta)
        e = eta / rho; al += [-.5 - e, .5]; h += [e, e]; al, h = np.array(al), np.array(h)
        D, H = lp_core.metric(al, h, X); dl = min(D.min() if len(X) > 1 else np.inf, 2 * H.min())
        t0 = time.time(); S = Solver(al, h, X, np_, tol=1.01); rng = np.random.default_rng(3); order = np.argsort(np.argsort(X)); best = None
        for s0 in ((-1.0) ** order, (-1.0) ** Z, rng.choice([-1.0, 1.0], len(X))):
            b = S.search(list(s0), tmax=tl / 3)
            if b and (best is None or b[2] > best[2]): best = b
        print("  %d  %4d  %.3f   %.2f  (%.2f)   %.0fs" % (J, len(X), dl, best[2], best[3], time.time() - t0), flush=True)
