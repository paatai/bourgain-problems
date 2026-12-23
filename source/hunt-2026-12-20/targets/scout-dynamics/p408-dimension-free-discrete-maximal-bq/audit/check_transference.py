"""Auditor's check of the transference statement (T).

1. Exact integers: | #{x in {-K..K}^d : x_1+...+x_d = a mod m} - (2K+1)^d/m | <= (m/2)^d for all a, d<=7, K<=25, 2<=m<=13.
2. Exact brute force of the maximal function of the Theorem B body (d,r) = (2,1), (3,1), (4,1), (5,2) on boxes:
   f = 1_A, A = {x in Box_R, phi(x) = 0 mod m}, m = r+1, the lattice sets L_s = {0} u {+-1_S : 1<=|S|<=s} (check_lemma2_exact.py),
   ratio^p = sum_x max_s M_s f(x)^p / |A|, compared with
     (i)  the claimed lower bound  delta^p r, delta = min_s C(d,s)/|L_s|,  and
     (ii) the value expected for R -> infinity:  sum_{j mod m} max_s mu_s(j mod m)^p, mu_s = law of phi on L_s.
   The disjointness of the B_s and the inclusion x - V_s in A for x in B_s are asserted point by point.
3. Exact value of (ii) without reduction mod m (m large), i.e. the limit of ratio^p for this f, for p = 2 and larger d,
   and the first d (with r = floor((d+1)/3)) for which the resulting lower bound for the l^2 norm exceeds 1, 2, 3, 5.
"""
import itertools
from fractions import Fraction as F
from math import comb
import numpy as np


def part1():
    worst = F(0)
    for d in range(1, 8):
        for K in (1, 2, 3, 5, 8, 13, 25):
            for m in range(2, 14):
                c = [0] * m
                c[0] = 1
                step = [0] * m
                for n in range(-K, K + 1):
                    step[n % m] += 1
                for _ in range(d):
                    c = [sum(c[(a - b) % m] * step[b] for b in range(m)) for a in range(m)]
                assert sum(c) == (2 * K + 1) ** d
                for a in range(m):
                    dev = abs(F(c[a]) - F((2 * K + 1) ** d, m))
                    assert dev <= F(m, 2) ** d
                    worst = max(worst, dev / F(m, 2) ** d)
    print("1. counting error <= (m/2)^d in all cases; largest quotient error/(m/2)^d =", float(worst))


def part2(d, r, Rs, p):
    m = r + 1
    L = {}
    cur = [tuple([0] * d)]
    for s in range(1, r + 1):
        for S in itertools.combinations(range(d), s):
            v = [0] * d
            for i in S:
                v[i] = 1
            cur.append(tuple(v))
            cur.append(tuple(-x for x in v))
        L[s] = list(cur)
    delta = min(F(comb(d, s), len(L[s])) for s in L)
    limit = F(0)
    for j in range(m):
        limit += max(F(sum(1 for v in L[s] if sum(v) % m == j), len(L[s])) for s in L) ** p
    for R in Rs:
        n = 2 * (R + 1) + 1
        off = R + 1
        ax = np.arange(-off, off + 1)
        g = np.meshgrid(*([ax] * d), indexing='ij')
        phi = sum(g)
        sup = np.max(np.abs(np.stack(g)), axis=0)
        fA = ((sup <= R) & (phi % m == 0))
        A = int(fA.sum())
        f = fA.astype(np.int64)
        best = None
        # common denominator D: maxima are compared exactly as integers
        D = 1
        for s in L:
            D = D * len(L[s])
        for s in L:
            acc = np.zeros_like(f)
            for v in L[s]:
                acc += np.roll(f, shift=v, axis=tuple(range(d)))
            Bs = (sup <= R - 1) & (phi % m == s % m)
            assert (acc[Bs] >= comb(d, s)).all()
            val = acc * (D // len(L[s]))
            best = val if best is None else np.maximum(best, val)
        Bsets = [((sup <= R - 1) & (phi % m == s % m)) for s in L]
        assert (sum(b.astype(int) for b in Bsets) <= 1).all()
        vals, cnt = np.unique(best, return_counts=True)
        S = sum(F(int(c)) * F(int(v), D) ** p for v, c in zip(vals, cnt))
        lb = delta ** p * F(sum(int(b.sum()) for b in Bsets), A)
        assert S / A >= lb
        print(f"2. d={d} r={r} p={p} R={R}: ratio^p = {float(S/A):.5f} >= delta^p sum|B_s|/|A| = {float(lb):.5f};"
              f" claimed limit bound delta^p r = {float(delta**p*r):.5f}; limit value = {float(limit):.5f}")


def part3():
    for d in (8, 11, 30, 74, 100, 300, 1000):
        r = (d + 1) // 3
        best = {}
        size = 1
        for s in range(1, r + 1):
            size += 2 * comb(d, s)
            for j in range(-s, s + 1):
                mu = F(comb(d, abs(j)) if j else 1, size)
                if mu > best.get(j, 0):
                    best[j] = mu
        val = sum(v ** 2 for v in best.values()) if d <= 100 else None
        fl = sum(float(v) ** 2 for v in best.values())
        print(f"3. d={d} r={r}: sum_j max_s mu_s(j)^2 = {float(val) if val is not None else fl:.4f}, norm on l^2 >= {fl**0.5:.4f}; proof gives {(r**0.5)/5:.4f}")


def square(d, r):
    """sum_{j in Z} max_{s<=r} mu_s(j)^2, exact"""
    size, best = 1, {}
    for s in range(1, r + 1):
        size += 2 * comb(d, s)
        for j in range(0, s + 1):
            c = comb(d, j) if j else 1
            if j not in best or c * best[j][1] > best[j][0] * size:
                best[j] = (c, size)
    return sum((2 if j else 1) * F(a, b) ** 2 for j, (a, b) in best.items())


def part4():
    for K, d in ((1, 10), (2, 38), (3, 86), (5, 237)):
        lo, hi = square(d - 1, d // 3), square(d, (d + 1) // 3)
        assert lo <= K * K < hi
        print(f"4. r=floor((d+1)/3): the exact limit bound for the l^2 norm exceeds {K} at d={d} ({float(hi)**0.5:.4f}), not at d={d-1} ({float(lo)**0.5:.4f})")


if __name__ == "__main__":
    part1()
    part2(2, 1, (5, 20, 80), 2)
    part2(3, 1, (5, 20, 50), 2)
    part2(4, 1, (5, 12), 2)
    part2(5, 2, (4, 7), 2)
    part2(5, 2, (7,), 1)
    part3()
    part4()
