#!/usr/bin/env python3
"""Growth of Lambda(M_y), M_y = product of the odd primes s <= y (squares of them for n = 3), from the closed forms that
exact_lambda.py verified by exact counting:

  even n:  sum_l |S_s(l)|^p = N^p + (N-1) ((s-1) s^{n/2-1})^p + (s^n - N) s^{(n/2-1)p},   N = s^{n-1} + chi (s-1) s^{n/2-1};
  n = 3 :  only the density factor N_{s^2}/s^4 = 1 + 1/s - 1/s^2 (a lower bound for Lambda(s^2)).

Printed: Lambda(M_y) and Lambda(M_y)/(log y)^c, c = 2/p for n >= 6, 3/2 for n = 4, 1 for n = 3.  log M_y = theta(y) ~ y (2y for n = 3),
and Remark R1 uses k <= 2 M_y^4.
"""
import math
import numpy as np


def primes(N):
    s = np.ones(N + 1, bool); s[:2] = False
    for i in range(2, int(N**0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


P = primes(10**7)[1:].astype(float)
ys = [10, 100, 1000, 10**4, 10**5, 10**6, 10**7]
print("n      c     " + "".join(f"y={y:<16g}" for y in ys))
for n in (3, 4, 6, 8, 10, 12):
    p = 2 * n / (n - 2)
    s = P
    if n == 3:
        L = np.log1p(1 / s - 1 / s**2); c = 1.0
    else:
        chi = np.where((s % 4 == 3) & ((n // 2) % 2 == 1), -1.0, 1.0)
        dens = 1 + chi * (s - 1) * s ** (-n / 2)
        N1 = dens  # N / s^{n-1}
        a = ((s - 1) * s ** (n / 2 - 1) / (dens * s ** (n - 1))) ** p * (dens * s ** (n - 1) - 1)
        b = (s ** (n / 2 - 1) / (dens * s ** (n - 1))) ** p * (s**n - dens * s ** (n - 1))
        L = (2 / p) * np.log1p(a + b) + np.log(dens)
        c = 1.5 if n == 4 else 2 / p
    cs = np.cumsum(L)
    row = []
    for y in ys:
        i = np.searchsorted(P, y, side="right") - 1
        v = math.exp(cs[i])
        row.append(f"{v:8.4f} ({v/math.log(y)**c:6.4f}) ")
    print(f"{n:<4d} {c:6.4f}  " + " ".join(row))
