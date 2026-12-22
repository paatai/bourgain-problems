"""Binary trees (audit of PART2.md): cell [u,u+l] with the point x in its centre, one gap on each side at distance a*l from x
with the length eta*l, and the two free outer pieces are the next cells. J levels, 2^J - 1 points, 2 gaps per point.
Does C stay bounded as J grows while delta is constant?  usage: a eta functions levels seconds
"""
import numpy as np, sys, time
from lp_core import metric
from lp_tree import Solver


def binary(J, al, eta, rng, jitter=0.05):
    xs, a, h, lev = [], [], [], []
    st = [(0.0, 1.0, 1)]
    while st:
        u, l, j = st.pop(0)
        x = u + l * 0.5; xs.append(x); lev.append(j)
        s1 = 1 + jitter * (rng.random() - .5); s2 = 1 + jitter * (rng.random() - .5)
        g = eta * l
        a += [x + al * l * s1, x - al * l * s2 - g]; h += [g, g]
        if j < J:
            st.append((x + al * l * s1 + g, u + l - (x + al * l * s1 + g), j + 1))
            st.append((u, x - al * l * s2 - g - u, j + 1))
    a += [-1.5, 1.5]; h += [1.0, 1.0]
    return np.array(xs), np.array(a), np.array(h), np.array(lev)


if __name__ == "__main__":
    al, eta = float(sys.argv[1]), float(sys.argv[2]); np_ = int(sys.argv[3]); Js = [int(v) for v in sys.argv[4].split(",")]
    tl = float(sys.argv[5])
    print(f"binary tree a={al} eta={eta} functions per gap={np_}")
    print("levels   n  gaps  delta  4pi/delta  C(random)  C(level sign)  C(order sign)  C(greedy)  LP 1/s   time")
    for J in Js:
        rng = np.random.default_rng(5)
        xs, a, h, lev = binary(J, al, eta, rng)
        D, H = metric(a, h, xs); n = len(xs)
        delta = min(D.min() if n > 1 else np.inf, 2 * H.min())
        t0 = time.time(); S = Solver(a, h, xs, np_)
        res = {}
        order = np.argsort(np.argsort(xs))
        starts = {"rand": rng.choice([-1.0, 1.0], n), "lev": (-1.0) ** lev, "ord": (-1.0) ** order}
        best = None
        for name, s0 in starts.items():
            for k, s in enumerate(s0): S.set_sign(k, s)
            q = S.solve(); res[name] = q[1] if q else np.nan
            b = S.search(list(s0), tmax=tl / 3)
            if b and (best is None or b[2] > best[2]): best = b
        print("%4d   %4d  %4d  %6.3f  %7.2f   %8.2f     %8.2f      %8.2f     %8.2f  %8.2f   %.0fs" % (J, n, len(a), delta, 4 * np.pi / delta,
              res["rand"], res["lev"], res["ord"], best[0], best[2], time.time() - t0), flush=True)
