#!/usr/bin/env python3
"""AUDIT2, check 7: the choice of parameters in Theorems 1 and 1C and the bookkeeping of Proposition 4.

Exact arithmetic (fractions; square roots only through integer square roots or squared inequalities).
"""
import math
import os
import random
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))


def ceil_sqrt(m):
    r = math.isqrt(m)
    return r if r * r == m else r + 1


def main():
    rnd = random.Random(11)
    out = []

    def log(s):
        print(s, flush=True)
        out.append(s)

    grid = []
    for g in [Fr(1, 100), Fr(1, 3), Fr(1, 2), Fr(63662, 100000), Fr(9, 10), Fr(99, 100), Fr(9999, 10000)]:
        for M in [1, 2, 3, 5, 17, 100]:
            for b in [Fr(1, 1000), Fr(1, 10), Fr(1, 2), Fr(1), Fr(3, 2), Fr(5), Fr(100)]:
                grid.append((g, M, b))
    for _ in range(20000):
        q = rnd.randint(2, 500)
        grid.append((Fr(rnd.randint(1, q - 1), q), rnd.randint(1, 60), Fr(rnd.randint(1, 400), rnd.randint(1, 400))))
    # Theorem 1: s = ceil(1/(1-g)), h = ceil(max(2, 4sM/b^2, 2/b)), B = ceil(sqrt(sMh)), D = Mh
    for g, M, b in grid:
        s = math.ceil(1 / (1 - g))
        h = math.ceil(max(Fr(2), 4 * s * M / b ** 2, 2 / b))
        B = ceil_sqrt(s * M * h)
        D = M * h
        assert 1 - Fr(D, B * B) >= g and B * B > M and B < b * (h + 1)
    log(f"Theorem 1: 1-D/B^2 >= gamma, B^2 > M and B < beta(h+1) hold for all {len(grid)} parameter triples (exact)")
    # Theorem 1C: here g = q^2 with q rational, so that sqrt(g) is rational; K even with cos(pi/K) >= q
    cnt = 0
    for g0, M, b in grid:
        q = g0
        s = math.ceil(1 / (1 - q))
        h = math.ceil(max(Fr(2), 4 * s * M / b ** 2, 4 / b))
        B = ceil_sqrt(s * M * h)
        D = M * h
        assert (1 - Fr(D, B * B)) >= q and B * B > M and B + 1 < b * (h + 1)
        cnt += 1
    log(f"Theorem 1C: 1-D/B^2 >= sqrt(gamma), B^2 > M and B+1 < beta(h+1) hold for all {cnt} triples (exact)")
    # Proposition 4(b): h(M) <= C1 M, log n_M <= 2 C1 M^2 log M, and the final inequality
    bad = 0
    for g in [Fr(1, 10), Fr(1, 2), Fr(9, 10)]:
        for b in [Fr(1, 10), Fr(1, 2), Fr(1)]:
            s = math.ceil(1 / (1 - g))
            C1 = 3 + 4 * s / b ** 2 + 2 / b
            for M in range(1, 200):
                h = math.ceil(max(Fr(2), 4 * s * M / b ** 2, 2 / b))
                assert h <= C1 * M
                if M >= 2:
                    # n_M <= M^{Mh+1} and Mh+1 <= 2 C1 M^2
                    assert M * h + 1 <= 2 * C1 * M * M
            C = float(C1)
            for t in range(0, 4000):
                L = math.log(16) * 1.01 ** t  # L = log n
                x = math.sqrt(L / (2 * C * math.log(L)))
                M = math.floor(x)
                if M >= 2:
                    if not (2 * C * M * M * math.log(M) <= L * (1 + 1e-12)):
                        bad += 1
                else:
                    if not x / 2 < 1:
                        bad += 1
    assert bad == 0
    log("Proposition 4(b): h(M) <= C_1 M, log n_M <= 2 C_1 M^2 log M, 2 C_1 M^2 log M <= log n for M = floor(x): no failure")
    # Proposition 4(a): number of rounds of the greedy removal
    for c in [Fr(1, 2), Fr(1, 10), Fr(1, 50)]:
        for n in list(range(1, 400)) + [10 ** 4, 10 ** 6, 10 ** 9]:
            m, rounds = n, 0
            while m >= 1 / c:
                m -= math.ceil(c * m)
                rounds += 1
            assert rounds <= 1 + math.log(n) / -math.log(1 - c) + 1e-9 and m < 1 / c
    log("Proposition 4(a): number of removal rounds as claimed")
    open(os.path.join(HERE, "a7_parameters.out"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
