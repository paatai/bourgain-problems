#!/usr/bin/env python3
"""AUDITOR1, bdfkk-c0: checks of the pure algebra in CONSTRUCTOR.md Sections 3.3-3.6 (no incidence input needed).

(L2)  Lemma 2 algebra: for m >= 1, prime p, t >= 2(1 + m/p), every real n >= 1 with
          t n <= 3 (mn)^(2/3) + m + n + mn/p
      satisfies n <= 1728 m^2/t^3 + 4 m/t.  The feasible set in n is an interval [0, n*] (the right side minus t n
      is concave in n), so it suffices that n* <= bound, where n* is found by bisection (floating point, margin
      reported; display of the slack factor bound/n*).
(L3a) sum_{j>=1} min(alpha, beta/j^2) <= 2 sqrt(alpha beta) on a grid (exact rationals, squared comparison),
      including the ratio sum / (2 sqrt(alpha beta)).
(HI)  sum_{j=T}^{N} min(2 K N^2, 3456 N^4/j^2 + 8 N^2) <= 8 N^3 + 167 K^(1/2) N^3 for a grid of (N, K, p),
      T = ceil(2(1 + N^2/p))  (exact rationals).
(LO)  (T - 1) < 2(1 + N^2/p) and T >= 3  (exact).
(C1)  2(1 + N^2/p) N^2 K + 8 N^3 + 167 N^3 K^(1/2) <= 179 min(N, K, p/N)^(-1/2) N^3 K for every prime p <= 200,
      every 1 <= N <= p and every 1 <= K <= p - 1 (exact, by squaring), plus random large triples.
Run: python3 aud1_algebra.py   (about 15 minutes; the exhaustive (C1) loop dominates)
"""
import math
import random
from fractions import Fraction


def primes_upto(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return [i for i in range(n + 1) if s[i]]


def lemma2_nstar(m, p, t):
    f = lambda n: 3 * (m * n) ** (2 / 3) + m + n + m * n / p - t * n
    lo, hi = 0.0, 1.0
    while f(hi) >= 0:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) >= 0:
            lo = mid
        else:
            hi = mid
    return hi


def check_L2(rng):
    worst = float("inf")
    ok = True
    for _ in range(20000):
        p = rng.choice([2, 3, 5, 101, 1009, 10007, 1000003])
        m = rng.choice([1, 2, 10, 100, 10 ** 3, 10 ** 4, 10 ** 6, rng.randint(1, 10 ** 7)])
        t0 = 2 * (1 + m / p)
        t = t0 * rng.choice([1.0, 1.0000001, 1.5, 2, 10, 100, 10 ** 4]) + rng.random() * rng.choice([0, 1, 100])
        nstar = lemma2_nstar(m, p, t)
        bound = 1728 * m * m / t ** 3 + 4 * m / t
        ok &= nstar <= bound * (1 + 1e-9)
        worst = min(worst, bound / nstar if nstar > 0 else float("inf"))
    return ok, worst


def check_L3a():
    ok = True
    worst = 0.0
    for a in [Fraction(1, 7), Fraction(1), Fraction(5, 2), Fraction(100), Fraction(12345, 7)]:
        for b in [Fraction(1, 3), Fraction(1), Fraction(17), Fraction(10 ** 4), Fraction(10 ** 6, 3)]:
            J = int(math.isqrt(int(b / a) + 1)) + 1
            s = sum(min(a, b / (j * j)) for j in range(1, 50 * J + 2000))
            tail = b / (50 * J + 1999)  # sum_{j > M} b/j^2 <= b/M
            s_up = s + tail
            ok &= s_up * s_up <= 4 * a * b
            worst = max(worst, float(s_up) / (2 * math.sqrt(a * b)))
    return ok, worst


def check_HI(rng):
    ok = True
    worst = 0.0
    trials = 0
    for p in [101, 1009, 10007]:
        for N in sorted({1, 2, 3, 10, int(p ** 0.5), int(p ** (2 / 3)), p // 4, p // 2, p, rng.randint(1, p)}):
            if N < 1 or N > p:
                continue
            T = -((-2 * (p + N * N)) // p)
            for K in sorted({1, 2, 5, max(1, N // 3), N, min(p - 1, 3 * N), p - 1}):
                trials += 1
                al, be = 2 * K * N * N, 3456 * N ** 4
                s = 0
                for j in range(T, N + 1):
                    s += min(Fraction(al), Fraction(be, j * j) + 8 * N * N)
                lhs = s - 8 * N ** 3
                ok &= lhs <= 0 or lhs * lhs <= 167 ** 2 * K * N ** 6
                worst = max(worst, float(s) / (8 * N ** 3 + 167 * math.sqrt(K) * N ** 3))
    return ok, worst, trials


def check_LO():
    ok = True
    for p in primes_upto(500):
        for N in range(1, p + 1):
            T = -((-2 * (p + N * N)) // p)
            ok &= T >= 3 and (T - 1) * p < 2 * (p + N * N) and T * p >= 2 * (p + N * N)
    return ok


def c1_ok(N, K, p):
    # (2(1 + N^2/p) N^2 K + 8 N^3 + 167 N^3 sqrt K) <= 179 M'^(-1/2) N^3 K,  M' = min(N, K, p/N).
    # Multiply by p: X + 167 p N^3 sqrt K <= 179 p N^3 K / sqrt(M'), X = 2(p + N^2) N^2 K + 8 p N^3.
    # With Q := N M' = min(N^2, K N, p):  1/sqrt(M') = sqrt(N/Q).
    X = 2 * (p + N * N) * N * N * K + 8 * p * N ** 3
    Q = min(N * N, K * N, p)
    # need X + 167 p N^3 sqrt(K) <= 179 p N^3 K sqrt(N/Q); square-free exact test via Fractions:
    a = Fraction(X)
    b = Fraction(167 * p * N ** 3)  # times sqrt(K)
    c = Fraction(179 * p * N ** 3 * K)  # times sqrt(N/Q)
    # a + b sqrt(K) <= c sqrt(N/Q)  <=>  (a + b sqrt K)^2 <= c^2 N/Q
    #  <=> a^2 + b^2 K + 2ab sqrt K <= c^2 N/Q  <=>  2ab sqrt K <= R := c^2 N/Q - a^2 - b^2 K
    R = c * c * Fraction(N, Q) - a * a - b * b * K
    return R >= 0 and 4 * a * a * b * b * K <= R * R


def check_C1(rng):
    ok = True
    cnt = 0
    for p in primes_upto(200):
        for N in range(1, p + 1):
            for K in range(1, p):
                ok &= c1_ok(N, K, p)
                cnt += 1
    for _ in range(200000):
        p = rng.choice(primes_upto(10 ** 5)[-500:] + [1000003, 998244353, 2 ** 61 - 1])
        N = rng.randint(1, min(p, 10 ** 12))
        K = rng.randint(1, min(p - 1, 10 ** 12))
        ok &= c1_ok(N, K, p)
        cnt += 1
    return ok, cnt


def main():
    rng = random.Random(5)
    all_ok = True
    ok, worst = check_L2(rng)
    all_ok &= ok
    print(f"(L2) Lemma 2 algebra on 20000 random (m, p, t): {ok}; min slack bound/n* = {worst:.3f}")
    ok, worst = check_L3a()
    all_ok &= ok
    print(f"(L3a) sum_j min(alpha, beta/j^2) <= 2 sqrt(alpha beta): {ok}; max ratio = {worst:.4f}")
    ok, worst, n = check_HI(rng)
    all_ok &= ok
    print(f"(HI) high-range sum bound on {n} triples: {ok}; max ratio = {worst:.4f}")
    ok = check_LO()
    all_ok &= ok
    print(f"(LO) T >= 3 and T - 1 < 2(1 + N^2/p) <= T for all primes p <= 500, 1 <= N <= p: {ok}")
    ok, n = check_C1(rng)
    all_ok &= ok
    print(f"(C1) reduction to 179 min(N, K, p/N)^(-1/2) N^3 K on {n} triples (all p <= 200 exhaustively): {ok}")
    print("ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
