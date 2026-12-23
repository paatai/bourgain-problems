"""Audit, part 3: how large must the constant K in Theorem 2,  int |h| <= K int dist(h, R_+^n),  be?

(a) n = 1, the example of Section 8.1 of the claim itself: h = i(P_rho - 1) - Q_rho.   |h| >= |Q|,
    dist(h,R_+) <= |P-1| + Q_+ .  The ratio tends to 2 as rho -> 1 (logarithmically), and 2 is optimal for n = 1
    because |z| - Re z <= 2 dist(z, R_+).
(b) n > 1, scale invariant model.  F analytic and bounded in the strip 0 < Im s < pi, values in C^n.
    h(t) = F(log(t + i eps))/(t + i eps) - const  in the upper half plane, harmonic measure at i.  As eps -> 0 the
    logarithmic part dominates and the ratio in Theorem 2 tends to
        R(F) = mean_s( |F(s)| + |F(s+i pi)| ) / mean_s( dist(F(s),C) + dist(-F(s+i pi),C) ),     C = R_+^n.
    So every value R(F) is a rigorous lower bound for K_n (up to the accuracy of the quadrature).
    F constant in C gives 2.  L-periodic F = sum_k c_k exp(2 pi i k (s - i pi/2)/L), L-BFGS ascent on log R.
"""
import sys
import numpy as np
from scipy.optimize import minimize

print("(a) n = 1:   1-rho      ratio int|h| / int dist(h,R_+)")
for e in (1e-1, 1e-2, 1e-4, 1e-8, 1e-16, 1e-32, 1e-64, 1e-128):
    # substitution t = e*sinh(x): the circle integral of the exact kernel, 1-rho = e, on (-pi,pi)
    x = np.linspace(-np.arcsinh(np.pi / e), np.arcsinh(np.pi / e), 400001)
    t = e * np.sinh(x)
    w = e * np.cosh(x)
    rho = 1 - e
    den = e * e + 4 * rho * np.sin(t / 2) ** 2
    P = e * (1 + rho) / den
    Q = 2 * rho * np.sin(t) / den
    re, im = -Q, P - 1
    num = np.trapezoid(np.hypot(re, im) * w, x)
    d = np.where(re > 0, np.abs(im), np.hypot(re, im))
    print("            %8.0e   %.4f" % (e, num / np.trapezoid(d * w, x)))

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def make(n, K, L, G):
    k = np.arange(-K, K + 1)
    s = np.arange(G) * L / G
    B = np.exp(2j * np.pi * np.outer(k, s) / L) * np.exp(np.pi ** 2 * k / L)[:, None]      # lower edge
    T = np.exp(2j * np.pi * np.outer(k, s) / L) * np.exp(-np.pi ** 2 * k / L)[:, None]     # upper edge
    sc = 1 / np.cosh(np.pi ** 2 * k / L)
    return B * sc[:, None], T * sc[:, None]


def value_grad(c, B, T, eta):
    b, u = c @ B, c @ T
    def nd(z, sign):
        re = np.minimum(sign * z.real, 0) * sign
        n1 = np.sqrt(np.sum(np.abs(z) ** 2, 0) + eta ** 2)
        d1 = np.sqrt(np.sum(re ** 2 + z.imag ** 2, 0) + eta ** 2)
        return n1.mean(), d1.mean(), z / n1, (re + 1j * z.imag) / d1
    n1, d1, gn1, gd1 = nd(b, 1.0)
    n2, d2, gn2, gd2 = nd(u, -1.0)
    N, D = n1 + n2, d1 + d2
    G = b.shape[1]
    g = ((gn1 / N - gd1 / D) @ B.conj().T + (gn2 / N - gd2 / D) @ T.conj().T) / G
    return np.log(N / D), g


def ascend(c, B, T):
    n, m = c.shape
    c = c / np.sqrt(np.mean(np.sum(np.abs(c @ B) ** 2, 0) + np.sum(np.abs(c @ T) ** 2, 0)))
    for eta in (0.1, 0.03, 0.01, 0.003, 0.001):
        def f(x):
            cc = (x[:n * m] + 1j * x[n * m:]).reshape(n, m)
            v, g = value_grad(cc, B, T, eta)
            return -v, -np.concatenate([g.real.ravel(), g.imag.ravel()])
        x0 = np.concatenate([c.real.ravel(), c.imag.ravel()])
        r = minimize(f, x0, jac=True, method='L-BFGS-B', options=dict(maxiter=600, maxfun=800))
        c = (r.x[:n * m] + 1j * r.x[n * m:]).reshape(n, m)
        c = c / np.sqrt(np.mean(np.sum(np.abs(c @ B) ** 2, 0) + np.sum(np.abs(c @ T) ** 2, 0)))
    return c


print("(b) strip model; best R(F) found (2 = value of the constant function)")
for n in (1, 2, 3, 4, 8, 16, 32):
    best = (0, None)
    for L in (np.pi, 2 * np.pi, 4 * np.pi, 8 * np.pi):
        K = int(min(24, max(6, 3 * L)))
        B, T = make(n, K, L, 8 * K)
        for trial in range(4 if n <= 8 else 2):
            c = rng.normal(size=(n, 2 * K + 1)) + 1j * rng.normal(size=(n, 2 * K + 1))
            c *= np.exp(-0.15 * np.abs(np.arange(-K, K + 1)) * rng.uniform(0, 3))
            if trial % 2:
                c[:, K] += rng.uniform(0.5, 3) * np.sqrt(2 * K + 1)
            c = ascend(c, B, T)
            Bf, Tf = make(n, K, L, 64 * K)          # evaluation on a finer grid, no smoothing
            v = np.exp(value_grad(c, Bf, Tf, 0.0 + 1e-300)[0])
            if v > best[0]:
                best = (v, L / np.pi)
    print("   n = %3d   best R = %.4f   (period L = %.0f pi)" % (n, best[0], best[1]), flush=True)
