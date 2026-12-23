"""Theorem 4, the products its hypothesis misses: A_n = B_n u {g_n}, B_n a subgroup of order 2^n of (Z/2)^(n+1), g_n not in B_n.

theta(A_n) >= |B_n| (use D_{B_n}), so |A_n|/theta(A_n) <= 1 + 2^-n and sum log(|A_n|/theta(A_n)) < infinity: Theorem 4 says
nothing about prod A_n.  But qc(A_n) stays away from 1, and qc is multiplicative, so prod A_n is not quasi-Cohen.
Exact rational simplex for qc; theta = min ||Phi||_inf over Phi^ = 1 on A by the same exact simplex (real characters)."""
from fractions import Fraction as Fr
from itertools import product

from lp_tools import exact_qc, exact_simplex


def walsh(n):
    pts = list(product((0, 1), repeat=n))
    return pts, {i: [Fr((-1) ** sum(a * b for a, b in zip(g, x))) for x in pts] for i, g in enumerate(pts)}


def theta(rows, A, n):
    """min t : -t <= 1_A^ (x) + sum_{off A} c_g g(x) <= t."""
    N = 2 ** n
    off = [i for i in range(N) if i not in A]
    m = len(off)
    base = [sum(rows[i][x] for i in A) for x in range(N)]
    # variables: c+ (m), c- (m), t, slack+ (N), slack- (N)
    Aeq, b = [], []
    for x in range(N):
        for s, sg in enumerate((1, -1)):
            row = [sg * rows[g][x] for g in off] + [-sg * rows[g][x] for g in off] + [Fr(-1)] + [Fr(0)] * (2 * N)
            row[2 * m + 1 + s * N + x] = Fr(1)
            Aeq.append(row)
            b.append(-sg * base[x])
    c = [Fr(0)] * (2 * m) + [Fr(1)] + [Fr(0)] * (2 * N)
    v, _ = exact_simplex(c, Aeq, b)
    return v


prod_ratio = Fr(1)
for n in range(1, 5):
    pts, rows = walsh(n + 1)
    A = [i for i, g in enumerate(pts) if g[0] == 0] + [next(i for i, g in enumerate(pts) if g[0] == 1)]
    q, _ = exact_qc(rows, A, [i for i in range(len(pts)) if i not in A])
    th = theta(rows, A, n + 1) if n <= 3 else None
    print(f"n={n}: |A_n|={len(A)}, theta(A_n)={th}, |A_n|/theta(A_n)={None if th is None else Fr(len(A)) / th}, qc(A_n)={q} = {float(q):.4f}")
