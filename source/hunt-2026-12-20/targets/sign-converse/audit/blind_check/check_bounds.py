#!/usr/bin/env python3
"""Exact big-integer sanity checks of the inequalities used for Statements 2(ii) and 3."""
from math import comb


def lower_ok(D):
    # 2^(k-1)(k+2) > (D/4) log2(2D)  <=>  2^(2^(k+1)(k+2)) > (2D)^D, where 2^k <= D < 2^(k+1)
    k = D.bit_length() - 1
    return 2 ** (2 ** (k + 1) * (k + 2)) > (2 * D) ** D


def cells(N, D):
    return sum(comb(N, i) for i in range(D + 1))


def largest_n(D):
    """Largest n with 2^n <= cells(n(2D-1), D), scanned up to the claimed bound 6 D log2(2D) + 5."""
    top = 6 * D * (2 * D).bit_length() + 5
    best = 0
    for n in range(1, top + 1):
        if 2**n <= cells(n * (2 * D - 1), D):
            best = n
    return best


assert all(lower_ok(D) for D in range(1, 1025))
print("2(ii): 2^(k-1)(k+2) > (D/4)log2(2D) verified exactly for 1 <= D <= 1024")

rows = []
for D in range(1, 33):
    n = largest_n(D)
    assert 2**n < (2 * D) ** (6 * D), D  # n < 6 D log2(2D)
    rows.append((D, n))
print("3: largest n allowed by the cell count, all < 6 D log2(2D), for 1 <= D <= 32:")
print("  ", rows)
