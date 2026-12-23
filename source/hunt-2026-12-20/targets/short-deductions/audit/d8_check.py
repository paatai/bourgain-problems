"""Finite checks for claim D8 (P035), Steps 2 to 4.  Exact rational/integer arithmetic, one core.

(i)   r_1..r_J are orthonormal for the average over a period (Bessel's inequality of Step 3);
(ii)  the average of |r_j(x-1)-r_j(x)| is 2^(2-j);
(iii) the data f of Step 4 are 1-Lipschitz for the maximum metric on the union of the rows, for all
      sign patterns b in {-1,0,1}^J (extreme points and zeros), J <= 4, brute force over a window;
(iv)  a_j on the row z + 2^(j+1) mod W equals b_j for j <= J and 0 for j > J (for j <= J+6);
(v)   the squares S_k = c_k + delta_k[-k,k]^2 with c_k = (2^-k, 1/2), k delta_k = 2^-k/20 satisfy
      dist(S_k,S_l) > 2(k delta_k + l delta_l).
"""
import itertools
from fractions import Fraction

import numpy as np


def r(j, x):
    return np.where((x % 2**j) < 2 ** (j - 1), 1, -1)


def H(j, x):
    t = x % 2**j
    return np.where(t <= 2 ** (j - 1), t, 2**j - t)


x = np.arange(2**10)
R = np.array([r(j, x) for j in range(1, 11)])
print("(i)  orthonormal:", np.array_equal(R @ R.T, 2**10 * np.eye(10, dtype=int)))
print("(ii) mean |r_j(x-1)-r_j(x)| = 2^(2-j):",
      all(Fraction(int(np.abs(r(j, x - 1) - r(j, x)).sum()), 2**10) == Fraction(4, 2**j) for j in range(1, 11)))
for j in range(1, 11):
    assert np.array_equal(H(j, x + 1) - H(j, x), r(j, x)) and H(j, x).min() == 0 and H(j, x).max() == 2 ** (j - 1)

ok3 = ok4 = True
for J in range(1, 5):
    W = 2 ** (J + 5)
    z = 3 % W
    off = {0: 0}
    for j in range(1, J + 4):
        off[2 ** (j + 1)] = j if j <= J else 0
    rows = []
    for lift in range(-1, 3):
        for o, t in off.items():
            rows.append((z + o + lift * W, t))
    X = np.arange(0, 2 ** (J + 1) + 1)
    for b in itertools.product((-1, 0, 1), repeat=J):
        val = np.array([(b[t - 1] * H(t, X) if t else 0 * X) for _, t in rows])
        for (y1, t1), v1 in zip(rows, val):
            for (y2, t2), v2 in zip(rows, val):
                D = np.maximum(np.abs(X[:, None] - X[None, :]), abs(y1 - y2))
                if (np.abs(v1[:, None] - v2[None, :]) > D).any():
                    ok3 = False
        for j in range(1, J + 7):
            o = 2 ** (j + 1) % W
            assert o in off, (J, j)
            t = off[o]
            P = np.arange(2 ** max(j, J))
            f = lambda q: b[t - 1] * H(t, q) if t else 0 * q
            a = Fraction(int((r(j, P) * (f(P + 1) - f(P))).sum()), len(P))
            if a != (b[j - 1] if j <= J else 0):
                ok4 = False
print("(iii) 1-Lipschitz on the rows, J <= 4:", ok3)
print("(iv)  a_j on the rows z+2^(j+1):", ok4)
ok5 = True
for k in range(1, 40):
    for l in range(k + 1, 41):
        ek, el = Fraction(1, 20 * 2**k), Fraction(1, 20 * 2**l)
        if not Fraction(1, 2**k) - Fraction(1, 2**l) - ek - el > 2 * (ek + el):
            ok5 = False
print("(v)   separation of the squares:", ok5)
