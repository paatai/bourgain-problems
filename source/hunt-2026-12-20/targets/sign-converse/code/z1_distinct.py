"""Rigorous parts of Proposition Z2 (CONSTRUCTOR.md) beyond z1_counterexample.py.

(a) Exact (sympy): with phi = (1 + sqrt 5)/2, P the root > 1 of t^2 - phi^2 t + 1 and s = P/(P - 1),
    p(z) = z^4 - z^3 + z^2 + z + 1 = (z^2 - s z + P)(z^2 - (1 - s) z + 1/P).
(b) Exact (integers): the 6 x 6 matrix W = wedge^2 C of the companion matrix C of p satisfies
    W^5 - 2 W^4 - 2 W + I = 0, hence every sequence det(u_k, v_{k+h}) built from two solutions u, v of the
    recurrence satisfies D_{m+5} = 2 D_{m+4} + 2 D_{m+1} - D_m.
(c) Exact (integers): D_9..D_13 (D_k = det(g_{k+1}, g_{k+2}), g_1 = (1,0), ...) are negative with consecutive ratios in
    [2.1, 2.2]; with the window lemma (proved in CONSTRUCTOR.md) this gives |D_k| >= 6232 * 2.1^(k-13) for k >= 13.
(d) Interval arithmetic (mpmath.iv, outward rounding): split g_k = g'_k + g''_k with g' annihilated by
    z^2 - s z + P and g'' by z^2 - (1-s) z + 1/P. For zeta, xi the roots of these quadratics with positive imaginary
    part, W'_k = g'_{k+1} - conj(zeta) g'_k = zeta^(k-1) W'_1 and W''_k = xi^(k-1) W''_1, g'_k = Im(W'_k)/Im(zeta),
    g''_k = Im(W''_k)/Im(xi). Writing W'_1 = a + i b (a, b in R^2), g'_k = [b a] (Re zeta^(k-1), Im zeta^(k-1))^T / Im zeta.
    We enclose L := Im(zeta) ||[b a]^{-1}||_F (so |zeta^(k-1) - zeta^(j-1)| <= L |g'_k - g'_j|) and
    C2 := |W''_1| / Im(xi) (so |g''_k| <= C2 |xi|^(k-1)), and derive j0, k0 such that g_j = +-g_k (j < k) forces
    j <= j0 and k <= k0 (|zeta^(k-1) -+ zeta^(j-1)| >= rho^(k-1) - rho^(j-1) >= rho^(j-1)(rho - 1), and the g''
    terms contribute at most 2 L C2 rho^-(j-1)). Pairs with k <= 300 are checked exactly in z1_counterexample.py (3).
"""
from itertools import combinations
from sympy import sqrt as ssqrt, Rational, symbols, expand, simplify, Matrix, eye, zeros
from mpmath import iv, mpf, log as mlog
from z1_counterexample import G, det


def part_a():
    z = symbols("z")
    phi = (1 + ssqrt(5)) / 2
    P = (phi ** 2 + ssqrt(phi ** 4 - 4)) / 2
    s = P / (P - 1)
    prod = expand((z ** 2 - s * z + P) * (z ** 2 - (1 - s) * z + 1 / P))
    diff = [simplify(prod.coeff(z, k) - c) for k, c in zip(range(5), (1, 1, 1, -1, 1))]
    print("(a) coefficient differences (exact):", diff, " P =", P.evalf(20), " s =", s.evalf(20))


def wedge2(C):
    pairs = list(combinations(range(4), 2))
    W = zeros(6, 6)
    for c, (i, j) in enumerate(pairs):
        for r, (k, l) in enumerate(pairs):
            W[r, c] = C[k, i] * C[l, j] - C[l, i] * C[k, j]
    return W


def part_b():
    # state (u_k, u_{k+1}, u_{k+2}, u_{k+3}) -> (u_{k+1}, ..., u_{k+4}), u_{k+4} = u_{k+3} - u_{k+2} - u_{k+1} - u_k
    C = Matrix([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [-1, -1, -1, 1]])
    W = wedge2(C)
    Z = W ** 5 - 2 * W ** 4 - 2 * W + eye(6)
    print("(b) W^5 - 2W^4 - 2W + I == 0:", Z == zeros(6, 6))


def part_c():
    g = G(20)
    D = [det(g[k], g[k + 1]) for k in range(19)]
    window = D[9:14]
    ratios = [Rational(window[i + 1], window[i]) for i in range(4)]
    ok = all(d < 0 for d in window) and all(Rational(21, 10) <= r <= Rational(22, 10) for r in ratios)
    print("(c) D_9..D_13 =", window, "ratios =", [float(r) for r in ratios], "in window:", ok)
    lo, hi = Rational(21, 10), Rational(22, 10)
    nlo = 2 + 2 / hi ** 3 - 1 / lo ** 4
    nhi = 2 + 2 / lo ** 3 - 1 / hi ** 4
    print("    window lemma: next ratio in [%s, %s] = [%.4f, %.4f], inside [2.1, 2.2]: %s"
          % (nlo, nhi, float(nlo), float(nhi), lo <= nlo and nhi <= hi))


def part_d():
    iv.dps = 60
    five = iv.mpf(5)
    phi = (1 + iv.sqrt(five)) / 2
    P = (phi ** 2 + iv.sqrt(phi ** 4 - 4)) / 2
    s = P / (P - 1)
    t = 1 - s
    Q = 1 / P
    # zeta = (s + i sqrt(4P - s^2))/2, xi = (t + i sqrt(4Q - t^2))/2
    zr, zi = s / 2, iv.sqrt(4 * P - s ** 2) / 2
    xr, xi_ = t / 2, iv.sqrt(4 * Q - t ** 2) / 2
    g = G(6)

    def split(u):
        # w_k = u_{k+2} - t u_{k+1} + Q u_k (k = 1, 2) lies in the f_1-solution space; on it
        # f_2(E) = (2s - 1) E + (Q - P); solve for u'_1, u'_2
        w1 = u[2] - t * u[1] + Q * u[0]
        w2 = u[3] - t * u[2] + Q * u[1]
        a11, a12 = (Q - P), (2 * s - 1)
        a21, a22 = -(2 * s - 1) * P, (2 * s - 1) * s + (Q - P)
        dt = a11 * a22 - a12 * a21
        u1 = (w1 * a22 - a12 * w2) / dt
        u2 = (a11 * w2 - a21 * w1) / dt
        return (u1, u2), (u[0] - u1, u[1] - u2)

    xs = [iv.mpf(v[0]) for v in g[:4]]
    ys = [iv.mpf(v[1]) for v in g[:4]]
    (x1, x2), (xx1, xx2) = split(xs)
    (y1, y2), (yy1, yy2) = split(ys)
    # W'_1 = g'_2 - conj(zeta) g'_1 = (g'_2 - zr g'_1) + i zi g'_1
    a = (x2 - zr * x1, y2 - zr * y1)
    b = (zi * x1, zi * y1)
    detba = b[0] * a[1] - a[0] * b[1]
    inv_fro = iv.sqrt(a[0] ** 2 + a[1] ** 2 + b[0] ** 2 + b[1] ** 2) / abs(detba)
    L = zi * inv_fro
    Wpp = iv.sqrt((xx2 - xr * xx1) ** 2 + (yy2 - xr * yy1) ** 2 + (xi_ * xx1) ** 2 + (xi_ * yy1) ** 2)
    C2 = Wpp / xi_
    rho = iv.sqrt(P)
    print("(d) P in", P, "\n    Im zeta in", zi, " Im xi in", xi_)
    print("    det[b a] in", detba, "(excludes 0:", detba.a > 0 or detba.b < 0, ")")
    print("    L in", L, "\n    C2 in", C2)
    # g_j = g_k (j < k): |zeta^(k-1) - zeta^(j-1)| <= L |g''_k - g''_j| <= 2 L C2 rho^-(j-1), and
    # |zeta^(k-1) - zeta^(j-1)| >= rho^(j-1) (rho - 1); so rho^(2(j-1)) (rho - 1) <= 2 L C2.
    bound = 2 * L * C2 / (rho - 1)
    B = mpf((bound).b) * (1 + mpf(10) ** -20)
    LC = mpf((2 * L * C2).b) * (1 + mpf(10) ** -20)
    rlo, rhi = mpf(rho.a) * (1 - mpf(10) ** -20), mpf(rho.b) * (1 + mpf(10) ** -20)
    j0 = 1 + mlog(B) / (2 * mlog(rlo))
    # k: rho^(k-1) - rho^(j-1) <= 2 L C2 rho^-(j-1) <= 2 L C2, so rho^(k-1) <= rho^(j0-1) + 2 L C2
    k0 = 1 + mlog(rhi ** (j0 - 1) + LC) / mlog(rlo)
    print("    2 L C2/(rho - 1) <= %s, so g_j = +-g_k (j < k) forces j <= j0 = %.3f and k <= k0 = %.3f"
          % (B, j0, k0))
    print("    (distinctness of g_1..g_300 is checked exactly in z1_counterexample.py (3); 300 > k0:", 300 > k0, ")")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
