"""Lemma 19, (10.3), (10.4) of v02: brute force with exact rational numbers.

Z_0 = diagonal part (j = j') of lambda/(p+1) * sum_x |sum_n a_n(x) q_n|^(2p+2).
The expansion is made by multiplying out polynomials in (q, qbar) term by term;
no multinomial formula is used, so the check is independent of the proof.
"""
from fractions import Fraction as F
from collections import defaultdict
import random

random.seed(20261222)


def mul(P, Q):
    R = defaultdict(F)
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            R[tuple(a + b for a, b in zip(m1, m2))] += c1 * c2
    return R


def diagonal_part(a_x, p):
    """a_x: list over n of rational a_n(x) for one x. Returns {i: coeff of I^i}."""
    N = len(a_x)
    lin = {tuple(1 if i == n else 0 for i in range(2 * N)): a_x[n] for n in range(N) if a_x[n] != 0}
    lbar = {tuple(1 if i == N + n else 0 for i in range(2 * N)): a_x[n] for n in range(N) if a_x[n] != 0}
    P = {tuple([0] * (2 * N)): F(1)}
    for _ in range(p + 1):
        P = mul(P, lin)
    for _ in range(p + 1):
        P = mul(P, lbar)
    out = defaultdict(F)
    for m, c in P.items():
        if m[:N] == m[N:]:
            out[m[:N]] += c
    return out


bad = 0
tests = 0
for p in (1, 2, 3, 4):
    N = 4 if p <= 3 else 3
    X = 3
    a = [[F(random.randint(-5, 5), random.randint(1, 5)) for _ in range(N)] for _ in range(X)]
    Z = defaultdict(F)
    for x in range(X):
        for i, c in diagonal_part(a[x], p).items():
            Z[i] += c / (p + 1)          # lambda = 1
    for n in range(N):
        # derivative with respect to I_n
        dZ = defaultdict(F)
        for i, c in Z.items():
            if i[n] > 0:
                j = list(i)
                j[n] -= 1
                dZ[tuple(j)] += c * i[n]
        for n0 in range(N):
            key = tuple(p if i == n0 else 0 for i in range(N))
            lhs = dZ[key]
            rhs = (p + 1 - (p if n == n0 else 0)) * sum(a[x][n] ** 2 * a[x][n0] ** (2 * p) for x in range(X))
            tests += 1
            bad += lhs != rhs
    # (10.4)
    c = [random.randint(-9, 9) for _ in range(N)]
    for n0 in range(N):
        T = [sum(a[x][n] ** 2 * a[x][n0] ** (2 * p) for x in range(X)) for n in range(N)]
        K = [sum(c[n] * a[x][n] ** 2 for n in range(N)) for x in range(X)]
        lhs = sum(c[n] * (p + 1 - (p if n == n0 else 0)) * T[n] for n in range(N))
        rhs = (p + 1) * sum(a[x][n0] ** (2 * p) * K[x] for x in range(X)) - p * c[n0] * T[n0]
        tests += 1
        bad += lhs != rhs
    # coefficient used in the proof of (c2): I_l * prod I_a^{i_a}, |i| = p
    from math import factorial
    from itertools import product
    l = 0
    for i in product(range(p + 1), repeat=N - 1):
        if sum(i) != p:
            continue
        mult = factorial(p)
        for t in i:
            mult //= factorial(t)
        lhs = Z[(1,) + i]
        rhs = (p + 1) * mult ** 2 * sum(
            a[x][l] ** 2 * eval("*".join(f"a[x][{k + 1}]**(2*{t})" for k, t in enumerate(i))) for x in range(X))
        tests += 1
        bad += lhs != rhs
    print("p =", p, "done")
print("tests", tests, "failures", bad)
