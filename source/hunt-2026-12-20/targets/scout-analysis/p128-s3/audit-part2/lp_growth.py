"""Growth per level of the binary tree for several numbers of functions per gap (audit of PART2.md).
usage: a eta "levels" "functions" seconds"""
import numpy as np, sys, time
import lp_core
from lp_core import metric
from lp_binary import binary
from lp_tree import Solver
al, eta = float(sys.argv[1]), float(sys.argv[2]); Js = [int(v) for v in sys.argv[3].split(",")]; nps = [int(v) for v in sys.argv[4].split(",")]; tl = float(sys.argv[5])
print(f"binary tree a={al} eta={eta}: LP value 1/s (best signs found), with the overshoot of the sup norm on the fine grid in brackets", flush=True)
for np_ in nps:
    lp_core.NG = 11 if np_ <= 3 else 2 * np_ + 7
    out = []
    for J in Js:
        rng = np.random.default_rng(5); xs, a, h, lev = binary(J, al, eta, rng); n = len(xs)
        t0 = time.time(); S = Solver(a, h, xs, np_, tol=1.01)
        order = np.argsort(np.argsort(xs)); best = None
        for s0 in (rng.choice([-1.0, 1.0], n), (-1.0) ** lev, (-1.0) ** order):
            b = S.search(list(s0), tmax=tl / 3)
            if b and (best is None or b[2] > best[2]): best = b
        out.append("%.2f(%.2f)" % (best[2], best[3]))
        print("  functions %d, levels %d: %s   %.0fs" % (np_, J, out[-1], time.time() - t0), flush=True)
