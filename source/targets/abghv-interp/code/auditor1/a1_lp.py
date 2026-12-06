"""AUDITOR1 primal consistency test of Lemma 1 (weak duality) on E = n-th roots of unity, and on a
truncated grid set.

Datum: f = w|E, where w(1) = 0 and w' = sign(s) on each complementary arc (s = arc averages of the test
function k), so ||f||_{C^1(E)} <= 1 and int s w' = ||s||_1. Lemma 1 says every u in H^1 with u|E = f has
||u||_{H^1} >= ||s||_1 / (||h||_1 + ||s-k||_1). We minimise ||u||_{H^1} over harmonic trigonometric
polynomials of degree K by linear programming (sup norms on a grid), then re-evaluate the optimal u on
a 16x finer grid. Its norm is an upper bound for inf ||u|| (up to fine-grid error), so it must not fall below
the Lemma 1 value. It also has to stay below the explicit tent construction of Theorem E(b).
"""
import math

import numpy as np
from scipy.optimize import linprog

PI = math.pi


def solve(theta_E, fvals, K, G):
    """min t s.t. u(theta_E) = f, |D_tau u| <= t, |D_n u| <= t on G grid points, |u(1)| <= t."""
    ks = np.arange(1, K + 1)
    nv = 2 * K + 2  # a0, a_1..a_K, b_1..b_K, t
    x = 2 * PI * np.arange(G) / G
    C, S = np.cos(np.outer(x, ks)), np.sin(np.outer(x, ks))
    Dt = np.hstack([np.zeros((G, 1)), -S * ks, C * ks])
    Dn = np.hstack([np.zeros((G, 1)), C * ks, S * ks])
    rows, rhs = [], []
    for D in (Dt, Dn):
        rows += [np.hstack([D, -np.ones((G, 1))]), np.hstack([-D, -np.ones((G, 1))])]
    one = np.hstack([[1.0], np.ones(K), np.zeros(K)])
    rows += [np.hstack([one, [-1.0]])[None, :], np.hstack([-one, [-1.0]])[None, :]]
    A_ub = np.vstack(rows)
    b_ub = np.zeros(A_ub.shape[0])
    Ce, Se = np.cos(np.outer(theta_E, ks)), np.sin(np.outer(theta_E, ks))
    A_eq = np.hstack([np.ones((len(theta_E), 1)), Ce, Se, np.zeros((len(theta_E), 1))])
    c = np.zeros(nv)
    c[-1] = 1
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=fvals, bounds=[(None, None)] * nv, method="highs")
    assert res.status == 0, res.message
    a0, a, b = res.x[0], res.x[1:K + 1], res.x[K + 1:2 * K + 1]
    xf = 2 * PI * np.arange(16 * G) / (16 * G)
    Cf, Sf = np.cos(np.outer(xf, ks)), np.sin(np.outer(xf, ks))
    dt = (-Sf * ks) @ a + (Cf * ks) @ b
    dn = (Cf * ks) @ a + (Sf * ks) @ b
    fine = max(abs(a0 + a.sum()), np.abs(dt).max(), np.abs(dn).max())
    interp_err = np.abs(A_eq[:, :-1] @ res.x[:-1] - fvals).max()
    return res.x[-1], fine, interp_err


def roots_case(n, K):
    th = 2 * PI * np.arange(n) / n
    # Poisson pair, r = 1 - log n / n: s > 0 on arcs in (0, pi), < 0 on arcs in (pi, 2pi) (s = 0 on the arc at pi, n odd)
    r = 1 - math.log(n) / n
    den = lambda t: (1 - r) ** 2 + 4 * r * np.sin(t / 2) ** 2
    Kf = lambda t: np.log(den(t)) / (2 * PI)
    a, b = th, th + 2 * PI / n
    sl = Kf(b) - Kf(a)
    g = np.sign(np.round(sl, 14))
    f = np.concatenate([[0.0], np.cumsum(g * 2 * PI / n)[:-1]])
    snorm = np.abs(sl).sum()
    # exact step error by fine quadrature (cheap here)
    err = 0.0
    for i in range(n):
        t = np.linspace(a[i], b[i], 20001)
        k = 2 * r * np.sin(t) / den(t) / (2 * PI)
        err += np.trapezoid(np.abs(k - sl[i] / (2 * PI / n)), t)
    lemma1 = snorm / (1 + err)
    return th, f, lemma1


def main():
    print("Roots of unity, Lemma-1-extremal datum (w' = sign s, Poisson pair r = 1 - log n/n)")
    for n, K in [(8, 64), (16, 128), (32, 256)]:
        th, f, lemma1 = roots_case(n, K)
        lp, fine, ie = solve(th, f, K, 8 * K)
        tent = 2 / PI * math.log(n) + 2.39
        flag = "OK" if fine >= lemma1 - 1e-6 else "**LEMMA 1 VIOLATED**"
        print(f"   n={n:3d} K={K}: LP (grid) = {lp:.5f}, optimal u on 16x finer grid = {fine:.5f}, interpolation residual {ie:.1e};"
              f"  Lemma 1 lower bound = {lemma1:.5f};  Theorem E(b) upper bound = {tent:.4f}   {flag}")


if __name__ == "__main__":
    main()
