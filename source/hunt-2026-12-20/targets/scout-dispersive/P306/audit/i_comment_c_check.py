# AI-generated check for AUDIT-PAPER.md (P306), fix F3: the explicit points of comment (c) for d = 2, 3, 4.
# u_1(x) = measure of the ball around the north pole with x on its boundary, further coordinates in the same way, last one = angle/(2 pi).
# Tests: u_1(-x) = 1 - u_1(x); N * sep(y_1..y_N) stays away from 0; the points equidistribute (means of some even harmonics of degree 2 and 4).
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy.special import betainc, betaincinv


def polar(u, d):
    """angle t in [0, pi] with c_d int_0^t sin^{d-1} = u; cos t from the incomplete beta function"""
    # (1 - cos t)/2 has the law Beta(d/2, d/2)
    return np.arccos(1 - 2 * betaincinv(d / 2, d / 2, u))


def points(N, d):
    primes = [2, 3, 5, 7, 11][:d]
    j = np.arange(1, N + 1)[:, None]
    u = (j * np.sqrt(np.array(primes, float))) % 1
    x = np.empty((N, d + 1))
    r = np.ones(N)
    for i in range(d - 1):
        t = polar(u[:, i], d - i)
        x[:, i] = r * np.cos(t)
        r = r * np.sin(t)
    x[:, d - 1] = r * np.cos(2 * np.pi * u[:, d - 1])
    x[:, d] = r * np.sin(2 * np.pi * u[:, d - 1])
    return x, u


for d in (2, 3, 4):
    x, u = points(3000, d)
    u1 = lambda y: betainc(d / 2, d / 2, (1 - y[:, 0]) / 2)
    print("d=%d: max |norm-1| %.1e, max |u_1(x)-u| %.1e, max |u_1(-x)-1+u_1(x)| %.1e" % (
        d, np.abs(np.linalg.norm(x, axis=1) - 1).max(), np.abs(u1(x) - u[:, 0]).max(), np.abs(u1(-x) - 1 + u1(x)).max()))
    g = np.abs(x @ x.T)
    np.fill_diagonal(g, 0)
    for N in (10, 30, 100, 300, 1000, 3000):
        sep = min(1.0, np.arccos(min(1.0, g[:N, :N].max())))
        y = x[:N]
        m2 = (y.T @ y) / N - np.eye(d + 1) / (d + 1)
        m4 = (y ** 4).mean(axis=0) - 3.0 / ((d + 1) * (d + 3))
        print("   N=%5d: N*sep = %8.3f   degree 2: %.1e   degree 4: %.1e" % (N, N * sep, np.abs(m2).max(), np.abs(m4).max()))
