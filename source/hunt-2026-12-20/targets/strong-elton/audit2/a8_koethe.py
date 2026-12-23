#!/usr/bin/env python3
"""AUDIT2, check 8: the lemmas behind Theorem 5 in the Koethe space X = l_1^P(l_inf^Q), ||f|| = sum_p max_q |f(p,q)|.

(SF) holds in X with D = sqrt(Q): E max_q |sum_i eps_i y_i(p,q)| <= (sum_q sum_i y_i(p,q)^2)^{1/2} <= sqrt(Q) max_q (...)^{1/2}.
For random unit vectors x_1..x_n (n <= 9):
  gamma   = min over l >= 0, |l|_1 = 1 of E||sum l_i r_i x_i||       (LP over all sign patterns; signs of l are irrelevant)
  alpha   = min over w >= 0, |w|_1 = 1 of ||max_i w_i |x_i| ||       (LP)          Lemma 7.3: alpha >= (gamma/D)^2
  alpha'  = max over admissible (nu_i) of min_i nu_i(|x_i|)          (dual side)   Lemma 7.4: alpha' = alpha
and, with the optimal nu, the key estimate ||sum_A l_i x_i|| >= sum_A |l_i| (d_i - W_A(i)) is tested for all A and random l.
Lemma 7.5 (colouring) is tested by brute force on random and on extremal weight matrices.
"""
import itertools
import os

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

HERE = os.path.dirname(os.path.abspath(__file__))


def norm(f):
    return np.abs(f).max(axis=1).sum()


def rs_constant(x):
    n, P, Q = x.shape
    R = [r for r in itertools.product((1, -1), repeat=n) if r[0] == 1]
    nz = len(R) * P
    A = lil_matrix((2 * nz * Q, n + nz))
    row = 0
    for a, r in enumerate(R):
        for p in range(P):
            for q in range(Q):
                for s in (1, -1):
                    for i in range(n):
                        A[row, i] = s * r[i] * x[i, p, q]
                    A[row, n + a * P + p] = -1
                    row += 1
    c = np.concatenate([np.zeros(n), np.full(nz, 1 / len(R))])
    res = linprog(c, A_ub=A.tocsr(), b_ub=np.zeros(row), A_eq=[[1] * n + [0] * nz], b_eq=[1], bounds=[(0, None)] * n + [(None, None)] * nz,
                  method="highs")
    assert res.status == 0
    return res.fun


def alpha_primal(x):
    n, P, Q = x.shape
    a = np.abs(x)
    A, b = [], []
    for i in range(n):
        for p in range(P):
            for q in range(Q):
                row = np.zeros(n + P)
                row[i] = a[i, p, q]
                row[n + p] = -1
                A.append(row)
                b.append(0)
    c = np.concatenate([np.zeros(n), np.ones(P)])
    res = linprog(c, A_ub=np.array(A), b_ub=b, A_eq=[[1] * n + [0] * P], b_eq=[1], bounds=[(0, None)] * (n + P), method="highs")
    assert res.status == 0
    return res.fun


def alpha_dual(x):
    n, P, Q = x.shape
    a = np.abs(x)
    nv = n * P * Q + 1
    A, b = [], []
    for i in range(n):
        row = np.zeros(nv)
        row[i * P * Q:(i + 1) * P * Q] = -a[i].ravel()
        row[-1] = 1
        A.append(row)
        b.append(0)
    for p in range(P):
        row = np.zeros(nv)
        for i in range(n):
            row[i * P * Q + p * Q:i * P * Q + (p + 1) * Q] = 1
        A.append(row)
        b.append(1)
    c = np.zeros(nv)
    c[-1] = -1
    res = linprog(c, A_ub=np.array(A), b_ub=b, bounds=[(0, None)] * nv, method="highs")
    assert res.status == 0
    return -res.fun, res.x[:-1].reshape(n, P, Q)


def main():
    out = []

    def log(s):
        print(s, flush=True)
        out.append(s)

    rng = np.random.default_rng(3)
    cnt = 0
    slack = []
    gap = 0
    keymin = 9
    for trial in range(60):
        n, P, Q = int(rng.integers(2, 8)), int(rng.integers(1, 7)), int(rng.integers(1, 4))
        kind = trial % 3
        if kind == 0:
            x = rng.normal(size=(n, P, Q))
        elif kind == 1:
            x = rng.integers(-1, 2, size=(n, P, Q)).astype(float)
        else:
            x = rng.normal(size=(n, P, Q)) * (rng.random((n, P, Q)) < 0.35)
        for i in range(n):
            if norm(x[i]) == 0:
                x[i, 0, 0] = 1
            x[i] /= norm(x[i])
        D = np.sqrt(Q)
        g = rs_constant(x)
        al = alpha_primal(x)
        al2, nu = alpha_dual(x)
        assert al >= (g / D) ** 2 - 1e-8, (g, D, al)
        gap = max(gap, abs(al - al2))
        slack.append(al / (g / D) ** 2)
        d = np.array([(nu[i] * np.abs(x[i])).sum() for i in range(n)])
        w = np.array([[(nu[j] * np.abs(x[i])).sum() for j in range(n)] for i in range(n)])
        assert (d >= al - 1e-8).all() and (w.sum(axis=1) <= 1 + 1e-8).all()
        for size in range(1, n + 1):
            for A in itertools.combinations(range(n), size):
                A = list(A)
                WA = np.array([sum(w[i, j] for j in A if j != i) for i in A])
                for _ in range(6):
                    l = rng.normal(size=size) * (rng.random(size) < 0.8)
                    lhs = norm(np.tensordot(l, x[A], axes=(0, 0)))
                    rhs = (np.abs(l) * (d[A] - WA)).sum()
                    assert lhs >= rhs - 1e-8
                    if np.abs(l).sum() > 0:
                        keymin = min(keymin, (lhs - rhs) / np.abs(l).sum())
        cnt += 1
    log(f"Lemmas 7.3, 7.4 and key estimate: {cnt} random systems in l_1(l_inf); primal and dual values agree up to {gap:.1e};"
        f" alpha/(gamma/D)^2 between {min(slack):.3f} and {max(slack):.3f} (must be >= 1); key estimate never violated"
        f" (smallest slack {keymin:.3f})")

    # Lemma 7.5
    cnt = 0
    worst = 0
    for trial in range(400):
        n = int(rng.integers(2, 9))
        t = int(rng.integers(1, 5))
        if t ** n > 70000:
            continue
        k = trial % 4
        if k == 0:
            w = rng.random((n, n))
        elif k == 1:  # functional digraph: one out-neighbour of weight 1
            w = np.zeros((n, n))
            for i in range(n):
                w[i, (i + int(rng.integers(1, n))) % n] = 1
        elif k == 2:  # regular tournament-like: uniform weight on the next k vertices of a cycle
            m = int(rng.integers(1, n))
            w = np.zeros((n, n))
            for i in range(n):
                for j in range(1, m + 1):
                    w[i, (i + j) % n] = 1
        else:
            w = np.exp(3 * rng.normal(size=(n, n)))
        np.fill_diagonal(w, 0)
        s = w.sum(axis=1)
        w = w / np.where(s > 0, s, 1)[:, None]
        best = 9
        for c in itertools.product(range(t), repeat=n - 1):
            c = np.array((0,) + c)
            v = (w * (c[:, None] == c[None, :])).sum(axis=1).max()
            best = min(best, v)
            if best == 0:
                break
        assert best <= 2 / t + 1e-12
        worst = max(worst, best * t / 2)
        cnt += 1
    log(f"Lemma 7.5: {cnt} weight matrices, a colouring with class weight <= 2/t always exists (largest best*t/2 = {worst:.3f})")
    open(os.path.join(HERE, "a8_koethe.out"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
