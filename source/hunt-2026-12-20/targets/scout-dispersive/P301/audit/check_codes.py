"""P301 audit: combinatorics and sums in the proof of Theorem 2 (integer / rational arithmetic).

code(a,b) = (a, b, a+b, a+2b, ..., a+(d-2)b) mod M, M prime > d.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gamma, pi

from sympy import isprime, nextprime


def code(a, b, d, M):
    c = [a % M, b % M] + [(a + m * b) % M for m in range(1, d - 1)]
    assert len(c) == d
    return tuple(c)


def test(d, M):
    pts = [code(a, b, d, M) for a in range(M) for b in range(M)]
    pairs = all(len({(c[j], c[k]) for c in pts}) == M * M for j, k in combinations(range(d), 2))
    singles = all(
        all(sum(1 for c in pts if c[j] == v) == M for v in range(M)) for j in range(d)
    )
    return pairs, singles


for d in range(3, 10):
    primes = [M for M in range(d + 1, 48) if isprime(M)]
    assert all(test(d, M) == (True, True) for M in primes)
    small = {M: test(d, M)[0] for M in range(2, d + 1) if isprime(M)}
    print("d=%d: all pairs bijective, all single coordinates M-to-1 for primes %s; primes <= d: %s"
          % (d, primes, small))

# general pair (j,k): |det| is 1, m or |m'-m| <= d-2 < M, so non-zero mod a prime M > d
for d in range(3, 40):
    rows = [(1, 0), (0, 1)] + [(1, m) for m in range(1, d - 1)]
    dets = {abs(p[0] * q[1] - p[1] * q[0]) for p, q in combinations(rows, 2)}
    assert 0 not in dets and max(dets) <= max(1, d - 2)

# sums: |H|/|T^d| <= sum_i M_i^(2-d) w_d / 4^d ; W^{s,1} sum: P^s M^(2-d+s) ; perimeter: P M^(3-d)
for d in (3, 4, 5, 6):
    w = pi ** (d / 2) / gamma(d / 2 + 1)
    P, stages = 3, []
    while 2 ** P <= d:
        P += 1
    for i in range(60):
        M = nextprime(2 ** (P + i))
        assert 2 ** (P + i) < M < 2 ** (P + i + 1)
        stages.append((P + i, M))
    dens = sum(float(F(1, M ** (d - 2))) for _, M in stages) * w / 4 ** d
    sob = {s: sum(p ** s * float(M) ** (2 - d + s) for p, M in stages) for s in (0.5, 0.9)}
    per = sum(p * float(M) ** (3 - d) for p, M in stages) if d >= 4 else float("inf")
    print("d=%d: P_1=%d, |H|/|T^d| <= %.2e, sum for W^{0.5,1}: %.3f, for W^{0.9,1}: %.3f (60 stages), "
          "perimeter sum: %.3f" % (d, P, dens, sob[0.5], sob[0.9], per))

# lower bound for the proportion of G_alpha in the square |z_alpha - z^0_alpha| < 2 rho (area 16 rho^2)
for d in (3, 4, 5, 6):
    K = d * (d + 1) // 2
    w = pi ** (d / 2) / gamma(d / 2 + 1)
    # alpha = {j,k}: (M^2/K) * (2 rho w r^d / K) / (2 rho (2r)^(d-2)), r = rho/(4M)
    c1 = w / (16 * K ** 2 * 2 ** (d - 2)) / 16
    # alpha = {0,j}: (M/K) * (2 rho w r^d / K) / (2r)^(d-1)
    c2 = w / (K ** 2 * 2 ** d) / 16
    print("d=%d: K=%d, density of G_alpha at scale rho_i at least %.2e (space pair), %.2e (time pair), "
          "independent of i" % (d, K, c1, c2))
