"""Tests of statements that are new in the paper (illustrations; one core, a few minutes).
 A. Theorem 4(i), (1.5): smallest value over all m-tuples of eigenfunctions of the largest m x m minor of (|psi_j(y)|^2).
    The theorem gives P(that value <= delta) <= C n^K delta^{s/(1-s)}, s/(1-s) -> 1/(m^2+m).  We print the empirical exponent.
    Step 3 of Lemma 21 is tested as an inequality: largest minor >= smin^m (m n)^{-m/2}... with smin = smallest singular value.
 B. Theorem 3(i), last sentence / Theorem 5(iv): number of k in K with M <= |k| < 2M and |k_{m-1}|+|k_m| <= 2 is <= C M^{m-2};
    |k'| >= (1+|k|)/2;  measure of {E: |k'.E| < delta} for k' = (k,s1,s2), entries +-2 included (exact quasi-random count).
 C. Lemma 25: sup_y sum_n exp(-alpha|x_n-y|)/(1+|y|) and the number of eigenfunctions with the same centre (d = 1, 2).
 D. Theorem 3(iii): at most 2^i eigenfunctions with |psi_n(x)|^2 > 2^{-i};  prod_j|psi_j(x_j)|^{2q} <= 2^{(1-i)q}.
 E. Proposition 6: tau_r and the form of (P3) after cancellation: |k| <= r, 1 <= m' <= 2r, k != 0 iff the multisets differ.
"""
import itertools
import math
import random
from collections import Counter

import numpy as np

rng = np.random.default_rng(20261222)
random.seed(5)


def ham(shape, eps, W):
    n = int(np.prod(shape))
    idx = np.arange(n).reshape(shape)
    H = np.zeros((n, n))
    for ax in range(len(shape)):
        a = np.take(idx, range(shape[ax] - 1), axis=ax).ravel()
        b = np.take(idx, range(1, shape[ax]), axis=ax).ravel()
        H[a, b] = H[b, a] = eps
    H[np.arange(n), np.arange(n)] = rng.uniform(-W, W, n)
    return H


print("A. largest minor, smallest over the tuples")
for m, shape, eps, W, samples in ((2, (24,), 1.0, 2.0, 3000), (2, (5, 5), 0.5, 2.0, 3000), (3, (10,), 1.0, 2.0, 1500)):
    n = int(np.prod(shape))
    sites = np.array(list(itertools.combinations(range(n), m)))
    vals, viol, zero = [], 0, 0
    for _ in range(samples):
        w, U = np.linalg.eigh(ham(shape, eps, W))
        P = (U ** 2).T                                                  # rows: eigenfunctions, columns: sites
        worst = np.inf
        for tup in itertools.combinations(range(n), m):
            A = P[list(tup)]
            if m == 2:
                M = np.abs(A[0][:, None] * A[1][None, :] - A[0][None, :] * A[1][:, None]).max()
            else:
                M = np.abs(np.linalg.det(A[:, sites].transpose(1, 0, 2))).max()
            worst = min(worst, M)
        if m == 2:
            smin = min(np.linalg.svd(P[list(t)], compute_uv=False)[-1] for t in random.sample(list(itertools.combinations(range(n), 2)), 20))
        vals.append(worst)
        # inequality of Step 3 for 20 random tuples
        for t in random.sample(list(itertools.combinations(range(n), m)), 20):
            A = P[list(t)]
            s = np.linalg.svd(A, compute_uv=False)[-1]
            big = np.abs(np.linalg.det(A[:, sites].transpose(1, 0, 2))).max()
            viol += big < s ** m * n ** (-m / 2) * (1 - 1e-9)
        zero += worst == 0
    v = np.sort(vals)
    q1, q2 = v[int(0.01 * samples)], v[int(0.1 * samples)]
    print(f"  m={m} box={shape} eps={eps}: 1% quantile {q1:.2e}, 10% quantile {q2:.2e}, empirical exponent {math.log(10)/math.log(q2/q1):.2f}"
          f" (theorem: every exponent < {1/(m*m+m):.3f}); zero minors {zero}; violations of the minor inequality {viol}")

print("B. entries +-2")
for m in (3, 4):
    b = m - 2
    ratios = []
    for M in (1, 2, 4, 8):
        cnt = 0
        rg = range(-(2 * M - 1), 2 * M)
        for head in itertools.product(rg, repeat=b):
            for s1 in range(-2, 3):
                for s2 in range(-2, 3):
                    if abs(s1) + abs(s2) <= 2:
                        k = head + (s1, s2)
                        if M <= max(map(abs, k)) < 2 * M:
                            cnt += 1
                            assert max(map(abs, k)) >= (1 + max(map(abs, head))) / 2
        ratios.append(cnt / M ** b)
    print(f"  m={m}: #K-shell / M^(m-2) =", [round(r, 1) for r in ratios], "(bounded)")
N = 400000
E = rng.uniform(-1, 1, (N, 3))
worst = 0
for k in ((1, 2, 0), (3, -2, 0), (0, 2, 0), (0, 0, -2), (5, 1, -1), (7, 0, 2), (0, 1, 1)):
    for delta in (0.3, 0.1, 0.03):
        meas = 8 * np.mean(np.abs(E @ np.array(k)) < delta)
        worst = max(worst, meas / (2 * delta / max(map(abs, k)) * 4))
print(f"  measure of the slab / (2 delta/|k'| (2W1)^(m-1)) <= {worst:.3f} (theory: <= 1 up to the sampling error)")

print("C. Lemma 25")
for shape, eps, W in (((301,), 1.0, 2.0), ((301,), 1.0, 6.0), ((23, 23), 0.3, 3.0)):
    n = int(np.prod(shape))
    coords = np.array(list(np.ndindex(shape))) - np.array(shape) // 2
    mult, sup = 0, 0.0
    for _ in range(10):
        w, U = np.linalg.eigh(ham(shape, eps, W))
        c = np.argmax(np.abs(U), axis=0)
        mult = max(mult, max(Counter(c).values()))
        X = coords[c]
        for y in coords[:: max(1, n // 60)]:
            s = np.exp(-0.5 * np.abs(X - y).max(axis=1)).sum()
            sup = max(sup, s / (1 + np.abs(y).max()))
    print(f"  box={shape} W={W}: at most {mult} eigenfunctions with the same centre; sup_y sum/(1+|y|) = {sup:.2f}")

print("D. counting in Theorem 3(iii) and 5(ii)")
bad = 0
for _ in range(20):
    w, U = np.linalg.eigh(ham((60,), 1.0, 3.0))
    P = U ** 2
    for x in range(60):
        for i in range(1, 12):
            bad += (P[x] > 2.0 ** -i).sum() > 2 ** i
        for _ in range(20):
            t = rng.integers(0, 60, 3)
            y = rng.integers(0, 60, 3)
            pr = P[y, t]
            i = math.floor(-math.log2(pr.min())) + 1 if pr.min() < 1 else 1
            if not 2.0 ** -i < pr.min() <= 2.0 ** (1 - i):
                i += 1 if pr.min() <= 2.0 ** -i else -1
            assert 2.0 ** -i < pr.min() <= 2.0 ** (1 - i)
            bad += np.prod(pr) ** 3 > 2.0 ** ((1 - i) * 3) * (1 + 1e-12)
print("  violations", bad)

print("E. Proposition 6")
bad = 0
for r in range(1, 5):
    for _ in range(3000):
        n = [random.randint(1, 5) for _ in range(r)]
        mm = [random.randint(1, 5) for _ in range(r)]
        k = Counter(n)
        k.subtract(Counter(mm))
        k = {a: b for a, b in k.items() if b}
        same = sorted(n) == sorted(mm)
        bad += (len(k) == 0) != same
        if k:
            bad += not (1 <= len(k) <= 2 * r and max(map(abs, k.values())) <= r)
    for d in range(1, 5):
        for mp in range(1, 2 * r + 1):
            bad += not 2 * d * r * (4 * r * r + 2 * r + 1) + 1 > d * mp * (mp * mp + mp + 1)
            bad += not d * (4 * r + 5) + 1 > d * (2 * mp + 5)
print("  violations", bad)
