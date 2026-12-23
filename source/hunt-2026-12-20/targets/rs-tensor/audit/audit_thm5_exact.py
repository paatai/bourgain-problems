#!/usr/bin/env python3
"""Independent exact check of Theorem 5 (auditor's script, not the constructor's).

Differences from check_k2_counterexample.py:
 * the space T = U x Y and the functions F_i = sqrt2*psi_i are tabulated point by point in pure Python
   integers; the characters are built from the group law of Z_2^L (tuples), not from bit tricks;
 * the RS average is computed by brute force over ALL 2^(2N) sign vectors and ALL points of T, directly from
   the table of the F_i (no splitting into A(x)+B(y));
 * the 2-fold tensor norm is computed by brute force over all pairs (s,s') directly from products of the
   F_i, without the identity f(x)f - g(x)g = u(x)v + v(x)u;
 * the exact RS constant (real coefficients) is obtained from convexity + symmetry, and is checked by
   exact evaluation on many other coefficient vectors;
 * the "one infinite system" of Step 6 is tested on a product of two blocks, exactly.
All norms below are exact rationals times a power of sqrt2.
"""
from fractions import Fraction as Fr
from itertools import product
import math
import random

random.seed(372)


def vectors(L):
    return list(product((0, 1), repeat=L))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) % 2


def build(L, thr2):
    """thr2 = square of the threshold t (kept exact as a float only for the proof threshold).
    Returns U (list of sign tuples), Y, table W[y][n], number of cube points."""
    Y = vectors(L)
    idx = [n for n in Y if any(n)]                 # non-zero characters
    N = len(idx)
    W = {y: tuple(1 - 2 * dot(n, y) for n in idx) for y in Y}
    U = []
    for x in product((1, -1), repeat=N):
        m = max(abs(sum(a * b for a, b in zip(x, W[y]))) for y in Y)
        if m * m <= thr2:
            U.append(x)
    return U, Y, W, N, idx


def table(U, Y, W, N):
    """rows: points of T; columns: F_1..F_N, G_1..G_N with F = sqrt2 f = x + w, G = sqrt2 g = x - w"""
    rows = []
    for x in U:
        for y in Y:
            w = W[y]
            rows.append(tuple(x[n] + w[n] for n in range(N)) + tuple(x[n] - w[n] for n in range(N)))
    return rows


def main():
    print("A. exhaustive exact checks of Theorem 5, small L")
    for L in (1, 2, 3):
        N = 2 ** L - 1
        thr2 = 2 * N * math.log(4 * N + 4)
        U, Y, W, N, idx = build(L, thr2)
        rows = table(U, Y, W, N)
        T = len(rows)
        p = Fr(len(U), 2 ** N)
        # orthonormality + mean zero, straight from the table
        ok_on = all(sum(r[i] * r[j] for r in rows) == (2 * T if i == j else 0)
                    for i in range(2 * N) for j in range(2 * N))
        ok_mean = all(sum(r[i] for r in rows) == 0 for i in range(2 * N))
        ok_bd = max(abs(v) for r in rows for v in r)       # |psi| = this / sqrt2
        # 2-fold tensor norm of c = (1/(2N)) (1,..,1,-1,..,-1), brute force over pairs
        # sum c_i psi_i(s) psi_i(s') = (1/(2N)) * (1/2) * sum_n (F F' - G G')
        best = 0
        distinct = sorted(set(rows))
        for r in distinct:
            for q in distinct:
                v = abs(sum(r[i] * q[i] for i in range(N)) - sum(r[i] * q[i] for i in range(N, 2 * N)))
                if v > best:
                    best = v
        norm2 = Fr(best, 4 * N)
        maxS = max(abs(sum(a * b for a, b in zip(x, W[y]))) for x in U for y in Y)
        print(f"  L={L} N={N} t_N={math.sqrt(thr2):.4f} |U|={len(U)} p={p} |T|={T}: orthonormal {ok_on},"
              f" mean zero {ok_mean}, max|psi|={ok_bd}/sqrt2; max|S_x(y)|={maxS};"
              f" ||sum c psi(x)psi|| = {norm2} (= maxS/N: {norm2 == Fr(maxS, N)}), K2 >= {1 / norm2}")

    print("B. exact RS averages by brute force over all signs and all points (no splitting)")
    import numpy as np
    for L in (1, 2, 3):
        N = 2 ** L - 1
        thr2 = 2 * N * math.log(4 * N + 4)
        U, Y, W, N, idx = build(L, thr2)
        rows = np.array(sorted(set(table(U, Y, W, N))), dtype=np.int64)       # |T| x 2N
        p = Fr(len(U), 2 ** N)
        S = np.array(list(product((1, -1), repeat=2 * N)), dtype=np.int64)    # all sign vectors

        def rs(c):
            """E || sum eps_i c_i F_i ||_inf, exact rational (c integer vector)"""
            tot = 0
            C = np.array(c, dtype=np.int64)
            for chunk in np.array_split(S, max(1, len(S) // 4096)):
                tot += int(np.abs((chunk * C) @ rows.T).max(axis=1).sum())
            return Fr(tot, len(S))
        uni = rs([1] * (2 * N))                 # minimiser on the simplex by convexity + symmetry
        const = Fr(2 * N) / uni                 # RS constant = sqrt2 * const for real coefficients
        print(f"  L={L}: exact RS constant (real coeff., from the uniform vector) = sqrt2*{const}"
              f" = {math.sqrt(2) * float(const):.4f}  (Theorem 5(b): <= 4 sqrt2 = {4 * math.sqrt(2):.4f})")
        worst = None
        tests = 0
        cand = []
        for _ in range(60):
            c = [random.randint(-4, 4) for _ in range(2 * N)]
            cand.append(c)
        for n in range(N):
            cand.append([1 if i in (n, N + n) else 0 for i in range(2 * N)])
            cand.append([1 if i == n else 0 for i in range(2 * N)])
        cand.append([1] * N + [-1] * N)
        cand.append([1] * N + [0] * N)
        for y in Y:
            cand.append(list(W[y]) + [0] * N)
            cand.append(list(W[y]) + [-v for v in W[y]])
        ok = True
        for c in cand:
            l1 = sum(abs(v) for v in c)
            if l1 == 0:
                continue
            q = rs(c)
            tests += 1
            lower_paper = p * sum(max(abs(c[n]), abs(c[N + n])) for n in range(N))
            ok &= (q >= lower_paper)
            ok &= (q * const >= l1)             # the uniform vector is indeed the worst one
            r = q / l1
            worst = r if worst is None else min(worst, r)
        print(f"       {tests} further coefficient vectors: E||.|| >= p*sum max(|a|,|b|)/sqrt2 and"
              f" >= |c|_1/(sqrt2*{const}) hold exactly: {ok}; smallest ratio sqrt2*E||.||/|c|_1 = {worst}")

    print("C. Step 6 on two blocks (L=1 and L=2; product space), exact")
    data = []
    for L in (1, 2):
        N = 2 ** L - 1
        U, Y, W, N, idx = build(L, 2 * N * math.log(4 * N + 4))
        data.append((N, table(U, Y, W, N)))
    (N1, R1), (N2, R2) = data
    prod_rows = [r + q for r in R1 for q in R2]
    m = 2 * N1 + 2 * N2
    T = len(prod_rows)
    ok_on = all(sum(r[i] * r[j] for r in prod_rows) == (2 * T if i == j else 0) for i in range(m) for j in range(m))
    P = np.array(sorted(set(prod_rows)), dtype=np.int64)
    P1 = np.array(sorted(set(R1)), dtype=np.int64)
    P2 = np.array(sorted(set(R2)), dtype=np.int64)
    S = np.array(list(product((1, -1), repeat=m)), dtype=np.int64)
    ok = True
    worst = None
    for _ in range(200):
        c = np.array([random.randint(-5, 5) for _ in range(m)], dtype=np.int64)
        A = np.abs((S * c) @ P.T).max(axis=1)
        B1 = np.abs((S[:, :2 * N1] * c[:2 * N1]) @ P1.T).max(axis=1)
        B2 = np.abs((S[:, 2 * N1:] * c[2 * N1:]) @ P2.T).max(axis=1)
        ok &= bool((2 * A >= B1 + B2).all())
        l1 = int(np.abs(c).sum())
        if l1:
            r = Fr(int(A.sum()), len(S) * l1)
            worst = r if worst is None else min(worst, r)
    print(f"  orthonormal on the product: {ok_on}; ||F1+F2|| >= (||F1||+||F2||)/2 for all signs, 200 vectors: {ok};"
          f" smallest E||.||/|c|_1 = {float(worst) / math.sqrt(2):.4f} (needed >= 1/(8 sqrt2) = {1 / (8 * math.sqrt(2)):.4f})")


if __name__ == "__main__":
    main()
