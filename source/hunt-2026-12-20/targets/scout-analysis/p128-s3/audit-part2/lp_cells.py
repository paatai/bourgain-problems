"""Nested 'resonant' cells (audit of PART2.md).  A cell [u,u+l] has ONE gap (u,u+g l) and n points u + g l + (1-g) l q^k, k = 0..n-1 (geometric
sequence towards the end of the gap: the configuration with large constants for given delta).  In each interval between two
consecutive points of the sequence sits a smaller cell of the same kind (fraction fr of the interval, centred or mirrored), J levels.
If the large constant of one cell compounded over the levels, C would grow like C_1^J with delta fixed.  Theorem C forbids this.
usage: n q g fr functions-per-gap levels seconds
"""
import numpy as np, sys, time
import lp_core
from lp_core import metric
from lp_tree import Solver


def cells(J, n, q, g, fr, mirror=True):
    xs, a, h, lev = [], [], [], []; st = [(0.0, 1.0, 1, 1)]
    while st:
        u, l, j, s = st.pop(0)                             # s = +1: gap at the left end, -1: mirrored
        f = (lambda t: u + l * t) if s > 0 else (lambda t: u + l * (1 - t))
        A = sorted((f(0.0), f(g))); a.append(A[0]); h.append(A[1] - A[0])
        P = [g + (1 - g) * q ** k for k in range(n)]
        for p in P: xs.append(f(p)); lev.append(j)
        if j < J:
            for k in range(n - 1):
                lo, hi = sorted((f(P[k + 1]), f(P[k]))); w = (hi - lo) * fr; st.append((lo + (hi - lo - w) / 2, w, j + 1, -s if mirror else s))
    return np.array(xs), np.array(a), np.array(h), np.array(lev)


if __name__ == "__main__":
    n = int(sys.argv[1]); q, g, fr = (float(v) for v in sys.argv[2:5]); np_ = int(sys.argv[5]); Js = [int(v) for v in sys.argv[6].split(",")]; tl = float(sys.argv[7])
    lp_core.NG = max(11, 2 * np_ + 3)
    print("nested cells: n=%d points per cell, q=%g, gap %g, subcell fraction %g, %d functions per gap" % (n, q, g, fr, np_))
    print("levels points gaps  delta  4pi/delta | LP 1/s: alternating in space, by level*index, random (best of 5), greedy | overshoot, time")
    for J in Js:
        rng = np.random.default_rng(1); xs, a, h, lev = cells(J, n, q, g, fr); N = len(xs)
        D, H = metric(a, h, xs); delta = min(D.min() if N > 1 else np.inf, 2 * H.min()); t0 = time.time(); S = Solver(a, h, xs, np_)
        def val(sg):
            for k, s in enumerate(sg): S.set_sign(k, float(s))
            r = S.solve(); return (1 / r[0], r[4]) if r and r[0] > 0 else (np.nan, np.nan)
        o = np.argsort(np.argsort(xs)); alt = (-1.0) ** o; idx = np.array([k % n for k in range(N)]); la = (-1.0) ** (idx + lev)
        v1, v2 = val(alt), val(la); vr = max([val(rng.choice([-1, 1], N)) for _ in range(5)], key=lambda t: t[0] if np.isfinite(t[0]) else 0); best = None
        for s0 in (alt, la, rng.choice([-1.0, 1.0], N)):
            b = S.search(list(s0), tmax=tl / 3)
            if b and (best is None or b[2] > best[2]): best = b
        print("%3d  %5d %5d  %6.3f  %6.2f  |  %.2f  %.2f  %.2f  %.2f  | %.2f  %.0fs" % (J, N, len(a), delta, 4 * np.pi / delta, v1[0], v2[0], vr[0], best[2] if best else np.nan, best[3] if best else np.nan, time.time() - t0), flush=True)
