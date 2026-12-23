"""Lemma 20 of v02 (divided differences): exact and numerical tests.

(a) product rule with the order of the points as in the paper, exact rationals;
(b) bound for 1/F, random F on random finite sets (all ordered tuples);
(c) values for monomials;
(d) measure bound: polynomials t -> prod (t - c_i) scaled, sets {|F| <= delta}, also unions
    of small intervals; compares the true measure with the bound of the lemma.
"""
from fractions import Fraction as Fr
from itertools import permutations
import random
import numpy as np

random.seed(7)
rng = np.random.default_rng(7)


def dd(F, ts):
    """F: dict point -> value; ts tuple of different points."""
    if len(ts) == 1:
        return F[ts[0]]
    return (dd(F, ts[1:]) - dd(F, ts[:-1])) / (ts[-1] - ts[0])


# (a)
bad = 0
cnt = 0
for _ in range(60):
    pts = random.sample([Fr(k, 97) + 1 for k in range(98)], 5)
    A = {t: Fr(random.randint(-20, 20), 7) for t in pts}
    B = {t: Fr(random.randint(-20, 20), 11) for t in pts}
    AB = {t: A[t] * B[t] for t in pts}
    for i in range(5):
        ts = tuple(pts[: i + 1])
        lhs = dd(AB, ts)
        rhs = sum(dd(A, ts[: h + 1]) * dd(B, ts[h:]) for h in range(i + 1))
        cnt += 1
        bad += lhs != rhs
print("(a) product rule: tests", cnt, "failures", bad)


def star(F, p):
    """second entry of (10.5) for one variable, and sup + Lip"""
    pts = list(F)
    s = 0.0
    for i in range(p + 1):
        s += max(abs(dd(F, ts)) for ts in permutations(pts, i + 1))
    lip = max(abs((F[a] - F[b]) / (a - b)) for a in pts for b in pts if a != b)
    return max(s, max(abs(v) for v in F.values()) + lip)


# submultiplicativity and (b)
worst_sub = 0
worst_inv = 0
for p in (1, 2, 3):
    for _ in range(120):
        m = p + 2 + (_ % 2)
        pts = [float(t) for t in 1 + np.sort(rng.random(m))]
        if min(np.diff(pts)) < 1e-3:
            continue
        A = {t: float(rng.normal()) for t in pts}
        B = {t: float(rng.normal()) for t in pts}
        AB = {t: A[t] * B[t] for t in pts}
        worst_sub = max(worst_sub, star(AB, p) / (star(A, p) * star(B, p)))
        a = max(1 / abs(v) for v in A.values())
        inv = {t: 1 / A[t] for t in pts}
        worst_inv = max(worst_inv, star(inv, p) / (a * (1 + a * star(A, p)) ** p))
print("(a) max |FG|*/(|F|*|G|*) =", round(worst_sub, 4), " (b) max quotient =", round(worst_inv, 4), "(both must be <= 1)")

# (c): sum over h of sup of the h-th divided difference of t^i on [1,2] is 3^i (sup attained at 2,...,2)
from math import comb
for i in range(1, 9):
    assert sum(comb(i, h) * 2 ** (i - h) for h in range(i + 1)) == 3 ** i
print("(c) 3^i ok")

# (d)
worst = 0
for p in (1, 2, 3, 4, 5):
    grid = np.linspace(1, 2, 400001)
    for trial in range(200):
        roots = 1 + rng.random(p)
        if trial % 4 == 0:   # Chebyshev zeros on a small interval: extremal for one interval
            w = 10 ** (-rng.uniform(0, 2))
            c = 1 + w / 2 + (1 - w) * rng.random()
            roots = c + w / 2 * np.cos((2 * np.arange(1, p + 1) - 1) * np.pi / (2 * p))
        F = np.prod(grid[:, None] - roots[None, :], axis=1)   # p-th divided difference = 1
        delta = 10 ** (-rng.uniform(1, 6))
        meas = np.mean(np.abs(F) <= delta)
        bound = (2 * p + 1) * ((p + 1) * delta) ** (1 / p)
        worst = max(worst, meas / bound)
print("(d) max measure/bound =", round(worst, 4), "(must be <= 1)")
