"""Exact checks for the two unnumbered remarks of the paper (not used in its proofs).

(1) Explicit configuration: X = {+-1, +-r}, Y = {+-m}, m = (r^2-3)/2, N = m+2, x_0 = -1, x_1 = r, x_2 = -r.
    For odd r >= 7 conditions (C1) and (C2) of the paper are tested by enumeration of all 5-tuples:
    (C1) at least five of n_1,...,n_5,n in X  =>  all six in X and {|n_1|,|n_3|,|n_5|} = {|n_2|,|n_4|,|n|};
    (C2) exactly one entry in Y, four in X, ending at N  =>  one of the six tuples with n_2 = n_4 = x_0.
(2) Coefficients: c = 1/(2CD) - 1/(2AD) + 1/(2AB) = Omega/(4ABCD), with A = n-n_1, B = n_1-n_2, C = n_5-n_4,
    D = n-n_5, as an identity of rational functions, and c = 0 for all non-trivial resonances in a box.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt

import sympy as sp


def check_config(r):
    X = (1, -1, r, -r)
    m = (r * r - 3) // 2
    N = m + 2
    Xs = set(X)
    bad1 = 0
    # (C1), the exceptional element is n (the case of an exceptional n_2 or n_4 is the same by symmetry,
    # the case of an exceptional n_1, n_3 or n_5 follows by exchanging the two triples)
    for t in product(X, repeat=5):
        n = t[0] - t[1] + t[2] - t[3] + t[4]
        sq = t[0] ** 2 - t[1] ** 2 + t[2] ** 2 - t[3] ** 2 + t[4] ** 2
        if sq == n * n:
            same = Counter(map(abs, (t[0], t[2], t[4]))) == Counter(map(abs, (t[1], t[3], n)))
            if n not in Xs or not same:
                bad1 += 1
    # (C2)
    found = set()
    for pos in range(5):
        for y in (m, -m):
            for rest in product(X, repeat=4):
                t = list(rest[:pos]) + [y] + list(rest[pos:])
                if t[0] - t[1] + t[2] - t[3] + t[4] != N:
                    continue
                if t[0] ** 2 - t[1] ** 2 + t[2] ** 2 - t[3] ** 2 + t[4] ** 2 == N * N:
                    found.add(tuple(t))
    want = set()
    for a, b, c in ((m, r, -r), (m, -r, r), (r, m, -r), (-r, m, r), (r, -r, m), (-r, r, m)):
        want.add((a, -1, b, -1, c))
    return bad1, found == want


def main():
    good, fail = [], []
    for r in range(3, 402, 2):
        b, ok = check_config(r)
        (good if b == 0 and ok else fail).append(r)
    print("explicit configuration: (C1) and (C2) hold for odd r in", good[0], "...", good[-1],
          "(%d values); they fail for" % len(good), fail)

    A, B, C, D, n = sp.symbols("A B C D n")
    n1, n5 = n - A, n - D
    n2, n4 = n1 - B, n5 - C
    n3 = n - n1 + n2 + n4 - n5
    Om = sp.expand(n**2 - n1**2 + n2**2 - n3**2 + n4**2 - n5**2)
    print("Omega - 2(AB-BC+CD) =", sp.expand(Om - 2 * (A * B - B * C + C * D)))
    c = 1 / (2 * C * D) - 1 / (2 * A * D) + 1 / (2 * A * B)
    print("c - Omega/(4ABCD) =", sp.simplify(c - Om / (4 * A * B * C * D)))

    # direct evaluation of the three sums for all non-trivial resonances with |n_i| <= L, n arbitrary
    L, count, bad = 9, 0, 0
    rng = range(-L, L + 1)
    for t in product(rng, repeat=5):
        n0 = t[0] - t[1] + t[2] - t[3] + t[4]
        if t[0] ** 2 - t[1] ** 2 + t[2] ** 2 - t[3] ** 2 + t[4] ** 2 != n0 * n0:
            continue
        if {t[0], t[2], t[4]} & {t[1], t[3], n0}:
            continue
        count += 1
        val = Fraction(0)
        p = t[0] - t[1] + t[2]           # Q_{n_1'}, tuple (p, n_4, n_5)
        val += Fraction(1, 2 * (n0 - p) * (n0 - t[4]))
        val -= Fraction(1, 2 * (n0 - t[0]) * (n0 - t[4]))   # conj Q_{n_2'}, tuple (n_1, n_2-n_3+n_4, n_5)
        p = t[2] - t[3] + t[4]           # Q_{n_3'}, tuple (n_1, n_2, p)
        val += Fraction(1, 2 * (n0 - t[0]) * (n0 - p))
        bad += val != 0
    print("non-trivial resonant 5-tuples with |n_i| <= %d: %d, coefficient c != 0: %d" % (L, count, bad))


if __name__ == "__main__":
    main()
