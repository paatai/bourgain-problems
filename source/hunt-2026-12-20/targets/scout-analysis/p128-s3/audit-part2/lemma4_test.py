"""Stress test of Lemma 4 (audit of PART2.md).

By linear duality on the tree of dyadic arcs (McShane extension for the tree metric with edge lengths m(Q)) Lemma 4 for all
signs and all measures lambda, mu is EQUIVALENT to the two-point statements
    d_tree(b,b')   >= c * int_G |f_b - f_b'|              (b != b' in B),
    d_tree(b,root) >= c * int_G dist(theta,E)(kappa_b' - 1/2),
with d_tree(b,b') = sum of m(Q) over the dyadic arcs that contain exactly one of the points, d_tree(b,root) = sum_{Q ni b} m(Q).
The script computes the minimal ratios on the circle for trees of points and random grids: they must stay bounded below
when the number of points and scales grows.
"""
import numpy as np, sys
from lp_tree import tree
from lp_binary import binary

TWO = 2 * np.pi


def circ(d):
    d = np.abs(d) % TWO
    return np.minimum(d, TWO - d)


def whitney(a, h, depth=12):
    """Whitney arcs (centre, length) of the gaps (a,a+h)"""
    c, w = [], []
    for j in range(1, depth + 1):
        L = h * 2.0 ** (-j - 1)
        c += [a + 1.5 * L, a + h - 1.5 * L]; w += [L, L]
    return np.concatenate(c), np.concatenate(w)


GN, GW = np.polynomial.legendre.leggauss(12)


def metric_circle(a, h, xs, depth=12):
    """int_G |f_b-f_b'| and int_G dist (kappa_b'-1/2) with G = union of the Whitney arcs"""
    th, we, di = [], [], []
    for j in range(1, depth + 1):
        L = h * 2.0 ** (-j - 1)
        t = L[:, None] * (1.5 + GN[None, :] / 2)          # distance from the end of the gap, in (L, 2L)
        w = L[:, None] * GW[None, :] / 2
        th += [(a[:, None] + t).ravel(), (a[:, None] + h[:, None] - t).ravel()]
        we += [w.ravel()] * 2; di += [t.ravel()] * 2
    th, we, di = map(np.concatenate, (th, we, di))
    f = np.array([di * 0.5 / np.sin((x - th) / 2) ** 2 for x in xs])
    H = (f - di[None, :] / 2) @ we
    n = len(xs); D = np.full((n, n), np.inf)
    for j in range(n):
        D[j, :j] = np.abs(f[j] - f[:j]) @ we; D[:j, j] = D[j, :j]
    return D, H


def tree_metric(xs, cW, wW, om, J):
    n = len(xs); m = np.zeros((J + 1, n)); idx = np.zeros((J + 1, n), dtype=object)
    pos = ((xs - om) % TWO) / TWO
    for j in range(J + 1):
        k = np.floor(pos * 2.0 ** j); L = TWO * 2.0 ** -j
        c = om + (k + .5) * L
        dd = circ(c[:, None] - cW[None, :])
        m[j] = L * ((wW ** 2)[None, :] / (wW[None, :] + L + dd) ** 3).sum(axis=1)
        idx[j] = k
    tail = np.cumsum(m[::-1], axis=0)[::-1]                # sum over generations >= j
    tail[:-1] += 0; root = tail[0] + m[-1]
    D = np.full((n, n), np.inf)
    for p in range(n):
        for q in range(p):
            j0 = int(np.argmax(np.array(idx[:, p] != idx[:, q], dtype=bool)))
            D[p, q] = D[q, p] = tail[j0, p] + tail[j0, q] + m[-1, p] + m[-1, q]
    return D, root, m


if __name__ == "__main__":
    print("family                      n  arcs  | min over 40 random grids of: d_tree/int|f_b-f_b'|, d_tree(root)/int dist(k-1/2), max m(Q)")
    rng = np.random.default_rng(11)
    cases = [("binary a=.1  J=%d" % J, binary(J, .1, .1, np.random.default_rng(5))) for J in (2, 3, 4, 5, 6)]
    cases += [("binary a=.05 J=%d" % J, binary(J, .05, .2, np.random.default_rng(5))) for J in (3, 5)]
    for lm in (3e-2, 5e-3, 1.7e-3):
        cases.append(("tree m=3 lmin=%.4f" % lm, tree(3, .25, lm, np.random.default_rng(5))))
    for name, t in cases:
        xs, a, h = np.asarray(t[0]) * .5, np.asarray(t[1]) * .5, np.asarray(t[2]) * .5       # the picture has size about 1/2 .. 2 on T
        cW, wW = whitney(a, h)
        Dm, Hm = metric_circle(a, h, xs)
        dmin = np.min(np.abs(xs[:, None] - cW[None, :]))
        J = int(np.ceil(np.log2(TWO / dmin))) + 7
        r1 = r2 = np.inf; mm = 0
        for _ in range(40):
            Dt, root, m = tree_metric(xs, cW, wW, rng.uniform(0, TWO), J)
            if len(xs) > 1: r1 = min(r1, np.min((Dt / Dm)[np.isfinite(Dm)]))
            r2 = min(r2, np.min(root / Hm)); mm = max(mm, m.max())
        print("%-24s %5d %5d  |  %.3f   %.3f   %.3f" % (name, len(xs), len(wW), r1, r2, mm), flush=True)
