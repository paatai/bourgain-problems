"""KILLER check 7 (NUMERICAL).

(a) Per-pair sums P(j,k) = 2^{-n} sum_{z < 2^n} Lam(z) Lam(z + 2^k - 2^j) against the singular series
    2 C_2 F(k-j) (j >= 1), and for j = 0 (odd difference, should be ~0): shows the per-pair constant in
    arXiv (3.4) depends on k-j through F, while the double sum is ~ n^2.
(b) Reflection route S6: Lam'(y) = Lam(2^n - y).  Checks hatLam'(S) = (-1)^{|S minus {0}|} hatLam(S) + O(n 2^-n)
    and D(Lam') o phi = U Lam on odd y except the j = 0 term Lam(y-1) (nonzero only for y-1 a power of 2).
usage: python3 pairs_and_reflection.py n
"""
import sys
import numpy as np
from common import von_mangoldt, walsh, popcount_array, up_shadow, down_shadow

C2 = 0.6601618158


def F(m):
    out = 1.0
    M = (1 << m) - 1
    p = 3
    while p * p <= M:
        if M % p == 0:
            out *= (p - 1) / (p - 2)
            while M % p == 0:
                M //= p
        p += 2
    if M > 1:
        out *= (M - 1) / (M - 2) if M > 2 else 1.0
    return out


def main(n):
    N = 1 << n
    lam2, _ = von_mangoldt(n + 1)
    lam = lam2[:N]
    print(f"(a) n={n}: per-pair sums 2^-n sum_z Lam(z) Lam(z+2^k-2^j)")
    tot = 0.0
    for (j, k) in [(1, 2), (3, 4), (5, 9), (2, 14), (1, 13), (6, 18), (0, 5), (0, 11), (4, 16)]:
        h = (1 << k) - (1 << j)
        s = float(np.dot(lam, lam2[h:h + N])) / N
        pred = 2 * C2 * F(k - j) if j >= 1 else 0.0
        print(f"   j={j:2d} k={k:2d} (k-j={k-j:2d}): {s:.4f}   2C_2 F(k-j) = {pred:.4f}")
    for j in range(n):
        for k in range(n):
            if j != k:
                h = (1 << k) - (1 << j)
                if h > 0:
                    tot += float(np.dot(lam, lam2[h:h + N])) / N
                else:
                    tot += float(np.dot(lam[-h:], lam[:N + h])) / N
    print(f"   sum over j != k of the pair sums / n^2 = {tot / n**2:.4f}")
    # (b)
    lamp = np.zeros(N)
    y = np.arange(1, N)
    lamp[1:] = lam2[N - y]
    hL = walsh(lam)
    hLp = walsh(lamp)
    pc = popcount_array(n)
    S = np.arange(N)
    sign = np.where(((pc - (S & 1)) % 2) == 0, 1.0, -1.0)
    print(f"(b) max_S |hatLam'(S) - (-1)^|S-0| hatLam(S)| = {np.max(np.abs(hLp - sign * hL)):.3e} "
          f"(n 2^-n = {n / N:.3e})")
    UL = up_shadow(lam, n)
    DLp = down_shadow(lamp, n)
    odd = np.arange(1, N, 2)
    phi = N - odd
    diff = DLp[phi] - UL[odd]
    j0 = lam[odd - 1]
    print(f"    max over odd y of |D(Lam')(2^n - y) - U Lam(y) + Lam(y-1)| = {np.max(np.abs(diff + j0)):.3e}")


if __name__ == '__main__':
    main(int(sys.argv[1]))
