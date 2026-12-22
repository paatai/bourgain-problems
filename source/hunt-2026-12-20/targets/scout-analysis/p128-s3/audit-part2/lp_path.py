"""Branches of the binary tree (audit of PART2.md): follow one path (L/R turns) through K levels; every cell on the path has its
point and its 2 gaps, side cells are left empty. Checks whether the background can accumulate along a branch.
usage: a eta functions "K list" number_of_paths seconds"""
import numpy as np, sys, time
import lp_core
from lp_core import metric
from lp_tree import Solver

def path(turns, al, eta, rng, jitter=0.05):
    xs, a, h = [], [], []; u, l = 0.0, 1.0
    for t in turns:
        x = u + l / 2; xs.append(x); g = eta * l
        s1 = 1 + jitter * (rng.random() - .5); s2 = 1 + jitter * (rng.random() - .5)
        r0 = x + al * l * s1; l1 = x - al * l * s2
        a += [r0, l1 - g]; h += [g, g]
        if t > 0: u, l = r0 + g, u + l - (r0 + g)
        else: u, l = u, l1 - g - u
    return np.array(xs), np.array(a + [-1.5, 1.5]), np.array(h + [1.0, 1.0])

if __name__ == "__main__":
    al, eta = float(sys.argv[1]), float(sys.argv[2]); np_ = int(sys.argv[3]); Ks = [int(v) for v in sys.argv[4].split(",")]
    npaths = int(sys.argv[5]); tl = float(sys.argv[6])
    lp_core.NG = 11 if np_ <= 3 else 2 * np_ + 7
    print(f"branches a={al} eta={eta} functions {np_}", flush=True)
    rng = np.random.default_rng(11)
    T = [[1] * 40, [(-1) ** k for k in range(40)], [1, 1, -1, -1] * 10] + [list(rng.choice([-1, 1], 40)) for _ in range(npaths)]
    for K in Ks:
        vals = []; dl = []; t0 = time.time()
        for turns in T:
            r2 = np.random.default_rng(5); xs, a, h = path(turns[:K], al, eta, r2)
            D, H = metric(a, h, xs); dl.append(min(D.min() if K > 1 else np.inf, 2 * H.min()))
            S = Solver(a, h, xs, np_, tol=1.01); best = None
            for s0 in ((-1.0) ** np.arange(K), rng.choice([-1.0, 1.0], K), rng.choice([-1.0, 1.0], K)):
                b = S.search(list(s0), tmax=tl)
                if b and (best is None or b[2] > best[2]): best = b
            vals.append(best[2])
        print("  K=%2d  delta %.3f  1/s: %s   max %.2f   %.0fs" % (K, min(dl), " ".join("%.1f" % v for v in vals), max(vals), time.time() - t0), flush=True)
