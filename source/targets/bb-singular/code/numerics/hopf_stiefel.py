#!/usr/bin/env python3
"""Hopf-Stiefel numbers  n o n = min{k : C(k,i) even for all integers i with k-n < i < n},  n <= 40.

Three independent computations (all exact integer arithmetic):
 (1) definition with exact binomial coefficients (math.comb);
 (2) Lucas' theorem: C(k,i) is odd iff (i & k) == i;
 (3) closed form n o n = 2^ceil(log2 n).  Proof: (x+y)^(2^m) = x^(2^m) + y^(2^m) = 0 in
     F_2[x,y]/(x^n, y^n) when 2^m >= n, so n o n <= 2^ceil(log2 n); conversely if 2^m < n <= 2^(m+1)
     and n <= k < 2^(m+1), then i = 2^m satisfies k-n < i < n and the bit 2^m is set in k, so C(k,2^m) is odd.
Also prints the resulting lower bound  r(n) >= max(n+1, n o n)  (r(n) >= n#n >= n o n by Hopf-Stiefel;
r(n) >= n+1 since an n-dimensional (N)-space contains no nonzero singular matrix), the Bourgain-Brezis
upper bound 2n-1, and the upper bounds certified in this directory (certs/r_n*.json).
"""
import glob
import json
import os
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


def hs_def(r, s):
    k = 1
    while True:
        if all(comb(k, i) % 2 == 0 for i in range(max(k - r + 1, 0), s)):
            return k
        k += 1


def hs_lucas(r, s):
    k = 1
    while True:
        if all((i & k) != i for i in range(max(k - r + 1, 0), s)):
            return k
        k += 1


def hs_closed(n):
    return 1 << (n - 1).bit_length()


def main():
    cert = {}
    for p in glob.glob(os.path.join(HERE, "certs", "r_n*.json")):
        c = json.load(open(p))
        cert[c["n"]] = c["r"]
    print("  n | n o n (def) | (Lucas) | 2^ceil(log2 n) | lower bound max(n+1, n o n) | BB upper 2n-1 | certified upper")
    allok = True
    for n in range(2, 41):
        a, b, c = hs_def(n, n), hs_lucas(n, n), hs_closed(n)
        ok = a == b == c
        allok &= ok
        lb = max(n + 1, a)
        up = cert.get(n)
        print(" %2d | %11d | %7d | %14d | %27d | %13d | %s%s"
              % (n, a, b, c, lb, 2 * n - 1, "-" if up is None else "%d%s" % (up, "  (= lower bound)" if up == lb else ""),
                 "" if ok else "   MISMATCH"))
    print("all three computations agree for 2 <= n <= 40:", allok)


if __name__ == "__main__":
    main()
