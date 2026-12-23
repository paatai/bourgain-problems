"""Audit check A1 (P128, Lemma 3): exact rational arithmetic, own implementation on the circle R/Z.

Family O of disjoint arcs, greedy subfamily S (longest first, omega_i is taken iff the sum over the arcs taken before,
evaluated at its centre, is <= 1).  Checked exactly for every test point x:
    S(x) <= 13   and   S(x) >= min(1/128, T(x)/43).
Also recorded: the largest S(x), and the largest T(x)/S(x) among the points with S(x) < 1/128 (the proof gives 42.8).
"""
import random
import sys
from fractions import Fraction as Q

random.seed(20261222)


def dist(x, y):
    d = abs(x - y) % 1
    return min(d, 1 - d)


def rho(x, arc):
    s, L = arc
    if (x - s) % 1 <= L:
        return L
    return min(dist(x, s), dist(x, s + L)) + L


def term(x, arc):
    return (arc[1] / rho(x, arc)) ** 2


def select(arcs):
    arcs = sorted(arcs, key=lambda a: -a[1])
    chosen = []
    for a in arcs:
        c = a[0] + a[1] / 2
        if sum((term(c, b) for b in chosen), Q(0)) <= 1:
            chosen.append(a)
    return chosen


def disjoint(arcs):
    arcs = sorted(arcs)
    for (s, L), (t, _) in zip(arcs, arcs[1:]):
        if s + L > t:
            return False
    s, L = arcs[-1]
    return s + L <= 1 + arcs[0][0]


stats = dict(families=0, points=0, maxS=Q(0), maxratio=Q(0), minfrac=Q(1))


def check(arcs, extra=()):
    assert disjoint(arcs) and all(0 < a[1] <= Q(1, 2) for a in arcs)
    ch = select(arcs)
    xs = [a[0] for a in arcs] + [a[0] + a[1] for a in arcs] + [a[0] + a[1] / 2 for a in arcs] + list(extra)
    xs += [Q(random.randrange(1 << 20), 1 << 20) for _ in range(10)]
    for x in xs:
        S = sum((term(x, a) for a in ch), Q(0))
        T = sum((term(x, a) for a in arcs), Q(0))
        assert S <= 13, (S, x)
        assert S >= min(Q(1, 128), T / 43), (S, T, x)
        stats["maxS"] = max(stats["maxS"], S)
        if S < Q(1, 128):
            stats["maxratio"] = max(stats["maxratio"], T / S)
        stats["points"] += 1
    stats["families"] += 1
    stats["minfrac"] = min(stats["minfrac"], Q(len(ch), len(arcs)))


def whitney(gaps, depth):
    out = []
    for s, L in gaps:
        out.append((s + L / 4, L / 2))
        for n in range(1, depth):
            out.append((s + L / 2 ** (n + 2), L / 2 ** (n + 2)))
            out.append((s + L - L / 2 ** (n + 1), L / 2 ** (n + 2)))
    return out


def cantor(eps, s=Q(1, 10), L=Q(7, 10)):
    parts, gaps = [(s, L)], []
    for e in eps:
        new = []
        for a, l in parts:
            h = l * (1 - e) / 2
            gaps.append((a + h, l * e))
            new += [(a, h), (a + h + l * e, h)]
        parts = new
    return gaps, [p[0] for p in parts] + [p[0] + p[1] for p in parts]


def random_family(n):
    """random partition of the circle into arcs, some of them thrown away"""
    kind = random.randrange(3)
    if kind == 0:
        w = [Q(random.randrange(1, 1000), 1) for _ in range(n)]
    elif kind == 1:
        w = [Q(1, 2 ** random.randrange(0, 14)) for _ in range(n)]
    else:
        w = [Q(random.randrange(1, 9), 3 ** random.randrange(0, 9)) for _ in range(n)]
    tot, s, arcs = sum(w), Q(0), []
    for x in w:
        L = x / tot
        if random.random() < 0.75 and L <= Q(1, 2):
            arcs.append((s, L))
        s += L
    return arcs


for _ in range(60):
    fam = random_family(random.randrange(8, 45))
    if len(fam) >= 2:
        check(fam)

# equal adjacent arcs, geometric chains on one side and on both sides of a point, chains with a fine comb next to a long arc
check([(Q(i, 40), Q(1, 40)) for i in range(40)])
for r in (Q(1, 2), Q(2, 3), Q(9, 10)):
    one, a = [], Q(2, 5)
    for i in range(36):
        one.append((a * r, a * (1 - r)))
        a *= r
    check(one, [Q(0)])
    check([(s / 2, L / 2) for s, L in one] + [(1 - (s + L) / 2, L / 2) for s, L in one], [Q(0)])
for m in (8, 16, 32):
    comb = [(Q(0), Q(1, 8)), (Q(1, 8), Q(1, 8))] + [(Q(1, 4) + Q(i, 8 * m), Q(1, 8 * m)) for i in range(m)]
    check(comb, [Q(j, 16) for j in range(16)])
    # two long arcs with a comb between them (the comb is not selected near the middle), seen from far away
    L = Q(1, 64)
    comb = [(Q(0), L), (2 * L, L)] + [(L + L * Q(i, m), L * Q(1, m)) for i in range(m)]
    check(comb, [Q(j, 32) for j in range(32)])

# Whitney families of finite stages of Cantor sets
for eps in ([Q(1, 3)] * 4, [Q(1, 20)] * 4, [Q(1, 2), Q(1, 50), Q(1, 50), Q(1, 2)], [Q(1, 9), Q(1, 81), Q(1, 7)]):
    gaps, ends = cantor(eps)
    check(whitney(gaps, 5), ends)

# random local search for a bad family: maximise T/S at x = 0 subject to S < 1/128
best = Q(0)
for trial in range(25):
    L = Q(1, random.choice([24, 32, 48, 64]))
    far = Q(random.randrange(20, 48), 100)
    cells = random.randrange(3, 9)
    arcs, s = [], far
    for i in range(cells):
        k = random.choice([1, 1, 2, 3, 4, 6])
        for j in range(k):
            arcs.append((s, L / k))
            s += L / k
    ch = select(arcs)
    S = sum((term(Q(0), a) for a in ch), Q(0))
    T = sum((term(Q(0), a) for a in arcs), Q(0))
    if S < Q(1, 128):
        best = max(best, T / S)
    check(arcs, [Q(0)])

print("A1. Lemma 3, exact arithmetic: %d families, %d test points, no violation" % (stats["families"], stats["points"]))
print("    max S(x) = %.4f (bound 13);  max T/S where S < 1/128 = %.4f (bound 43);  smallest selected fraction = %.3f"
      % (float(stats["maxS"]), float(max(stats["maxratio"], best)), float(stats["minfrac"])))
sys.exit(0)
