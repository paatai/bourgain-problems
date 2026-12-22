"""Optional remark to Theorem 3(iii) and Theorem 5(ii): the sum over all m-tuples with the weights prod |psi_j(x_j)|^(2q) is at most
sum_i 2^((1-i)(q-1)) sup_{A_i} |f|^(-s), where A_i = tuples with 2^-i < min_j |psi_j(x_j)|^2 <= 2^(1-i).  Reason: the smallest factor gives
2^((1-i)(q-1)), and sum_n |psi_n(x)|^2 = 1.  So q > 1 (instead of q > m) and q > 3m+2 (instead of q > 4m+1) are enough.
Random finite matrices, one core.   usage: python3 m_moments.py"""
import itertools
import numpy as np

rng = np.random.default_rng(5)
worst = 0.0
for trial in range(400):
    n = int(rng.integers(5, 11)); m = int(rng.integers(1, 4)); q = 1 + rng.random() * 3; s = rng.random() * 0.25
    eps = rng.choice([0.05, 0.3, 1.0])
    H = np.diag(rng.uniform(-1, 1, n)) + eps * (np.eye(n, k=1) + np.eye(n, k=-1))
    E, U = np.linalg.eigh(H)
    P = U ** 2
    x = rng.integers(0, n, m); c = rng.normal(size=m); c /= abs(c).max(); c0 = rng.normal() * rng.integers(0, 2)
    lhs = 0.0; sup = {}
    for T in itertools.permutations(range(n), m):
        w = np.array([P[x[j], T[j]] for j in range(m)])
        f = abs(sum(c[j] * E[T[j]] for j in range(m)) - c0) ** (-s)
        lhs += np.prod(w ** q) * f
        if w.min() > 0:
            i = int(np.floor(-np.log2(w.min()))) + 1
            sup[i] = max(sup.get(i, 0.0), f)
    rhs = sum(2.0 ** ((1 - i) * (q - 1)) * v for i, v in sup.items())
    assert lhs <= rhs * (1 + 1e-12), (trial, lhs, rhs)
    worst = max(worst, lhs / rhs)
print("400 random cases (n <= 10, m <= 3, 1 < q < 4): left side <= right side in all cases; largest quotient %.3f" % worst)
for m in (1, 2, 3, 5):
    print("m =", m, " Theorem 3(iii): q >", 1, "instead of q >", m, "   Theorem 5(ii): q >", 3 * m + 2, "instead of q >", 4 * m + 1)
