"""AUDITOR1: slow reference implementation of box_sum.c (sympy minors) for small boxes.

Prints #T, S13 = sum g1 g3, F, W, Lemma 5.1 violations, in the same normalisation as box_sum.c.
Run: python3 box_sum_check.py lam L
"""
import math
import sys
from itertools import combinations, product

from sympy import Matrix


def gk(T, k):
    g = 0
    for R in combinations(range(4), k):
        for C in combinations(range(4), k):
            g = math.gcd(g, int(T.extract(list(R), list(C)).det()))
    return g


def main(lam, L):
    amax = math.ceil(L) - 1
    gmax = math.ceil(2 * L) - 1
    cnt = S13 = F = W = viol = 0
    for a2, a3, a4 in product(range(1, amax + 1), repeat=3):
        for G23, G24, G34 in product(range(-gmax, gmax + 1), repeat=3):
            T = Matrix([[lam, -a2, -a3, -a4], [-a2, 2 * a2, G23, G24],
                        [-a3, G23, 2 * a3, G34], [-a4, G24, G34, 2 * a4]])
            if not all(T.extract(list(range(i, 4)), list(range(i, 4))).det() > 0 for i in range(4)):
                continue
            cnt += 1
            g1, g3 = gk(T, 1), gk(T, 3)
            S13 += g1 * g3
            vals = []
            for k in (1, 2, 3):
                A = [i for i in range(4) if i != k]
                M = T.extract(A, A)
                u = T.extract(A, [k])
                off = (M.inv() * u)[0] != 0
                gA = 0
                for C in combinations(range(4), 3):
                    gA = math.gcd(gA, int(T.extract(A, list(C)).det()))
                g1M = 0
                for x in M:
                    g1M = math.gcd(g1M, int(x))
                if off:
                    vals.append(g1M * gA)
            if not vals:
                viol += 1
            F += sum(vals)
            W += min(vals) if vals else 0
    print(f"lam={lam} L={L} #T={cnt} S13={S13} F={F} W={W} viol51={viol}")


if __name__ == "__main__":
    main(int(sys.argv[1]), float(sys.argv[2]))
