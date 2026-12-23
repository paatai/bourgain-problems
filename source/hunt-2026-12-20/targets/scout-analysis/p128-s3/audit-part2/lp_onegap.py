"""One long gap (-R,0) and points b_k = q^k on the other side (audit of PART2.md): growth of the interpolation constant with the
number of points n for fixed delta. In log variables s = -e^sigma, x = e^xi:  F(xi) = (1/pi) int w(sigma) K(sigma-xi) dsigma,
K(t) = e^{2t}/(1+e^t)^2, v = w e^sigma, v' = w + w' =: G.  w = sum of cubic B-splines with step st.  Constraints: |F| <= 1 for x > 0
(all of E), |G| <= 1, and (if gap=True) |F| <= 1 inside the gap: F(sigma0) = -(1/pi) p.v. int G(sigma)/(1-e^{-(sigma-sigma0)}) dsigma,
computed with the quadrature nodes placed symmetrically to sigma0.
"""
import numpy as np, sys
from scipy.optimize import linprog


def B(t):                                                 # cubic B-spline, support [-2,2]
    a = np.abs(t); return np.where(a < 1, 2 / 3 - a ** 2 + a ** 3 / 2, np.where(a < 2, (2 - a) ** 3 / 6, 0.0))


def dB(t):
    a = np.abs(t); return np.sign(t) * np.where(a < 1, -2 * a + 1.5 * a ** 2, np.where(a < 2, -(2 - a) ** 2 / 2, 0.0))


def solve(h, n, st, pad=6.0, gap=True):
    xi = -h * np.arange(n); lo, hi = xi[-1] - pad, xi[0] + pad
    c = np.arange(lo, hi + st / 2, st); sg = np.linspace(lo - 2 * st, hi + 2 * st, int((hi - lo + 4 * st) / st) * 8 + 1); ds = sg[1] - sg[0]
    W = B((sg[:, None] - c[None, :]) / st); dW = dB((sg[:, None] - c[None, :]) / st) / st
    G = W + dW
    X = np.concatenate([np.linspace(lo - 8, hi + 8, int((hi - lo + 16) / (st / 2)) + 1), xi]); T = sg[None, :] - X[:, None]
    K = np.where(T > 0, 1 / (1 + np.exp(-np.abs(T))) ** 2, np.exp(2 * np.minimum(T, 0)) / (1 + np.exp(np.minimum(T, 0))) ** 2)
    A = K @ W * ds / np.pi; Ax = A[-n:]; best = 0
    sig = (-1.0) ** np.arange(n); m = len(c)
    if gap:
        s0 = sg[:-1:4] + ds / 2; A = np.vstack([-(1 / (1 - np.exp(-(sg[None, :] - s0[:, None])))) @ G * ds / np.pi, A])
    M = np.vstack([np.hstack([A, np.zeros((len(A), 1))]), np.hstack([-A, np.zeros((len(A), 1))]), np.hstack([G, np.zeros((len(G), 1))]),
                   np.hstack([-G, np.zeros((len(G), 1))]), np.hstack([-sig[:, None] * Ax, np.ones((n, 1))])])
    b = np.concatenate([np.ones(2 * len(A) + 2 * len(G)), np.zeros(n)]); cost = np.zeros(m + 1); cost[-1] = -1
    r = linprog(cost, A_ub=M, b_ub=b, bounds=[(None, None)] * m + [(0, None)], method="highs")
    return 1 / r.x[-1] if r.status == 0 and r.x[-1] > 0 else np.nan


if __name__ == "__main__":
    print("one gap, points q^k, alternating signs: constant 1/s; h = log 1/q, delta = 2h, lower bound (delta/16) exp(2 pi^2/delta) for n = infinity")
    for h, st in ((3.0, .5), (2.0, .4), (1.5, .3), (1.0, .25), (.5, .125)):
        v = [solve(h, n, st) for n in (1, 2, 3, 4, 5, 6, 8, 10, 14)]
        print("  h=%.2f delta=%.1f  n=1,2,3,4,5,6,8,10,14: " % (h, 2 * h) + " ".join("%.4g" % x for x in v) + "   bound %.4g" % (h / 8 * np.exp(np.pi ** 2 / h)), flush=True)
