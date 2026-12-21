#!/usr/bin/env python3
"""Cross-check of census_modp.c against exact arithmetic.

For l <= D (default 40), all r, and y0 = b/c, compute Q_{l,r}(y0) / Q_{r,r} exactly from the closed
formula a_k = (2l-2k)!/(k!(l-k)!(n-2k)!) and compare its residue mod p = 2^61-1 with the "VAL" lines
printed by `census_modp b c D D`.  Also lists the exact zeros (l, r) with l <= D.
Usage: python3 census_check.py b c [D]
"""
import sys
import subprocess
from fractions import Fraction
from math import factorial

P = 2**61 - 1


def Q_exact(l, r, y):
    n = l - r
    M = n // 2
    s = Fraction(0)
    for k in range(M + 1):
        a = factorial(2*l - 2*k) // (factorial(k) * factorial(l - k) * factorial(n - 2*k))
        s += (-1)**k * a * y**(M - k)
    return s


def main():
    b, c = int(sys.argv[1]), int(sys.argv[2])
    D = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    y = Fraction(b, c)
    out = subprocess.run(['./census_modp', str(b), str(c), str(D), str(D)],
                         capture_output=True, text=True, check=True).stdout.split('\n')
    vals = {}
    for line in out:
        if line.startswith('VAL'):
            _, l, r, v = line.split()
            vals[(int(l), int(r))] = int(v)
    bad = 0
    zeros = []
    for l in range(D + 1):
        for r in range(l + 1):
            q = Q_exact(l, r, y) / Q_exact(r, r, y)
            if q == 0:
                zeros.append((l, r))
            res = q.numerator % P * pow(q.denominator % P, P - 2, P) % P
            if vals.get((l, r)) != res:
                bad += 1
    print(f"y0={b}/{c}, l<={D}: {len(vals)} residues compared, mismatches: {bad}")
    print(f"exact zeros (l, r) with l<={D}: {zeros}")


if __name__ == '__main__':
    main()
