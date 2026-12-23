"""S6: attack on (a) with potentials for which L is of a very high order (auditor's own program).

For every real trigonometric polynomial chi put phi = chi o A - chi, sin th = s0 exp(-(chi o A + chi)), rho = exp(phi).
Then z = rho e^{i th} satisfies z o A = a - 1/z with the real function a = rho o A cos(th o A) + rho^{-1} cos th. So the cocycle of a
is conjugate to rotations and L(a) = 0. a is real-analytic, not a trigonometric polynomial. Take chi = t cos(2 pi x_1) and
let a_M be the part of a of order <= M in t. It is a trigonometric polynomial with small extreme coefficients, so (a) says
L > 0 at every energy. The expected size is t^(2M+2) near E = 0. (M = 1 is the example with vanishing spectral density.)
Printed: the minimum of L over a grid of energies, computed with 6 independent seeds, and L/t^(2M+2)."""
import math, sys, time
import numpy as np
from crit import Aut
from numerics import lyap

t0 = time.time()


def mul(p, q):
    r = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            r[(a + c, b + d)] = r.get((a + c, b + d), 0.0) + x * y
    return r


def add(p, q, s=1.0):
    r = dict(p)
    for k, y in q.items():
        r[k] = r.get(k, 0.0) + s * y
    return r


def taylor_C(s0, M):
    """Taylor coefficients in w of sqrt(1 - s0^2 exp(-2 w)) (power series square root)."""
    g = [-s0 ** 2 * (-2.0) ** j / math.factorial(j) for j in range(M + 1)]
    g[0] += 1.0
    c = [math.sqrt(g[0])]
    for j in range(1, M + 1):
        c.append((g[j] - sum(c[i] * c[j - i] for i in range(1, j))) / (2 * c[0]))
    return c


def truncated(A, s0, M, k=(1, 0)):
    """list over the order m of trigonometric polynomials: a = sum_m t^m a_m."""
    k1 = A.fwd(k)
    neg = lambda q: (-q[0], -q[1])
    chi = {k: 0.5, neg(k): 0.5}
    chiA = {k1: 0.5, neg(k1): 0.5}
    y, w = add(chiA, chi, -1.0), add(chiA, chi)
    C = taylor_C(s0, M)
    one = {(0, 0): 1.0}
    py, pw = [one], [one]
    for j in range(M):
        py.append(mul(py[-1], y))
        pw.append(mul(pw[-1], w))
    out = []
    for m in range(M + 1):
        up, dn = {}, {}
        for i in range(m + 1):
            t = mul(py[i], pw[m - i])
            up = add(up, t, C[m - i] / math.factorial(i))
            dn = add(dn, t, C[m - i] * (-1) ** i / math.factorial(i))
        out.append(add({A.fwd(q): v for q, v in up.items()}, dn))
    return out


def full_check(A, m, s0, t, M=6):
    """the truncation error of a at random points must be O(t^(M+1))."""
    rng = np.random.default_rng(1)
    x = rng.random((2, 2000))
    X = [x]
    for _ in range(3):
        X.append(np.array([m[0] * X[-1][0] + m[1] * X[-1][1], m[2] * X[-1][0] + m[3] * X[-1][1]]))
    chi = [t * np.cos(2 * np.pi * z[0]) for z in X]
    phi = lambda j: chi[j + 1] - chi[j]
    th = lambda j: np.arcsin(s0 * np.exp(-(chi[j + 1] + chi[j])))
    a = np.exp(phi(1)) * np.cos(th(1)) + np.exp(-phi(0)) * np.cos(th(0))
    z0, z1 = np.exp(phi(0) + 1j * th(0)), np.exp(phi(1) + 1j * th(1))
    res = np.abs(z1 - (a - 1 / z0)).max()
    coef = truncated(A, s0, M)
    out = []
    for MM in range(M + 1):
        b = np.zeros(2000)
        for j in range(MM + 1):
            for q, v in coef[j].items():
                b += v * t ** j * np.cos(2 * np.pi * (q[0] * x[0] + q[1] * x[1]))
        out.append(np.abs(a - b).max())
    return res, out


if __name__ == "__main__":
    for m in ((2, 1, 1, 1), (2, 1, 3, 2)):
        A = Aut(*m)
        s0 = 0.4  # the power series converges for 2t < -log s0 = 0.916
        res, tr = full_check(A, m, s0, 0.2)
        print("A=%s: identity z o A = a - 1/z, residual %.1e; sup|a - a_M| at t = 0.2 for M = 0..6: %s" % (m, res, " ".join("%.1e" % q for q in tr)), flush=True)
        a = truncated(A, s0, 6)
        for M in (1, 2, 3):
            for t in (0.2, 0.3, 0.4):
                f = {}
                for j in range(M + 1):
                    for q, v in a[j].items():
                        f[q] = f.get(q, 0.0) - v * t ** j
                f = {q: v for q, v in f.items() if abs(v) > 1e-14}
                ku = max((q for q in f if q != (0, 0)), key=lambda q: float(A.u(q)))
                ks = max((q for q in f if q != (0, 0)), key=lambda q: float(A.s(q)))
                win = 3 * t ** (M + 1)
                r = lyap(m, f, 1.0, (61, -win, win), 2000000, 2, 5)
                i = int(np.argmin(r[:, 1]))
                h = win / 30
                r2 = lyap(m, f, 1.0, (21, r[i, 0] - h, r[i, 0] + h), 10000000, 2, 11)
                i = int(np.argmin(r2[:, 1]))
                L = lyap(m, f, 1.0, [r2[i, 0]], 20000000, 6, 101)[0]
                print("A=%s M=%d t=%.1f cosines %d |c_ku|=%.1e |c_ks|=%.1e: L = %.3e +- %.1e at E = %+.5f, L/t^%d = %.3f [%.0fs]" % (
                    m, M, t, (len(f) - 1) // 2, abs(f[ku]), abs(f[ks]), L[1], L[2], L[0], 2 * M + 2, L[1] / t ** (2 * M + 2), time.time() - t0), flush=True)
