#!/usr/bin/env python3
"""bdfkk-c0 numerics, part 2: the lower-bound example (exact integer arithmetic).

Example: m >= 2, N >= m^2, prime p > N m^2,
    A = {1, ..., N} (mod p),   B = {x * y^{-1} mod p : 1 <= x, y <= m, gcd(x, y) = 1}.
Checked, for each (m, N, p):
  (a) |B| = Phi(m) := #{(x, y) in [1, m]^2 : gcd(x, y) = 1}  (the residues x/y are distinct), 0 not in B,
      |A| = N >= |B|, and min(p/|A|, |B|) = |B|  (i.e. p > N |B|);
  (b) for every b = x/y in B:  E(A, bA) over F_p (computed from the definition, by brute counting of
      a1 + b a2 = a3 + b a4 mod p via the representation function)  equals the integer count
      E_Z(N; x, y) = sum_{s in Z} (N - |s| x)_+ (N - |s| y)_+ ;
  (c) E_Z(N; x, y) >= N^3 / (8 m) for every coprime pair, hence S := sum_{b in B} E(A, bA) >= Phi(m) N^3/(8m);
  (d) Phi(m) >= (2 - pi^2/6) m^2 is checked in the exact form  Phi(m) >= m^2 - sum_{d=2}^{m} floor(m/d)^2,
      and the consequence S^2 >= (0.074)^2 N^6 |B| is checked exactly (rational arithmetic).
Then it prints the growth ratios S / (N^3 |B|^theta) for theta = 1/2, 0.4, 0.25 (floating point, display only).
Part I: primes p in [101, 1009] (direct F_p computation).  Part II: larger p (direct F_p computation).
Part III: integer formula only (valid for every prime p > N m^2, by (b)), larger m, N = m^2.
"""
from fractions import Fraction
from math import gcd


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def next_prime(n):
    n += 1
    while not is_prime(n):
        n += 1
    return n


def coprime_pairs(m):
    return [(x, y) for x in range(1, m + 1) for y in range(1, m + 1) if gcd(x, y) == 1]


def E_Fp(N, b, p):
    r = {}
    for a in range(1, N + 1):
        for a2 in range(1, N + 1):
            s = (a + b * a2) % p
            r[s] = r.get(s, 0) + 1
    return sum(v * v for v in r.values())


def E_Z(N, x, y):
    tot = N * N
    s = 1
    while s * x < N and s * y < N:
        tot += 2 * (N - s * x) * (N - s * y)
        s += 1
    return tot


def check_case(m, N, p, direct=True):
    assert m >= 2 and N >= m * m and is_prime(p) and p > N * m * m
    pairs = coprime_pairs(m)
    phi = len(pairs)
    B = {(x * pow(y, -1, p)) % p for (x, y) in pairs} if direct else None
    ok = True
    if direct:
        ok &= len(B) == phi and 0 not in B
    ok &= N >= phi and p > N * phi
    S = 0
    for (x, y) in pairs:
        ez = E_Z(N, x, y)
        ok &= 8 * m * ez >= N ** 3
        if direct:
            ok &= E_Fp(N, (x * pow(y, -1, p)) % p, p) == ez
        S += ez
    ok &= phi >= m * m - sum((m // d) ** 2 for d in range(2, m + 1))
    ok &= 8 * m * S >= phi * N ** 3
    ok &= S * S >= Fraction(74, 1000) ** 2 * N ** 6 * phi
    return phi, S, ok


def ratios(S, N, phi):
    return [S / (N ** 3 * phi ** t) for t in (0.5, 0.4, 0.25)]


def main():
    all_ok = True
    hdr = "m | N=|A| | p | |B| | p/|A| | S=sum_b E(A,bA) | S/(N^3|B|^(1/2)) | S/(N^3|B|^0.4) | S/(N^3|B|^0.25) | ok"
    print("Part I: primes p in [101, 1009], p in (N m^2, 2 N m^2], direct F_p computation")
    print(hdr)
    chosen = [(2, 25, 101), (3, 11, 101), (2, 52, 211), (3, 23, 211), (4, 16, 257),
              (2, 125, 503), (3, 55, 503), (4, 31, 503), (5, 25, 631),
              (2, 252, 1009), (3, 112, 1009), (4, 63, 1009), (5, 40, 1009)]
    for (m, N, p) in chosen:
        assert N * m * m < p <= 2 * N * m * m
        phi, S, ok = check_case(m, N, p)
        all_ok &= ok
        r = ratios(S, N, phi)
        print(f"{m} | {N} | {p} | {phi} | {p / N:.2f} | {S} | {r[0]:.4f} | {r[1]:.4f} | {r[2]:.4f} | {ok}")
    print()
    print("Part II: larger primes p = next prime after N m^2, N = m^2, direct F_p computation")
    print(hdr)
    for m in range(6, 13):
        N = m * m
        p = next_prime(N * m * m)
        phi, S, ok = check_case(m, N, p)
        all_ok &= ok
        r = ratios(S, N, phi)
        print(f"{m} | {N} | {p} | {phi} | {p / N:.2f} | {S} | {r[0]:.4f} | {r[1]:.4f} | {r[2]:.4f} | {ok}")
    print()
    print("Part III: integer formula (equal to the F_p count for every prime p > N m^2), N = m^2")
    print("m | N | |B| | S | S/(N^3|B|^(1/2)) | S/(N^3|B|^0.4) | S/(N^3|B|^0.25) | ok")
    for m in [16, 24, 32, 48, 64, 96, 128]:
        N = m * m
        phi, S, ok = check_case(m, N, next_prime(N * m * m), direct=False)
        all_ok &= ok
        r = ratios(S, N, phi)
        print(f"{m} | {N} | {phi} | {S} | {r[0]:.4f} | {r[1]:.4f} | {r[2]:.4f} | {ok}")
    print()
    print("Part IV: fixed m = 8, growing N (integer formula); ratio S/(N^3 |B|^(1/2)) for N = 64 .. 4096")
    m = 8
    for N in [64, 128, 256, 512, 1024, 2048, 4096]:
        phi, S, ok = check_case(m, N, next_prime(N * m * m), direct=False)
        all_ok &= ok
        print(f"m={m} N={N} |B|={phi} S/(N^3|B|^(1/2))={S / (N ** 3 * phi ** 0.5):.4f} ok={ok}")
    print("ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
