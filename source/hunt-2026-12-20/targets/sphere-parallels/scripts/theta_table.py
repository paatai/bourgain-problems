#!/usr/bin/env python3
"""Rigorous small-range bounds for theta(x) = sum_{p <= x} log p, for 1 <= x <= X = 3 594 641.

Each log p is enclosed by integers lo_p <= 2^40 log p <= hi_p (mpmath interval arithmetic at 100
bits, then floor/ceil with one unit of slack); theta is enclosed by the partial sums of lo_p and
hi_p (exact integer arithmetic).  Certified (exact integer comparisons):
  (T1)  theta(x) < x for all 1 <= x <= X;
  (T2)  x - theta(x) <= C(x_min) sqrt(x) for all x_min <= x <= X, for the rational constants C(x_min)
        printed below.
Since theta is constant on [p_k, p_{k+1}) and (x - a)/sqrt(x) is increasing in x for a >= 0, the
supremum of (x - theta(x))/sqrt(x) over [p_k, p_{k+1}) is (p_{k+1} - theta(p_k))/sqrt(p_{k+1}).
Usage: python3 theta_table.py
"""
from fractions import Fraction
from mpmath import iv, mpf
import numpy as np

X = 3594641
SC = 2**40
iv.prec = 100


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i*i::i] = False
    return np.nonzero(s)[0]


def main():
    ps = [int(p) for p in primes_upto(X + 200)]
    ps_in = [p for p in ps if p <= X]
    p_after = ps[len(ps_in)]          # first prime > X
    lo_cum, hi_cum = [], []
    slo = shi = 0
    for p in ps_in:
        L = iv.log(iv.mpf(p)) * SC
        lo = int(mpf(L.a._mpi_[0])) - 1          # int() truncates; endpoints are positive
        hi = int(mpf(L.b._mpi_[1])) + 2
        slo += lo
        shi += hi
        lo_cum.append(slo)
        hi_cum.append(shi)
    # (T1): theta(p_k) < p_k at every prime p_k <= X; between primes theta is constant and x grows.
    t1 = all(hi_cum[k] < ps_in[k] * SC for k in range(len(ps_in)))
    print(f"X = {X}; primes <= X: {len(ps_in)}; first prime > X: {p_after}")
    print(f"(T1) theta(x) < x for all 1 <= x <= X: {t1}")
    # (T2): candidate C(x_min) via floats, then exact certification.
    # sup over [p_k, p_{k+1}) is at x -> p_{k+1}; the last piece is [p_last, X].
    right = ps_in[1:] + [X]                  # right end of the piece starting at p_k
    sups = []
    for k in range(len(ps_in)):
        x = right[k]
        sups.append((x, (x - lo_cum[k] / SC) / x**0.5, k))
    print("x_min      C(x_min) certified   (max of (x - theta(x))/sqrt(x) over x_min <= x <= X)")
    for x_min in [2, 100, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000]:
        # piece [p_k, right_k) meets [x_min, X] iff right_k > x_min (or the last piece)
        cand = max(v for (x, v, k) in sups if x > x_min)
        C = Fraction(int(cand * 10**6) + 2, 10**6)
        ok = True
        for (x, v, k) in sups:
            if x <= x_min:
                continue
            num = x * SC - lo_cum[k]             # 2^40 * (x - theta_lo) >= 2^40 (x - theta)
            if num > 0 and Fraction(num * num, 1) > C * C * x * SC * SC:
                ok = False
                break
        print(f"{x_min:7d}    {float(C):.6f}   {ok}")
    # where the maximum is attained (for the record)
    for x_min in [2, 1000]:
        best = max((s for s in sups if s[0] > x_min), key=lambda s: s[1])
        print(f"x_min={x_min}: max attained as x -> {best[0]}- (value {best[1]:.6f})")
    print("Dusart (arXiv:1002.0442v1, Thm 'th:eta_k', k=2): |theta(x)-x| < 0.2 x/ln^2 x for x >= 3594641;")
    import math
    print(f"  so for x >= X: |theta(x) - x| < eps*x with eps = 0.2/ln^2(X) = {0.2/math.log(X)**2:.8f}")


if __name__ == '__main__':
    main()
