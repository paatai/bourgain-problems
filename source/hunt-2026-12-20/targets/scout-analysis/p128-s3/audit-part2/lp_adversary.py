"""Adversarial search (audit of PART2.md): few points, few gaps, the geometry itself is optimized.
Maximize the LP interpolation constant C (worst sign pattern) subject to delta = min(min D, 2 min h) >= delta0.
Theorem C / inequality (1.1) predicts that C stays bounded by a function of delta0, for any number of points and gaps.
usage: n points, n gaps, functions per gap, delta0, seconds, seed
"""
import numpy as np, sys, time
from lp_core import interpolation_constant, metric


def ok(a, h, xs):
    o = np.argsort(a); e = a[o] + h[o]
    if np.any(a[o][1:] < e[:-1] - 1e-12) or np.any(h <= 0): return False
    for x in xs:
        g = np.minimum(np.abs(a - x), np.abs(a + h - x))
        if np.any((x > a) & (x < a + h)) or np.any(g < 0.02 * h): return False      # points stay a little away from the gaps
    d = np.diff(np.sort(xs))
    return len(xs) == 1 or d.min() > 1e-7


def value(a, h, xs, np_, d0):
    D, H = metric(a, h, xs)
    delta = min(D.min() if len(xs) > 1 else np.inf, 2 * H.min())
    if delta < 0.25 * d0: return 0, delta, None
    C, _, sig, allv, _, _ = interpolation_constant(a, h, xs, np_)
    if not np.isfinite(C): return 0, delta, None
    return C * min(1.0, delta / d0) ** 3, delta, sig


def start(n, m, rng):
    while True:
        xs = np.cumsum(10.0 ** rng.uniform(-3, 0, n)); xs -= xs[0]; a, h = [], []
        t = 0
        while len(a) < m and t < 400:
            t += 1
            x = xs[rng.integers(n)]; r = 10.0 ** rng.uniform(-4, .5); g = r * rng.uniform(.2, 3); s = rng.choice([-1, 1])
            A, G = (x + r, g) if s > 0 else (x - r - g, g)
            if ok(np.array(a + [A]), np.array(h + [G]), xs): a.append(A); h.append(G)
        if len(a) == m: return np.array(a), np.array(h), xs


def climb(n, m, np_, d0, tl, rng):
    t0 = time.time(); best = (0,)
    while time.time() - t0 < tl:
        a, h, xs = start(n, m, rng); v, de, sg = value(a, h, xs, np_, d0); stall = 0; step = .5
        while time.time() - t0 < tl and stall < 250:
            a1, h1, x1 = a.copy(), h.copy(), xs.copy(); k = rng.integers(4)
            if k == 0:
                i = rng.integers(m); dist = np.min(np.abs(np.concatenate([a[i] - xs, a[i] + h[i] - xs]))); a1[i] += step * rng.standard_normal() * dist
            elif k == 1: i = rng.integers(m); f = np.exp(step * rng.standard_normal()); a1[i] += h[i] * (1 - f) / 2; h1[i] *= f
            elif k == 2:
                i = rng.integers(n); dist = np.min(np.abs(np.concatenate([a - xs[i], a + h - xs[i]]))); x1[i] += step * rng.standard_normal() * dist
            else:                                      # move a gap to another place near a point
                i = rng.integers(m); x = xs[rng.integers(n)]; r = 10.0 ** rng.uniform(-4, .5); g = r * rng.uniform(.2, 3)
                a1[i], h1[i] = (x + r, g) if rng.random() < .5 else (x - r - g, g)
            if not ok(a1, h1, x1): continue
            v1, de1, sg1 = value(a1, h1, x1, np_, d0)
            if v1 > v: a, h, xs, v, de, sg, stall = a1, h1, x1, v1, de1, sg1, 0
            else:
                stall += 1
                if stall % 60 == 0: step *= .6
        if v > best[0]: best = (v, de, sg, a, h, xs)
    return best


if __name__ == "__main__":
    n, m, np_ = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); d0, tl, seed = float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
    b = climb(n, m, np_, d0, tl, np.random.default_rng(seed))
    v, de, sg, a, h, xs = b
    print("n=%d gaps=%d functions=%d delta0=%g: best objective %.2f, delta %.3f, 4pi/delta %.1f, signs %s" % (n, m, np_, d0, v, de, 4 * np.pi / de, sg))
    for q in (np_, 6, 8):
        C, dl, s, *_ = interpolation_constant(a, h, xs, q)
        print("   same geometry, %d functions per gap: C = %.2f" % (q, C))
    o = np.argsort(a)
    print("   points", np.array2string(np.sort(xs), precision=6), "\n   gaps", ", ".join("(%.6g,%.6g)" % (a[i], a[i] + h[i]) for i in o), flush=True)
