"""AUDITOR1 independent check of Theorem E (roots of unity) and Lemmas 11.1, 11.2.

Upper bound (b): the periodic conjugate of the tent phi(x) = 2 Lambda((x-c)/w) is computed in closed form
via the Clausen function (phi'' is three Dirac masses, and the conjugate of delta_a is cot((x-a)/2)/2pi):
    phi~(x) = (2/(pi w)) [ 2 Cl2(x-c) - Cl2(x-c+w) - Cl2(x-c-w) ],
validated against direct quadrature. Then sup_x sum_m |phi_m~(x)| is computed and split into the
near/far parts of the proof of Claim 2.

Lower bound (a): the Lemma 1 ratio ||s||_1 / (||h||_1 + ||s-k||_1) for the Poisson pair F = (1+rz)/(2pi(1-rz)),
r = 1 - log(n)/n, with the step error computed exactly (antiderivative of Q_r plus crossing points), for even
and odd n.
"""
import math

import mpmath as mp
import numpy as np
from scipy.optimize import brentq, minimize_scalar

PI = math.pi
ZETA = [float(mp.zeta(2 * k)) for k in range(1, 45)]


def cl2(theta):
    """Clausen Cl_2 via Cl2(t) = t - t log|t| + sum_k zeta(2k) t^(2k+1) / (k (2k+1) (2pi)^(2k)), |t| <= pi."""
    t = np.mod(np.asarray(theta, dtype=float) + PI, 2 * PI) - PI
    at = np.abs(t)
    out = np.where(at > 0, t - t * np.log(np.where(at > 0, at, 1.0)), 0.0)
    x2 = (t / (2 * PI)) ** 2
    p = t.copy()
    for k in range(1, 45):
        p = p * x2
        out = out + ZETA[k - 1] * p / (k * (2 * k + 1))
    return out


def tent_conj(x, c, w):
    d = np.asarray(x, dtype=float) - c
    return 2 / (PI * w) * (2 * cl2(d) - cl2(d + w) - cl2(d - w))


def tent_conj_quad(x, c, w):
    """Direct check: (1/2pi) int_{-pi}^{pi} (phi(x-t) - phi(x)) cot(t/2) dt."""
    x, c, w = mp.mpf(x), mp.mpf(c), mp.mpf(w)

    def phi(y):
        y = (y - c + mp.pi) % (2 * mp.pi) - mp.pi
        return 2 * max(0, 1 - abs(y) / w)

    f = lambda t: (phi(x - t) - phi(x)) * mp.cot(t / 2) if t != 0 else mp.mpf(0)
    kinks = sorted({float(((x - c - s * w + mp.pi) % (2 * mp.pi)) - mp.pi) for s in (-1, 0, 1)} | {0.0, -PI, PI})
    kinks = [k for k in kinks if -PI <= k <= PI]
    return mp.quad(f, kinks) / (2 * mp.pi)


def HL(x):
    x = mp.mpf(x)
    g = lambda y: 0 if y == 0 else y * mp.log(abs(y))
    return (g(x + 1) - 2 * g(x) + g(x - 1)) / mp.pi


def HL_quad(x):
    x = mp.mpf(x)
    f = lambda y: (1 - abs(y)) / (x - y)
    if abs(x) < 1:
        # p.v. via symmetric subtraction: int (L(y) - L(x)) / (x - y) dy + L(x) log|(x+1)/(x-1)|
        L = lambda y: 1 - abs(y)
        g = lambda y: (L(y) - L(x)) / (x - y) if y != x else mp.mpf(0)
        return (mp.quad(g, [-1, 0, x, 1]) + L(x) * mp.log(abs((x + 1) / (x - 1)))) / mp.pi
    return mp.quad(f, [-1, 0, 1]) / mp.pi


def sum_abs(x, n):
    w = PI / n
    m = np.arange(n)
    c = (2 * m + 1) * w
    return np.abs(tent_conj(x, c, w)).sum()


def split(x, n):
    """near (m0, m0 +- 1) and far parts of sum_m |phi_m~(x)|, x in the support of phi_{m0}."""
    w = PI / n
    m = np.arange(n)
    c = (2 * m + 1) * w
    vals = np.abs(tent_conj(x, c, w))
    m0 = int(np.floor(x / (2 * w))) % n
    near = [(m0 - 1) % n, m0, (m0 + 1) % n]
    nv = vals[near].sum()
    return nv, vals.sum() - nv


# ------------------------------------------------------------------ lower bound (a)
def lower_bound_exact(n):
    K = math.log(n)
    r = 1 - K / n
    den = lambda t: (1 - r) ** 2 + 4 * r * np.sin(t / 2) ** 2
    Kf = lambda t: np.log(den(t)) / (2 * PI)
    kf = lambda t: 2 * r * np.sin(t) / den(t) / (2 * PI)
    th = 2 * PI * np.arange(n + 1) / n
    a, b = th[:-1], th[1:]
    dK = Kf(b) - Kf(a)
    snorm = np.abs(dK).sum()
    kbar = dK / (b - a)
    knorm = 2 / PI * math.log((1 + r) / (1 - r))
    err = 0.0
    S = 129
    for i in range(n):
        ts = np.linspace(a[i], b[i], S)
        v = kf(ts) - kbar[i]
        pts = [a[i]]
        for j in range(S - 1):
            if v[j] == 0:
                pts.append(ts[j])
            elif v[j] * v[j + 1] < 0:
                pts.append(brentq(lambda t: kf(t) - kbar[i], ts[j], ts[j + 1], xtol=1e-15))
        pts.append(b[i])
        pts = np.array(pts)
        err += np.abs(np.diff(Kf(pts)) - kbar[i] * np.diff(pts)).sum()
    tv_bound = 4 * r / (n * (1 - r * r))
    lb = snorm / (1 + err)
    claimed = 2 / PI * (math.log(n) - math.log(math.log(n))) - (1.55 if n % 2 == 0 else 1.8)
    return knorm, snorm, err, tv_bound, 2.42 / math.log(n), lb, claimed


def main():
    print("1. Tent conjugate: Clausen closed form versus direct quadrature")
    print(f"   Cl2 check: cl2(1.0) = {cl2(1.0):.15f}, mpmath clsin(2,1) = {float(mp.clsin(2, 1)):.15f}; "
          f"cl2(3.0) = {cl2(3.0):.15f} vs {float(mp.clsin(2, 3)):.15f}")
    for n, x in [(8, 0.05), (8, 0.3), (8, 1.4), (16, 0.17), (16, 3.0)]:
        w = PI / n
        print(f"   n={n}, x={x}: closed form {float(tent_conj(x, w, w)):.12f}   quadrature {float(tent_conj_quad(x, w, w)):.12f}")

    print("\n2. Lemma 11.1 (line Hilbert transform of the tent)")
    mp.mp.dps = 30
    for x in [0.3, 1 / math.sqrt(2), 1.5, 2.5]:
        print(f"   x={x:.6f}: formula {mp.nstr(HL(x), 15)}   quadrature {mp.nstr(HL_quad(x), 15)}")
    v1, v2, v3 = HL(1 / mp.sqrt(2)), HL(1), HL(2)
    print(f"   H(1/sqrt2) = {mp.nstr(v1, 15)} (< 0.5611: {v1 < mp.mpf('0.5611')}, margin {mp.nstr(mp.mpf('0.5611') - v1, 3)})")
    print(f"   H(1) = {mp.nstr(v2, 15)} = 2log2/pi = {mp.nstr(2 * mp.log(2) / mp.pi, 15)};  "
          f"H(2) = {mp.nstr(v3, 15)} = (3log3-4log2)/pi = {mp.nstr((3 * mp.log(3) - 4 * mp.log(2)) / mp.pi, 15)}")
    print(f"   2[H(1/sqrt2)+H(1)+H(2)] = {mp.nstr(2 * (v1 + v2 + v3), 12)}  (claimed < 2.3380)")
    xs = np.linspace(1e-4, 8, 80001)
    hv = np.array([float(HL(x)) for x in xs[::40]])
    print(f"   grid max of H on (0,8]: {hv.max():.10f} at x = {xs[::40][hv.argmax()]:.4f};  min {hv.min():.3e} (>= 0)")
    der = lambda x: float(mp.diff(HL, x))
    print(f"   derivative check: pi H'(x) vs log|1-x^-2| at x=0.4, 0.9, 1.7: "
          + ", ".join(f"{math.pi * der(x):.10f}/{math.log(abs(1 - x ** -2)):.10f}" for x in (0.4, 0.9, 1.7)))

    print("\n3. Lemma 11.2: max over 0<u<=pi of |cot(u/2) - 2/u| / u  (claimed 2/pi^2 = %.10f)" % (2 / PI ** 2))
    u = np.linspace(1e-3, PI, 200000)
    q = np.abs(1 / np.tan(u / 2) - 2 / u) / u
    # double-precision cancellation makes q noisy (~1e-10) for small u, so test monotonicity with mpmath
    uq = [mp.mpf(i) / 200 * mp.pi for i in range(1, 201)]
    qq = [(2 / x - mp.cot(x / 2)) / x for x in uq]
    mono = all(qq[i + 1] > qq[i] for i in range(len(qq) - 1))
    print(f"   max = {q.max():.10f} at u = {u[q.argmax()]:.6f}; (2/u - cot(u/2))/u increasing on a 200-point mpmath grid: {mono}")
    xx = PI / 8
    print(f"   log(x/sin x) at x = pi/8: {math.log(xx / math.sin(xx)):.6f} (claimed 0.02584);  "
          f"2/pi(1-log pi+0.0259) = {2 / PI * (1 - math.log(PI) + 0.0259):.6f} (claimed < -0.0756);  "
          f"24/(64 pi) = {24 / (64 * PI):.6f}")

    print("\n4. Claim 2: sup_x sum_m |phi_m~(x)| versus the proved bound (2/pi) log n + 2.39")
    for n in [8, 16, 32, 64, 128, 256, 1024, 4096]:
        w = PI / n
        xs = np.linspace(w, 2 * w, 801)  # half of the support of phi_0 suffices (rotation + reflection symmetry)
        vals = np.array([sum_abs(x, n) for x in xs])
        i = int(vals.argmax())
        lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]
        res = minimize_scalar(lambda x: -sum_abs(x, n), bounds=(lo, hi), method="bounded", options={"xatol": 1e-12})
        xm, sup = res.x, -res.fun
        nv, fv = split(xm, n)
        near_bd = 2.3380 + 24 / (PI * n * n)
        far_bd = 2 / PI * (1 + math.log(1 / math.sin(PI / n)))
        bound = 2 / PI * math.log(n) + 2.39
        print(f"   n={n:5d}: sup = {sup:.5f} at varsigma = {(xm - w) / w:+.4f};  sup - (2/pi)log n = {sup - 2 / PI * math.log(n):.5f};  "
              f"bound {bound:.5f};  near {nv:.4f} <= {near_bd:.4f}, far {fv:.4f} <= {far_bd:.4f}"
              + ("" if (sup <= bound and nv <= near_bd and fv <= far_bd) else "  **FAIL**"))

    print("\n5. Theorem E(a): exact Lemma 1 ratio with the Poisson pair, K = log n")
    for n in [4, 5, 8, 9, 16, 17, 64, 65, 256, 257, 1024, 1025, 16384, 16385]:
        knorm, snorm, err, tvb, b242, lb, claimed = lower_bound_exact(n)
        ok = lb >= claimed and err <= tvb <= b242 + 1e-12
        print(f"   n={n:6d}: ||k||_1={knorm:.4f} ||s||_1={snorm:.4f} exact ||s-k||_1={err:.4f} (TV bound {tvb:.4f} <= 2.42/log n "
              f"{b242:.4f})  ratio={lb:.4f}  claimed >= {claimed:+.4f}  (2/pi)log n = {2 / PI * math.log(n):.4f}"
              + ("" if ok else "  **FAIL**"))


if __name__ == "__main__":
    main()
