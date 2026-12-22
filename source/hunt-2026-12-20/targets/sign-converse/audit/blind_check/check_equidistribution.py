#!/usr/bin/env python3
"""Exact grid test of  mu(pattern) = 2^(-|F|)  for D = 2, 4.

Grid: x_i = (a_i + 3^i / 3^D) / M, 0 <= a_i < 2M, theta = pi x.  For f in {-1,0,1}^D, f != 0,
|sum f_i 3^i| is between 1 and (3^D - 1)/2, so <f, x> is never an integer.
"""
from collections import Counter
from itertools import product

from check_doubling import double_set, pattern_int

E, r = [(1,)], 1
for D, M in ((2, 2), (2, 6), (4, 4), (4, 8)):
    while r < D:
        E, r = double_set(E, r), 2 * r
    N = 3**D
    cnt = Counter(
        pattern_int(E, tuple(N * a[i] + 3**i for i in range(D)), N * M)
        for a in product(range(2 * M), repeat=D)
    )
    assert None not in cnt
    print(f"D={D} M={M}: grid points {(2 * M) ** D}, patterns {len(cnt)} of {1 << len(E)},",
          "points per pattern", sorted(set(cnt.values())))
