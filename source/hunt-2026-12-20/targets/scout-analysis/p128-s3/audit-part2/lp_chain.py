"""Chains of nested cells: point x_k in the centre of cell I_k, m annuli with one gap per side, the next cell I_{k+1} is one of the
free pieces of an annulus of x_k. Many scales, few points: does C saturate in the depth K?   (audit of PART2.md)
which: list of (side, annulus, inner/outer) choices for the next cell; 'r' = random.
"""
import numpy as np, sys, time
from lp_core import metric
from lp_tree import Solver


def chain(K, m, eta, which, rng, jitter=0.1, b=1):
    xs, a, h, size = [], [], [], []
    u, l = 0.0, 1.0
    for k in range(K):
        x = u + l / 2; xs.append(x); size.append(l); free = []
        for side in (1, -1):
            for i in range(m):
                R = l / 2 * 2.0 ** -i; r0 = R / 2; g = eta * R
                pos = r0 + (R - r0 - g) * (0.5 + jitter * (rng.random() - .5) * 2)
                lo, hi = (x + pos, x + pos + g) if side > 0 else (x - pos - g, x - pos)
                a.append(lo); h.append(g)
                for io, (p, q) in enumerate(((r0, pos), (pos + g, R))):
                    free.append(((side, i, io), (x + p, q - p) if side > 0 else (x - q, q - p)))
        if which == "r":
            cand = [f for f in free if f[0][1] == 0]; u, l = cand[rng.integers(len(cand))][1]
        else:
            u, l = dict(free)[which]
    a += [-1.5, 1.5]; h += [1.0, 1.0]
    return np.array(xs), np.array(a), np.array(h), np.array(size)


if __name__ == "__main__":
    m = int(sys.argv[1]); eta = float(sys.argv[2]); np_ = int(sys.argv[3]); Ks = [int(v) for v in sys.argv[4].split(",")]
    which = sys.argv[5] if len(sys.argv) > 5 else "r"
    if which != "r": which = tuple(int(v) for v in which.split("/"))
    tl = float(sys.argv[6]) if len(sys.argv) > 6 else 60
    print(f"chain m={m} eta={eta} functions per gap={np_} next cell {which}")
    print("  K  gaps  smallest   delta  4pi/delta  C(altern.)  C(greedy)  LP 1/s   time")
    for K in Ks:
        rng = np.random.default_rng(3)
        xs, a, h, size = chain(K, m, eta, which, rng)
        D, H = metric(a, h, xs); n = len(xs)
        delta = min(D.min() if n > 1 else np.inf, 2 * H.min())
        t0 = time.time(); S = Solver(a, h, xs, np_)
        for k in range(n): S.set_sign(k, (-1.0) ** k)
        q = S.solve(); best = S.search([(-1.0) ** k for k in range(n)], tmax=tl)
        for t in range(3):
            b = S.search(list(rng.choice([-1.0, 1.0], n)), tmax=tl / 3)
            if b and (best is None or b[2] > best[2]): best = b
        print("%3d  %4d  %.1e  %6.3f   %7.2f   %8.2f   %8.2f  %8.2f   %.0fs   %s" % (K, len(a), size.min(), delta, 4 * np.pi / delta,
              q[1] if q else np.nan, best[0], best[2], time.time() - t0, "".join("+" if s > 0 else "-" for s in best[1])), flush=True)
