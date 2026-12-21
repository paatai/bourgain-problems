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


def is_prime_64(n):
    """Deterministic Miller-Rabin; the first 12 prime bases suffice for n < 3.3e24."""
    if n < 2:
        return False
    bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in bases:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def main():
    print(f"P = 2^61 - 1 = {P} is prime: {is_prime_64(P)}")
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
    spot_checks(b, c)


def Q_modp(l, r, b, c, fact):
    """Q_{l,r}(b/c) / Q_{r,r}(b/c) mod P from the closed formula (factorials mod P)."""
    n = l - r
    M = n // 2
    y = b * pow(c, P - 2, P) % P
    s = 0
    for k in range(M + 1):
        a = fact[2*l - 2*k] * pow(fact[k] * fact[l - k] % P * fact[n - 2*k] % P, P - 2, P) % P
        s = (s + (-1)**k * a * pow(y, M - k, P)) % P
    qrr = fact[2*r] * pow(fact[r], P - 2, P) % P
    return s * pow(qrr, P - 2, P) % P


def spot_checks(b, c, L=200000, rs=(0, 1, 2, 7, 1000, 31337, 99999), per_r=6, seed=1):
    """Compare the recurrence values (census_modp spot mode) with the closed formula at random l."""
    import random
    rnd = random.Random(seed)
    fact = [1] * (2*L + 1)
    for i in range(1, 2*L + 1):
        fact[i] = fact[i - 1] * i % P
    bad = tot = 0
    for r in rs:
        out = subprocess.run(['./census_modp', str(b), str(c), str(L), '-1', str(r)],
                             capture_output=True, text=True, check=True).stdout.split('\n')
        vals = {}
        for line in out:
            if line.startswith('VAL'):
                _, l, rr, v = line.split()
                vals[int(l)] = int(v)
        ls = sorted(rnd.sample(range(r, L + 1), per_r)) + [L]
        for l in ls:
            tot += 1
            if vals[l] != Q_modp(l, r, b, c, fact):
                bad += 1
    print(f"spot checks (recurrence vs closed formula mod P, l up to {L}): {tot} pairs, mismatches: {bad}")


if __name__ == '__main__':
    main()
