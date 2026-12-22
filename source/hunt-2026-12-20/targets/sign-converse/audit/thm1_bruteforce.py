#!/usr/bin/env python3
"""AUDIT (sign-converse, P028).  Brute-force tests of Theorem 1, Lemma Q and Theorem 2 (CONSTRUCTOR.md, sections 1-3), and of
the identity  2^|A| Q(A) = sum_s 2^{-s} R_s(0, A)  that identifies criterion (R7) with Pisier's Theorem 1(ii) (Bull. AMS 1983).

Everything is computed from the definitions, in Z, Z^2, Z_N, Z_2^k, Z_4 x Z_6, ... (torsion and 0 in A allowed for Theorem 1).
Exact integers and rationals, except the final comparison with exponentials in Theorem 1(b), (c) and Theorem 2.
"""
import itertools
import math
import random
from collections import Counter
from fractions import Fraction as Fr

import numpy as np

random.seed(1983)


def add(u, v, mod):
    return tuple((a + b) % m if m else a + b for a, b, m in zip(u, v, mod))


def neg(u, mod):
    return tuple((-a) % m if m else -a for a, m in zip(u, mod))


def analyse(A, mod):
    n = len(A)
    zero = tuple(0 for _ in mod)
    # subset sums with multiplicity
    sums = Counter({zero: 1})
    for x in A:
        new = Counter()
        for g, c in sums.items():
            new[g] += c
            new[add(g, x, mod)] += c
        sums = new
    # all {-1,0,1}-relations, with supports as bit masks; R_s(0,A)
    layer = {(zero, 0): 1}
    for j, x in enumerate(A):
        nx = neg(x, mod)
        new = Counter()
        for (g, mask), c in layer.items():
            new[(g, mask)] += c
            new[(add(g, x, mod), mask | 1 << j)] += c
            new[(add(g, nx, mod), mask | 1 << j)] += c
        layer = new
    supp = {mask: c for (g, mask), c in layer.items() if g == zero}
    Rs = Counter()
    for mask, c in supp.items():
        Rs[bin(mask).count("1")] += c
    bad = [m_ for m_ in supp if m_]
    # largest q.i. subset: no nonzero relation supported inside
    minimal = [b for b in bad if not any(c != b and c & b == c for c in bad)]
    qi = 0
    for S in range(1 << n):
        k = bin(S).count("1")
        if k > qi and not any(b & S == b for b in minimal):
            qi = k
    return sums, Rs, qi


def lazy_return(A, mod):
    zero = tuple(0 for _ in mod)
    law = {zero: Fr(1)}
    for x in A:
        nx = neg(x, mod)
        new = {}
        for g, p in law.items():
            for h, w in ((g, Fr(1, 2)), (add(g, x, mod), Fr(1, 4)), (add(g, nx, mod), Fr(1, 4))):
                new[h] = new.get(h, 0) + p * w
        law = new
    return law.get(zero, Fr(0))


def random_set(kind, n):
    if kind == "Z":
        mod, B = (0,), random.choice((6, 15, 60, 400))
        gen = lambda: (random.randint(-B, B),)
    elif kind == "Z interval":
        a = random.randint(0, 5)
        return [(a + i,) for i in range(n)], (0,)
    elif kind == "Z^2":
        mod, B = (0, 0), random.choice((1, 2, 4))
        gen = lambda: (random.randint(-B, B), random.randint(-B, B))
    elif kind == "Z_N":
        N = random.choice((13, 16, 17, 30, 64, 97))
        mod = (N,)
        gen = lambda: (random.randrange(N),)
    elif kind == "Z_2^5":
        mod = (2,) * 5
        gen = lambda: tuple(random.randrange(2) for _ in mod)
    elif kind == "Z_4xZ_6":
        mod = (4, 6)
        gen = lambda: (random.randrange(4), random.randrange(6))
    else:
        mod = (0, 3)
        gen = lambda: (random.randint(-3, 3), random.randrange(3))
    S = set()
    tries = 0
    while len(S) < n and tries < 2000:
        S.add(gen())
        tries += 1
    return list(S), mod


def main():
    kinds = ["Z", "Z interval", "Z^2", "Z_N", "Z_2^5", "Z_4xZ_6", "Z x Z_3"]
    cnt = Counter()
    tight_a = 0.0
    tight_b = 0.0
    tight_c = float("inf")
    for trial in range(1400):
        kind = kinds[trial % len(kinds)]
        A, mod = random_set(kind, random.randint(1, 9))
        n = len(A)
        sums, Rs, r = analyse(A, mod)
        S = len(sums)
        # Theorem 1(a)
        ub = sum(math.comb(n, s) ** 2 for s in range(r + 1))
        assert 2 ** r <= S <= ub, (A, mod)
        if r:
            assert ub <= (math.e * n / r) ** (2 * r) * (1 + 1e-12)
            tight_a = max(tight_a, math.log(S) / math.log(ub))
        # Theorem 1(b): b as small as the hypothesis e^{-b} <= a^2 allows
        for a in [j / 50 for j in range(1, 80)]:
            b = max(2 * math.log(1 / a), 1e-9) if a < 1 else 1e-9
            assert math.log(S) <= 2 * a * n + r * b + 1e-9, (A, a)
            tight_b = max(tight_b, math.log(S) / (2 * a * n + r * b))
        # Theorem 1(c) with the largest admissible kappa
        kappa = math.log(S) / n
        if kappa > 0:
            low = kappa * n / (4 * math.log(4 * math.e / kappa))
            assert r >= low
            tight_c = min(tight_c, r / low)
        # Lemma Q
        Q = lazy_return(A, mod)
        assert Q == Fr(1, 2 ** n) * sum(Fr(c, 2 ** s) for s, c in Rs.items())             # (ii) = Pisier's sum
        assert Q == sum(Fr(c, 2 ** n) ** 2 for c in sums.values())                        # (iii)
        assert Q >= Fr(1, S) and Q <= Fr(1, 2 ** r)
        cnt[kind] += 1
    print("Theorem 1(a),(b),(c), Lemma Q(i)-(iii),(v) and 2^n Q = sum_s 2^{-s} R_s(0,A): OK on", dict(cnt))
    print(f"  max log|Sigma|/log(bound (a)) = {tight_a:.3f};  max log|Sigma|/(2an + rb) = {tight_b:.3f};  min r/(bound (c)) = {tight_c:.2f}")

    # Theorem 2 in Z_N, where the supremum over the dual group is a finite maximum
    worst = 0.0
    for trial in range(60):
        N = random.choice((31, 64, 101, 257))
        n = random.randint(3, 12)
        A = random.sample(range(N), n)
        chars = np.exp(2j * np.pi * np.outer(np.arange(N), A) / N)
        eps = np.array(list(itertools.product((1, -1), repeat=n)))
        sup = np.abs(eps @ chars.T).max(axis=1)
        sums, Rs, r = analyse([(a,) for a in A], (N,))
        for t in [j / 40 for j in range(1, 21)]:
            E = int((sup >= 4 * t * n - 1e-9).sum())
            rhs = E / 2 ** n * math.exp(5 * t * t * n) / (n + 1)
            assert len(sums) >= rhs - 1e-9
            worst = max(worst, rhs / len(sums))
    print(f"Theorem 2: OK for 60 random sets in Z_N and 20 values of t each; max (right side)/|Sigma| = {worst:.3f}")

    # the step h(x) <= 2a + xb of Theorem 1(b) and h(x_0) < kappa of (c), on grids
    bad = 0
    for i in range(1, 401):
        x = i / 400
        h = 2 * x * math.log(math.e / x)
        for j in range(1, 300):
            a = j / 100
            b = max(2 * math.log(1 / a), 0) if a < 1 else 0
            bad += h > 2 * a + x * b + 1e-12
    for i in range(1, 2001):
        k = i / 1000
        L = math.log(4 * math.e / k)
        x0 = k / (4 * L)
        bad += not (2 * x0 * math.log(math.e / x0) < k and x0 < 1)
    print("Theorem 1(b),(c), scalar inequalities on grids:", "OK" if bad == 0 else f"{bad} FAILURES")


if __name__ == "__main__":
    main()
