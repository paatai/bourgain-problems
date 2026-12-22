"""P301 audit: the set E of Theorem 2 and the integer linear form l(x) = x_1 + x_2 - x_3.

(1) exact arithmetic: every hole of stage i lies in {x : l(x) mod rho_i in rho_i/M_i * [1/2 - sqrt(3)/4, 1/2 + sqrt(3)/4]},
    so the holes of stage i lie in {l(x) in S_i} with |S_i| = 2 pi * (sqrt(3)/2) / M_i.
(2) numerically: for g >= 0 on the circle, int_0^{2pi} int g(l(x)) |e^{it Delta}u|^2 dx dt <= 2 (int g) ||u||^2.
(3) the code (a, b, ab): the pairs of coordinates are still injective outside at most 2M-1 points, and l takes
    about M different values. Not a repair, only a test of the remark that a non-linear code is different.
"""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt

import numpy as np
from sympy import isprime


def code(a, b, d, M):
    return tuple([a % M, b % M] + [(a + m * b) % M for m in range(1, d - 1)])


# (1) unit: rho = 1, corner of the cube C = integer vector (irrelevant for l mod 1), centre = (c_j + 1/2)/M
for d in range(3, 9):
    for M in [p for p in range(d + 1, 60) if isprime(p)]:
        for a, b in product(range(M), repeat=2):
            c = code(a, b, d, M)
            l_centre = F(2 * c[0] + 1, 2 * M) + F(2 * c[1] + 1, 2 * M) - F(2 * c[2] + 1, 2 * M)
            assert l_centre % 1 == F(1, 2 * M)
# radius 1/(4M), |l(x) - l(centre)| <= sqrt(3)/(4M) < 1/(2M)
assert sqrt(3) / 4 < 0.5
print("(1) d=3..8, primes d<M<60: l(centre) = rho/(2M) mod rho for ALL holes; l(hole) within sqrt(3)/4 * rho/M of it")
P1 = 3
tail = [2 * pi * (sqrt(3) / 2) * sum(2.0 ** -p for p in range(P1 + n, P1 + 60)) for n in range(6)]
print("    upper bound for |S^(n)| = |union of S_i, i>n| on the circle (P_1=3), n=0..5:",
      " ".join("%.3f" % t for t in tail))


# (2) operator norm of int_0^{2pi} int g(l(x)) |U_0 u|^2 on frequencies |k_j| <= N, block by block |k|^2 = m
def norm_form(d, N, ghat):
    n = np.array([1, 1, -1] + [0] * (d - 3))
    ks = np.array(list(product(range(-N, N + 1), repeat=d)))
    q = (ks ** 2).sum(1)
    best = 0.0
    for m in np.unique(q):
        K = ks[q == m]
        diff = K[None, :, :] - K[:, None, :]
        j = diff[:, :, 0]
        ok = (diff == j[:, :, None] * n[None, None, :]).all(2)
        assert ok.sum(1).max() <= 2
        A = np.where(ok, ghat(j), 0)
        best = max(best, np.linalg.norm(A, 2))
    return best


def ghat_factory(width, P):
    """g = indicator of the P intervals of length width*2pi/P in the circle; Fourier coefficients of g / mean."""
    def ghat(j):
        j = np.asarray(j)
        return np.where(j % P == 0, np.sinc(j * width / P), 0.0) * np.exp(-1j * np.pi * j * width / P)
    return ghat


for d, N in ((3, 7), (4, 4)):
    for width, P in ((0.1, 1), (0.02, 3)):
        v = norm_form(d, N, ghat_factory(width, P))
        assert v <= 2 + 1e-12
        print("(2) d=%d, |k_j|<=%d, g = 1_S with %d interval(s), |S|/2pi=%.2f: sup of the quadratic form / (int g) = %.4f <= 2"
              % (d, N, P, width, v))

# (3) the non-linear code (a, b, ab) for d = 3
for M in (11, 31, 101):
    pts = [(a, b, a * b % M) for a in range(M) for b in range(M)]
    inj = [len({(c[j], c[k]) for c in pts}) for j, k in ((0, 1), (0, 2), (1, 2))]
    lvals = len({(c[0] + c[1] - c[2]) % M for c in pts})
    print("(3) M=%d: code (a,b,ab): number of different cells in the three coordinate planes %s of %d; "
          "values of c_1+c_2-c_3 mod M: %d (linear code: 1)" % (M, inj, M * M, lvals))
    assert min(inj) >= M * M - 2 * M + 1
