#!/usr/bin/env python3
"""Check the shape of the m != 0 dual a-sums: for prime p,
T(m,p) = p^{(n-1)/2} sum_{(a,p)=1} prod_j S(a,m_j,p) e(-lam a/p),  S(a,m,p) = p^{-1} sum_k e((a k^2 - m k)/p)  (BD's convention),
compared with  (mt/p) * 2 cos(2 pi * L * s / p)  when mt = |m|^2 = s^2  (expected coherent), and printed for mt non-square."""
import numpy as np, sys
def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1
def T(m, p, lam, n):
    k = np.arange(p)
    tot = 0j
    for a in range(1, p):
        prod = 1 + 0j
        for mj in m:
            prod *= np.exp(2j * np.pi * ((a * k * k - mj * k) % p) / p).sum() / p
        tot += prod * np.exp(-2j * np.pi * (a * lam % p) / p)
    return tot * p ** ((n - 1) / 2)
n, L = 9, 163
lam = L * L
primes = [p for p in range(167, 330) if all(p % d for d in range(2, int(p ** .5) + 1))][:12]
for m, s in [((1,) + (0,) * 8, 1), ((2,) + (0,) * 8, 2), ((1, 1, 1, 1) + (0,) * 5, 2), ((1, 1) + (0,) * 7, None)]:
    mt = sum(x * x for x in m)
    print('m =', m, ' |m|^2 =', mt)
    for p in primes:
        t = T(m, p, lam, n)
        pred = 2 * np.cos(2 * np.pi * L * s / p) if s else float('nan')
        print(f"  p={p:4d}  T={t.real: .6f}{t.imag:+.1e}i   2cos(2pi L s/p)={pred: .6f}   (mt/p)={legendre(mt, p)}")

# unified formula check: T(m,p) == sum_{y mod p, y^2 = |m|^2 lam (mod p)} e(y/p)
print('unified check  T(m,p) - sum_{y^2=|m|^2 lam} e(y/p):')
worst = 0
for m in [(0,) * 9, (1,) + (0,) * 8, (1, 1) + (0,) * 7, (1, 1, 1) + (0,) * 6, (2, 1) + (0,) * 7, (3, 1, 1) + (0,) * 6]:
    mt = sum(x * x for x in m)
    for p in primes:
        y = np.arange(p)
        pred = np.exp(2j * np.pi * y[(y * y - mt * lam) % p == 0] / p).sum()
        worst = max(worst, abs(T(m, p, lam, n) - pred))
print('  max error over 6 m-vectors x 12 primes:', worst)
