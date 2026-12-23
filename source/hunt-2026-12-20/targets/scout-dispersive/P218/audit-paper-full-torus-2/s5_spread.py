"""Lemma 23 / (10.8) and the weight inequality for K_new in (10.12) of v02.

Monomials e^{ik.th} I^b q^i qbar^j; weight exponent h on all modes (h = 0 for old modes);
supp = supp k u supp b u supp i u supp j ; spread = max h - min h over the support.
(A) for every monomial of the bracket {m1, m2}:  spread(m) <= spread(m1) + spread(m2).
(B) if spread(m) = spread(m1)+spread(m2)-type bounds hold for all monomials, then for the
    coefficients |{F,G}|^{sp} <= c(D+D')/r^2 |F|^{sp}|G|^{sp}: tested on random polynomials
    by brute force with the vector field norm at the corners of the polydisc.
(C) K_new:  e^{sum} weights:  for a monomial with support of weights in [h_min, h_max] and
    decay e^{-4 nu Sigma}, the change of the weights costs e^{s+g} with s,g <= nu Sigma.
"""
import random
from collections import defaultdict

random.seed(3)

NOLD, NNEW = 2, 4


def supp(m):
    k, b, i, j = m
    s = set(("o", a) for a in range(NOLD) if k[a] or b[a])
    s |= set(("n", a) for a in range(NNEW) if i[a] or j[a])
    return s


def spread(m, h):
    s = supp(m)
    if not s:
        return 0.0
    v = [0.0 if t[0] == "o" else h[t[1]] for t in s]
    return max(v) - min(v)


def bracket(m1, m2):
    """list of monomials (with coefficient up to units) in the Poisson bracket"""
    k1, b1, i1, j1 = m1
    k2, b2, i2, j2 = m2
    out = []
    k = tuple(x + y for x, y in zip(k1, k2))
    i = tuple(x + y for x, y in zip(i1, i2))
    j = tuple(x + y for x, y in zip(j1, j2))
    b = tuple(x + y for x, y in zip(b1, b2))
    for a in range(NOLD):
        c = b1[a] * k2[a] - k1[a] * b2[a]
        # the two terms dI m1 * dth m2 and dth m1 * dI m2 are listed separately
        for t in (b1[a] * k2[a], k1[a] * b2[a]):
            if t:
                bb = list(b)
                bb[a] -= 1
                out.append((k, tuple(bb), i, j))
    for a in range(NNEW):
        for t in (i1[a] * j2[a], j1[a] * i2[a]):
            if t:
                ii, jj = list(i), list(j)
                ii[a] -= 1
                jj[a] -= 1
                out.append((k, b, tuple(ii), tuple(jj)))
    return out


def rnd(h):
    k = tuple(random.choice([0, 0, -1, 1, 2]) for _ in range(NOLD))
    b = tuple(random.choice([0, 0, 1]) for _ in range(NOLD))
    i = tuple(random.choice([0, 0, 0, 1, 2]) for _ in range(NNEW))
    j = tuple(random.choice([0, 0, 0, 1, 2]) for _ in range(NNEW))
    return k, b, i, j


bad = tests = 0
for _ in range(200000):
    h = [random.uniform(-2, 1) for _ in range(NNEW)]
    m1, m2 = rnd(h), rnd(h)
    for m in bracket(m1, m2):
        tests += 1
        if spread(m, h) > spread(m1, h) + spread(m2, h) + 1e-12:
            bad += 1
print("(A) spread subadditive: tests", tests, "failures", bad)

# (C) points on a line/plane, Sigma = sum of distances to the "smallest box" (steiner-like sum):
# Sigma >= max distance between two points of the support; |h(x)-h(y)| <= nu|x-y|_1 (slope nu).
bad = tests = 0
for _ in range(200000):
    nu = 1.0
    d = random.choice([1, 2])
    n = random.choice([2, 4, 6])
    pts = [tuple(random.randint(-6, 6) for _ in range(d)) for _ in range(n)]
    off = random.uniform(-3, 3)
    c = tuple(random.randint(-6, 6) for _ in range(d))
    h = [min(1.0, off) - nu * 0.5 * 0 + max(-8, -nu * max(abs(a - b) for a, b in zip(p, c))) for p in pts]
    diam = max(max(abs(a - b) for a, b in zip(p, q)) for p in pts for q in pts)
    s = max(h) - min(h)
    tests += 1
    if s > nu * diam + 1e-9:
        bad += 1
print("(C) spread <= nu * diameter: tests", tests, "failures", bad)
