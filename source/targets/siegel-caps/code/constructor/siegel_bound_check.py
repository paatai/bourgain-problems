"""Evidence for Corollary 2.6 of CONSTRUCTOR.md (A(I_5,T) <~ det^eps g_1(T) g_3(T) for 4x4 T;
A(I_4,T) <~ det^eps g_2(T) for 3x3 T) by brute-force representation counts.

A(I_m,T) = #{X in Z^{m x n} : X^T X = T} is counted exactly by enumerating columns on spheres.
Families tested (m = 5): random Gram matrices of small integer 5x4 matrices; multiples t*T0;
block matrices M (+) (k) as in the complement trick of Section 8.3; Gram matrices X^T X with
X = Y G, G an integer matrix with large elementary divisors.  The script prints
max A/(g1 g3) and max A/(g1 g3 d(det)^2), and for M (+) (k) also the fixed-flag quantity
g1(M_A) g^(A) with A = {1,2,3} (BD's flag form), which is det M there and is far larger.
Run: python3 siegel_bound_check.py
"""
import math
import random
from itertools import combinations, product

import numpy as np
from sympy import Matrix, divisor_count

NMAX = 40


def sphere_points(m, nmax):
    r = int(math.isqrt(nmax))
    pts = {}
    for v in product(range(-r, r + 1), repeat=m):
        s = sum(x * x for x in v)
        if s <= nmax:
            pts.setdefault(s, []).append(v)
    return {k: np.array(v, dtype=np.int64) for k, v in pts.items()}


def orbit_size(v):
    """Size of the orbit of v under signed coordinate permutations."""
    m = len(v)
    a = sorted(abs(x) for x in v)
    size = math.factorial(m)
    for val in set(a):
        size //= math.factorial(a.count(val))
    return size * 2 ** sum(1 for x in a if x != 0)


def count_reps(T, S):
    """A(I_m,T); the first column runs over orbit representatives (nonnegative, decreasing)
    of the signed permutation group, weighted by orbit size (the group fixes I_m)."""
    n = len(T)
    for i in range(n):
        if T[i][i] not in S:
            return 0
    P = [S[T[i][i]] for i in range(n)]

    def rec(k, chosen):
        if k == n:
            return 1
        cand = P[k]
        mask = np.ones(len(cand), dtype=bool)
        for j, x in enumerate(chosen):
            mask &= cand @ x == T[j][k]
        tot = 0
        for y in cand[mask]:
            tot += rec(k + 1, chosen + [y])
        return tot

    tot = 0
    for x in P[0]:
        if all(x[i] >= x[i + 1] for i in range(len(x) - 1)) and x[-1] >= 0:
            tot += orbit_size(list(x)) * rec(1, [x])
    return tot


def gk(T, k):
    n = len(T)
    g = 0
    for R in combinations(range(n), k):
        for C in combinations(range(n), k):
            g = math.gcd(g, int(Matrix([[T[r][c] for c in C] for r in R]).det()))
    return abs(g)


def det(T):
    return int(Matrix(T).det())


def gram(X):
    X = np.array(X, dtype=np.int64)
    return (X.T @ X).tolist()


def main():
    rng = random.Random(7)
    S5 = sphere_points(5, NMAX)
    S4 = sphere_points(4, NMAX)
    results = []

    def test(T, tag):
        D = det(T)
        if D <= 0 or max(T[i][i] for i in range(4)) > NMAX:
            return None
        A = count_reps(T, S5)
        g1, g3 = gk(T, 1), gk(T, 3)
        dd = int(divisor_count(D))
        results.append((tag, A, g1, g3, D, dd, T))
        return A, g1, g3, D, dd

    for _ in range(200):
        X = [[rng.randint(-2, 2) for _ in range(4)] for _ in range(5)]
        test(gram(X), "random")
    for _ in range(40):
        X = [[rng.randint(-1, 1) for _ in range(4)] for _ in range(5)]
        T0 = gram(X)
        for t in (2, 3, 4, 5, 6, 7):
            test([[t * x for x in row] for row in T0], f"t={t}")
    for _ in range(40):
        Y = [[rng.randint(-1, 1) for _ in range(4)] for _ in range(5)]
        G = [[rng.choice([1, 2, 3, 4]) if i == j else (rng.randint(0, 3) if i < j else 0)
              for j in range(4)] for i in range(4)]
        X = (np.array(Y) @ np.array(G)).tolist()
        test(gram(X), "Y*G")
    blk = []
    for _ in range(60):
        X3 = [[rng.randint(-2, 2) for _ in range(3)] for _ in range(5)]
        M = gram(X3)
        dM = det(M)
        if dM <= 0:
            continue
        for k in range(1, 13):
            T = [M[0] + [0], M[1] + [0], M[2] + [0], [0, 0, 0, k]]
            r = test(T, "M+k")
            if r:
                blk.append((r[0], r[1], r[2], dM, k))

    A_over = max(r[1] / (r[2] * r[3]) for r in results)
    A_over_d = max(r[1] / (r[2] * r[3] * r[5] ** 2) for r in results)
    print(f"m=5,n=4: {len(results)} matrices with A computed, {sum(r[1] > 0 for r in results)} with A>0")
    print(f"  max A/(g1 g3)          = {A_over:.1f}")
    print(f"  max A/(g1 g3 d(det)^2) = {A_over_d:.2f}")
    for tag in ("random", "t=2", "t=3", "t=5", "t=7", "Y*G", "M+k"):
        rs = [r for r in results if r[0] == tag and r[1] > 0]
        if rs:
            print(f"  {tag:6s}: n={len(rs):4d} max A/(g1 g3)={max(r[1] / (r[2] * r[3]) for r in rs):8.1f}"
                  f"  max g1*g3={max(r[2] * r[3] for r in rs):8d}  max A={max(r[1] for r in rs)}")
    worst = sorted(results, key=lambda r: -r[1] / (r[2] * r[3]))[:5]
    print("  top 5 by A/(g1 g3): (tag, A, g1, g3, det, d(det))")
    for r in worst:
        print("   ", r[:6])
    fl = [b for b in blk if b[0] > 0]
    print(f"  M+k: max A/(flag bound g1(M) det M) = {max(b[0] / (b[1] * b[3]) for b in fl):.3f};"
          f" max A/(g1 g3) = {max(b[0] / (b[1] * b[2]) for b in fl):.1f};"
          f" median det M / g3 = {sorted(b[3] / b[2] for b in fl)[len(fl) // 2]:.1f}")

    res4 = []
    for _ in range(400):
        X = [[rng.randint(-2, 2) for _ in range(3)] for _ in range(4)]
        T = gram(X)
        D = det(T)
        if D <= 0:
            continue
        A = count_reps(T, S4)
        res4.append((A, gk(T, 2), D))
    for _ in range(60):
        X = [[rng.randint(-1, 1) for _ in range(3)] for _ in range(4)]
        T0 = gram(X)
        if det(T0) <= 0:
            continue
        for t in (2, 3, 4, 5, 6):
            T = [[t * x for x in row] for row in T0]
            if max(T[i][i] for i in range(3)) <= NMAX:
                res4.append((count_reps(T, S4), gk(T, 2), det(T)))
    print(f"m=4,n=3: {len(res4)} matrices; max A/g2 = {max(r[0] / r[1] for r in res4):.1f};"
          f" max A/(g2 d(det)^2) = {max(r[0] / (r[1] * int(divisor_count(r[2])) ** 2) for r in res4):.2f}")


if __name__ == "__main__":
    main()
