#!/usr/bin/env python3
"""AUDITOR1, bdfkk-c0: independent check of CONSTRUCTOR.md Theorem 2 / Corollary 2 (the lower-bound example).

A = {1..N} mod p, B = {x y^{-1} mod p : 1 <= x, y <= m, gcd(x, y) = 1}, m >= 2, N >= m^2, prime p > N m^2.
Independent implementation (not the constructor's): E(A, bA) over F_p is computed from the difference function of
A, E(A, bA) = sum_d D(d) D(d b^{-1}), with D(d) = (N - |d~|)_+ for the integer representative d~ of d in
(-p/2, p/2).  All checks are exact (integers / fractions).

  (i)   residues x/y distinct, 0 not in B, |B| = Phi(m), |A| = N >= |B|, p > N |B| (so min(p/|A|, |B|) = |B|);
  (ii)  E_Fp(A, (x/y)A) == sum_s (N - |s| x)_+ (N - |s| y)_+  for every coprime pair, including the smallest
        prime p > N m^2 and N = m^2 (the extreme admissible case);
  (iii) E >= N^3 / (8m) for every coprime pair;
  (iv)  S := sum_b E(A, bA) satisfies S^2 >= (744/10000)^2 N^6 |B|;
  (v)   Phi(m) >= (2 - pi^2/6) m^2 for all 2 <= m <= 3000, using pi^2 < 9.8697 (pi < 3.14160),
        and the identity  m^2 - Phi(m) <= sum_{d=2}^m floor(m/d)^2;
  (vi)  rigorous constant: (8 * 0.0744)^2 < 2 - pi^2/6 using pi < 3.14160;
  (vii) the wraparound hypothesis matters: for p just above N (instead of N m^2) the integer formula fails;
  (viii) Corollary 2 arithmetic (display only): an explicit m beyond which the example with N = m^2 violates
        S <= C |B|^{-c0} N^3 |B|, from the proven bounds S >= Phi(m) N^3/(8m) and Phi(m) >= 0.355 m^2.
Run: python3 aud1_example.py
"""
from fractions import Fraction
import math
from math import gcd, isqrt


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = isqrt(n)
    f = 3
    while f <= r:
        if n % f == 0:
            return False
        f += 2
    return True


def next_prime(n):
    n += 1
    while not is_prime(n):
        n += 1
    return n


def phi_count(m):
    return sum(1 for x in range(1, m + 1) for y in range(1, m + 1) if gcd(x, y) == 1)


def phi_count_fast(M):
    """Phi(m) for all m <= M via Phi(m) = 2 sum_{k<=m} totient(k) - 1."""
    tot = list(range(M + 1))
    for i in range(2, M + 1):
        if tot[i] == i:
            for j in range(i, M + 1, i):
                tot[j] -= tot[j] // i
    out = [0] * (M + 1)
    s = 0
    for k in range(1, M + 1):
        s += tot[k]
        out[k] = 2 * s - 1
    return out


def E_formula(N, x, y):
    tot = N * N
    s = 1
    while s * x < N and s * y < N:
        tot += 2 * (N - s * x) * (N - s * y)
        s += 1
    return tot


def E_Fp_via_D(N, b, p):
    """sum_d D(d) D(d b^{-1}) with D the difference function of {1..N} in F_p (requires 2N - 1 <= p)."""
    assert 2 * N - 1 <= p
    binv = pow(b, -1, p)
    tot = 0
    for dt in range(-(N - 1), N):
        e = (dt * binv) % p
        et = e if e <= p // 2 else e - p
        if abs(et) < N:
            tot += (N - abs(dt)) * (N - abs(et))
    return tot


def check(m, N, p):
    ok = is_prime(p) and m >= 2 and N >= m * m and p > N * m * m
    pairs = [(x, y) for x in range(1, m + 1) for y in range(1, m + 1) if gcd(x, y) == 1]
    B = [(x * pow(y, -1, p)) % p for (x, y) in pairs]
    ok &= len(set(B)) == len(pairs) and 0 not in B
    K = len(B)
    ok &= K == phi_count(m) and N >= K and p > N * K
    S = 0
    for (x, y), b in zip(pairs, B):
        e1 = E_Fp_via_D(N, b, p)
        e2 = E_formula(N, x, y)
        ok &= e1 == e2
        ok &= 8 * m * e1 >= N ** 3
        S += e1
    ok &= S * S * 10000 ** 2 >= 744 ** 2 * N ** 6 * K
    return ok, K, S


def main():
    all_ok = True
    print("(i)-(iv): m | N | p | |B| | S | S/(N^3 |B|^(1/2)) | ok")
    cases = []
    for m in range(2, 13):
        N = m * m
        cases.append((m, N, next_prime(N * m * m)))
    for (m, N) in [(2, 7), (3, 10), (4, 17), (5, 26), (6, 50), (7, 49), (8, 100), (10, 101), (12, 145)]:
        cases.append((m, N, next_prime(N * m * m)))
    for (m, N) in [(3, 9), (4, 16)]:
        cases.append((m, N, next_prime(10 * N * m * m)))
    for (m, N, p) in cases:
        ok, K, S = check(m, N, p)
        all_ok &= ok
        print(f"  {m} | {N} | {p} | {K} | {S} | {S / (N ** 3 * K ** 0.5):.4f} | {ok}")

    M = 3000
    ph = phi_count_fast(M)
    # 3.14159 < pi < 3.14160, hence 9.8695 < pi^2 < 9.8697
    PI2_LOW, PI2_UP = Fraction(98695, 10000), Fraction(98697, 10000)
    assert PI2_LOW < Fraction(314159, 100000) ** 2 and Fraction(314160, 100000) ** 2 < PI2_UP
    c_low = 2 - PI2_UP / 6  # < 2 - pi^2/6
    c_up = 2 - PI2_LOW / 6  # > 2 - pi^2/6
    ok_v = all(ph[m] >= c_up * m * m for m in range(2, M + 1))
    ok_v &= all(m * m - ph[m] <= sum((m // d) ** 2 for d in range(2, m + 1)) for m in range(2, 400))
    ok_v &= all(ph[m] == phi_count(m) for m in range(1, 60))
    worst = min((Fraction(ph[m], m * m), m) for m in range(2, M + 1))
    print(f"(v) Phi(m) >= {float(c_up):.6f} m^2 > (2 - pi^2/6) m^2 for 2 <= m <= {M}: {ok_v}; "
          f"min Phi(m)/m^2 = {float(worst[0]):.5f} at m = {worst[1]}")
    all_ok &= ok_v

    ok_vi = (8 * Fraction(744, 10000)) ** 2 < c_low
    print(f"(vi) (8 * 0.0744)^2 = {float((8 * Fraction(744, 10000)) ** 2):.6f} < {float(c_low):.6f} < 2 - pi^2/6: {ok_vi}")
    all_ok &= ok_vi

    m, N = 4, 16
    p_small = next_prime(2 * N)
    pairs = [(x, y) for x in range(1, m + 1) for y in range(1, m + 1) if gcd(x, y) == 1]
    mism = sum(1 for (x, y) in pairs if E_Fp_via_D(N, (x * pow(y, -1, p_small)) % p_small, p_small) != E_formula(N, x, y))
    print(f"(vii) m={m}, N={N}, p={p_small} (< N m^2 = {N * m * m}): integer formula fails for {mism} of {len(pairs)} pairs"
          f" (hypothesis p > N m^2, or at least p > 2m(N-1), is used)")

    print("(viii) Corollary 2: S >= Phi(m) N^3/(8m) > C |B|^(1-c0) N^3 as soon as Phi(m)^c0 > 8 C m; with Phi(m) >= 0.355 m^2")
    print("       this holds for m > (8 C 0.355^(-c0))^(1/(2 c0 - 1)).  log10 of that threshold (display only):")
    for c0 in (0.51, 0.55, 0.6, 0.75, 0.9, 1.0):
        row = []
        for C in (1, 10, 179, 10 ** 4):
            lg = (math.log10(8 * C) - c0 * math.log10(0.355)) / (2 * c0 - 1)
            row.append(f"C={C}: {lg:.1f}")
        print(f"  c0={c0}: " + ", ".join(row))
    print("       (for c0 > 1/2 the threshold is finite for every C, which is Corollary 2; at c0 = 1/2 it is never reached)")
    print("ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
