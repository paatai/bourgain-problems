"""Exact computations for finite sets A of positive integers (characters of the circle).

patterns(A): the set V(A) of sign patterns of (sin(2 pi a y))_{a in A}, y in [0,1) generic.
    Exact: breakpoints y = k/(2a) are handled as reduced fractions (integer arithmetic only);
    a pattern is a bitmask, bit j set iff sin(2 pi a_j y) < 0.
subset_sum_counts(A): dict g -> r(g) = #{S : sum_S a = g}.
Q(A): collision probability sum_g r(g)^2 / 4^n as an exact Fraction
    (= P(sum X_j a_j = 0), X_j iid with P(0)=1/2, P(+-1)=1/4).
qi(A): largest quasi-independent (dissociated) subset, exact search.
"""
from fractions import Fraction
from math import gcd


def patterns(A):
    n = len(A)
    flips = {}
    for j, a in enumerate(A):
        q0 = 2 * a
        for k in range(1, q0):
            g = gcd(k, q0)
            key = (k // g, q0 // g)
            flips[key] = flips.get(key, 0) | (1 << j)
    keys = sorted(flips, key=lambda pq: pq[0] / pq[1])
    # exactness of the float sort: distinct reduced fractions with denominators <= 2 max(A)
    # differ by >= 1/(4 max(A)^2), far above double precision for max(A) < 10^6
    assert max(A) < 10 ** 6
    mask = 0
    seen = {0}
    for key in keys:
        mask ^= flips[key]
        seen.add(mask)
    return seen


def subset_sum_counts(A):
    r = {0: 1}
    for a in A:
        new = dict(r)
        for g, c in r.items():
            new[g + a] = new.get(g + a, 0) + c
        r = new
    return r


def Q(A):
    r = subset_sum_counts(A)
    return Fraction(sum(c * c for c in r.values()), 4 ** len(A))


def is_dissociated(S):
    sums = {0}
    for a in S:
        shifted = {s + a for s in sums}
        if shifted & sums:
            return False
        sums |= shifted
    return True


def qi(A):
    """Exact size of a largest dissociated subset (branch and bound)."""
    A = list(A)
    n = len(A)
    best = [0]

    def rec(i, chosen, sums):
        if len(chosen) + (n - i) <= best[0]:
            return
        if i == n:
            best[0] = max(best[0], len(chosen))
            return
        a = A[i]
        shifted = {s + a for s in sums}
        if not (shifted & sums):
            rec(i + 1, chosen + [a], sums | shifted)
        rec(i + 1, chosen, sums)

    rec(0, [], {0})
    return best[0]


if __name__ == "__main__":
    # sanity checks
    assert len(patterns([1, 2, 3])) == 8
    assert len(patterns([1, 2])) == 4
    assert len(patterns([1, 3])) == 4
    assert qi([1, 2, 3]) == 2
    print("ok", len(patterns([1, 2, 4, 8, 16])), qi([1, 2, 4, 8, 16]))
