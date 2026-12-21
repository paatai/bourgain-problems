"""Numerical sanity check (not a proof) of Lemma V: Var(sum_a |sin(a y)|) <= 0.63 n for y uniform on [0, 2 pi).
The mean of a trigonometric polynomial of degree < M is computed exactly by an M-point Riemann sum; here the
functions are not polynomials, so we use a very fine grid and also compare one covariance with the series."""
from math import sin, pi


def var_X(A, M):
    s1 = s2 = 0.0
    for i in range(M):
        y = 2 * pi * (i + 0.5) / M
        x = sum(abs(sin(a * y)) for a in A)
        s1 += x
        s2 += x * x
    m1, m2 = s1 / M, s2 / M
    return m1, m2 - m1 * m1


def cov_series(a1, b1, terms=100000):
    return 8 / pi ** 2 * sum(1.0 / ((4 * m * m * b1 * b1 - 1) * (4 * m * m * a1 * a1 - 1)) for m in range(1, terms))


if __name__ == "__main__":
    M = 200000
    m1, v1 = var_X([1], M)
    m2, v2 = var_X([1, 3], M)
    print("Var|sin| = %.6f (exact 1/2 - 4/pi^2 = %.6f)" % (v1, 0.5 - 4 / pi ** 2))
    print("Cov(|sin y|, |sin 3y|): numeric %.6f, series %.6f" % ((v2 - 2 * v1) / 2, cov_series(1, 3)))
    for A in ([1, 2, 4, 8, 16, 32], list(range(1, 41)), [3 ** j for j in range(8)], list(range(2, 81, 2)),
              [1, 11, 12, 13, 85, 98, 99, 197]):
        mean, v = var_X(A, M)
        print("n = %d  mean/n = %.4f (2/pi = %.4f)  Var/n = %.4f" % (len(A), mean / len(A), 2 / pi, v / len(A)),
              A[:8], "...")
