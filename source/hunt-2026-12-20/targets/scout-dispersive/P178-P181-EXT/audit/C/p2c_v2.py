#!/usr/bin/env python3
"""Checks for version 2 of paper 2 (auditor C, 22 December 2026). One core, numpy/scipy/sympy.

(1) Section 9.4: derivative of the minimal energy, on the class of radial maps f(r)e^{i theta}
    in the unit disc with f(1)=1 (the comparison argument is the same in this class), and the
    mean value of the potential.
(2) Lemma 8.3: the averaged competitor pi_a^t(U) for U(z)=z in the disc: mean energy against log(1/t).
(3) Proposition 8.4, N=2: int det(grad U) = pi*D on an annulus, exact, for polynomial/Laurent maps.
(4) Section 9.5: the first inequality in (8.3) is false for solutions without |u|=1 on the boundary.
(5) Lemma 6.4: Modica's bound is an equality for the kink; growth R^{N-1} against R^{N-2}log^2 R;
    the inequality R*bdry >= (N-1)*E for the kink in R^N.
(6) (8.7), (8.8) for the radial degree-one map in the disc.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_bvp, quad
from numpy.polynomial.legendre import leggauss

np.set_printoptions(precision=6, suppress=True)


# ---------------------------------------------------------------- (1)
def radial(eps):
    """minimizer of pi*int (f'^2+f^2/r^2+(1-f^2)^2/(2 eps^2)) r dr, f(0)=0, f(1)=1"""
    r0 = 1e-3 * eps
    x = np.unique(np.concatenate([np.geomspace(r0, 1, 2500), np.linspace(r0, 1, 2500)]))

    def rhs(r, y):
        f, p = y
        return np.vstack([p, -p / r + f / r**2 - f * (1 - f**2) / eps**2])

    def bc(a, b):
        return np.array([a[0] - r0 * a[1], b[0] - 1])

    f0 = np.tanh(0.6 * x / eps) / np.tanh(0.6 / eps)
    s = solve_bvp(rhs, bc, x, np.vstack([f0, np.gradient(f0, x)]), tol=1e-7, max_nodes=300000)
    assert s.status == 0, s.message
    r = np.concatenate([np.geomspace(r0, 1, 60001)])
    f, p = s.sol(r)
    w = np.trapezoid if hasattr(np, "trapezoid") else np.trapz
    V = 2 * np.pi * w((1 - f**2) ** 2 / (4 * eps**2) * r, r)
    D = np.pi * w((p**2 + f**2 / r**2) * r, r)
    M = 2 * np.pi * w(p**2 * r, r)
    J = 2 * np.pi * w(np.abs(f * p), r)
    W1 = 2 * np.pi * w((1 - f**2) * (p**2 + f**2 / r**2) * r, r)
    Wh = 2 * np.pi * w((1 - f**2) ** 0.5 * (p**2 + f**2 / r**2) * r, r)
    small = f < 0.5
    S = 2 * np.pi * w(np.where(small, (p**2 + f**2 / r**2) * r, 0.0), r)
    return dict(E=D + V, V=V, M=M, J=J, W1=W1, Wh=Wh, S=S)


print("(1) derivative of e_eps(g) with respect to s=log(1/eps) against 2*int V, radial maps in the disc")
for eps in (0.4, 0.2, 0.1, 0.05, 0.02):
    h = 1e-3
    a, b, c = radial(eps * np.exp(h)), radial(eps), radial(eps * np.exp(-h))
    d = (c["E"] - a["E"]) / (2 * h)
    # one-sided comparison inequality e_t <= e_s + (s^2/t^2-1) v(s), for t=eps*exp(+-h), s=eps
    ok1 = a["E"] <= b["E"] + (np.exp(-2 * h) - 1) * b["V"] + 1e-7
    ok2 = c["E"] <= b["E"] + (np.exp(2 * h) - 1) * b["V"] + 1e-7
    print(f"   eps={eps:5.3f}  dE/ds={d:.6f}  2V={2*b['V']:.6f}  V={b['V']:.5f} (pi/2={np.pi/2:.5f})  comparison {ok1} {ok2}")
    assert abs(d - 2 * b["V"]) < 2e-4 and ok1 and ok2

print("(6) radial degree one: Lambda(g)=pi; int|Ju|, int_{|u|<1/2}|grad u|^2, int(1-|u|^2)|grad u|^2, (8.3)")
for eps in (0.2, 0.05, 0.02):
    b = radial(eps)
    print(f"   eps={eps:5.3f}  J={b['J']:.6f} (>=pi: {b['J']>=np.pi-1e-4})  S={b['S']:.5f}  W_1={b['W1']:.5f}  "
          f"M={b['M']:.5f}<=1.5*W_1={1.5*b['W1']:.5f}  J<=W_1/2={b['Wh']:.5f}")
    assert b["J"] >= np.pi - 1e-4 and b["M"] <= 1.5 * b["W1"] and b["J"] <= b["Wh"]
    assert b["S"] <= 4 / 3 * b["W1"]

# ---------------------------------------------------------------- (2)
print("(2) mean over |a|<1/4 of E_t(pi_a^t(U)), U(z)=z in the disc, against the two terms of Lemma 8.3")


def ray_exit(a, xi):
    """pi_a(xi): exit point from the unit disc of the ray from a through xi (complex arrays)"""
    e = (xi - a) / np.abs(xi - a)
    b = (np.conj(a) * e).real
    return a + (-b + np.sqrt(b * b + 1 - np.abs(a) ** 2)) * e


def energy_Ua(a, t, nr=220, nth=256):
    """E_t(pi_a^t(z)) in the disc, in polar coordinates around a, by direct differentiation"""
    th = (np.arange(nth) + 0.5) * 2 * np.pi / nth
    e = np.exp(1j * th)
    b = (np.conj(a) * e).real
    rho = -b + np.sqrt(b * b + 1 - abs(a) ** 2)          # exit distance
    P = a + rho * e                                       # value of pi_a on the ray
    drho = np.gradient(np.concatenate([rho[-2:], rho, rho[:2]]), 2 * np.pi / nth)[2:-2]
    dP2 = drho**2 + rho**2                                # |d_theta pi_a|^2
    # |z-a|>t: pi_a depends on theta only: energy int 1/2 dP2/s^2 s ds = 1/2 dP2 log(rho/t)
    out = np.sum(0.5 * dP2 * np.log(rho / t)) * 2 * np.pi / nth
    # |z-a|<t: (s/t) pi_a(theta): |grad|^2 = |P|^2/t^2 + (s/t)^2 dP2/s^2, |P|=1
    x, w = leggauss(40)
    s = 0.5 * t * (x + 1)
    ws = 0.5 * t * w
    core = 0.0
    for si, wi in zip(s, ws):
        core += wi * si * np.sum(0.5 * (1 / t**2 + dP2 / t**2) + (1 - (si / t) ** 2) ** 2 / (4 * t**2)) * 2 * np.pi / nth
    return out + core


rng = np.random.default_rng(1)
A = 0.25 * np.sqrt((np.arange(400) + 0.5) / 400) * np.exp(1j * np.arange(400) * np.pi * (3 - np.sqrt(5)))
prev = None
for t in (1e-1, 1e-2, 1e-3, 1e-4, 1e-6):
    m = np.mean([energy_Ua(a, t) for a in A])
    L = np.log(1 / t)
    s = "" if prev is None else f"  slope={(m-prev[0])/(L-prev[1]):.4f}"
    print(f"   t={t:7.0e}  mean energy={m:9.4f}  pi*log(1/t)={np.pi*L:9.4f}{s}")
    prev = (m, L)
print("   slope = pi*(mean over a of (1/2pi) int |d_theta pi_a|^2) >= pi = Lambda(g);  int_{|U|<1/2}|grad U|^2 = pi/2")

# ---------------------------------------------------------------- (3)
print("(3) int over the annulus {q<|z|<1} of det grad U = pi*D, D=d_outer-d_inner, exact")
r, th, q = sp.symbols("r theta q", positive=True)


def det_integral(d1, d0):
    """U = chi(r) e^{i d1 theta} + (1-chi(r)) e^{i d0 theta}, chi(1)=1, chi(q)=0"""
    chi = (r - q) / (1 - q)
    u1 = chi * sp.cos(d1 * th) + (1 - chi) * sp.cos(d0 * th)
    u2 = chi * sp.sin(d1 * th) + (1 - chi) * sp.sin(d0 * th)
    det = (sp.diff(u1, r) * sp.diff(u2, th) - sp.diff(u1, th) * sp.diff(u2, r))   # times dr dtheta
    det = sp.expand(sp.expand_trig(sp.expand(det)))
    inner = sp.integrate(sp.simplify(det), (th, 0, 2 * sp.pi))
    return sp.simplify(sp.integrate(sp.simplify(inner), (r, q, 1)))


for d1, d0 in ((1, 0), (2, -1), (3, 1), (1, 1), (-2, 1)):
    val = det_integral(d1, d0)
    print(f"   degrees outer {d1:2d}, inner {d0:2d}: integral/pi = {sp.simplify(val/sp.pi)}")
    assert sp.simplify(val - sp.pi * (d1 - d0)) == 0

# minimal value of pi*sum d_i^2 for sum d_i = D is pi|D|
def best(D, kmax=5, m=4):
    import itertools
    return min(sum(x * x for x in c) for k in range(1, kmax + 1)
               for c in itertools.combinations_with_replacement(range(-m, m + 1), k) if sum(c) == D)


print("    min sum d_i^2 for D=0..4:", [best(D) for D in range(5)])
assert [best(D) for D in range(5)] == [0, 1, 2, 3, 4]

# ---------------------------------------------------------------- (4)
print("(4) u=tanh(x/(sqrt2 eps)) on an interval with u>=0.6: int|grad|u||^2 against 1.5*int(1-u^2)|grad u|^2")
x0 = np.arctanh(0.6)
A1 = quad(lambda y: 1 / np.cosh(y) ** 4, x0, 3)[0]
A2 = 1.5 * quad(lambda y: 1 / np.cosh(y) ** 6, x0, 3)[0]
print(f"   {A1:.5f} > {A2:.5f}: the inequality fails: {A1 > A2}")
assert A1 > A2

# ---------------------------------------------------------------- (5)
print("(5) kink f=tanh(x/sqrt2): residual of Modica's equality, f'^2/2-(1-f^2)^2/4, and the equation")
X = sp.symbols("X", real=True)
f = sp.tanh(X / sp.sqrt(2))
print("  ", sp.simplify(sp.diff(f, X) ** 2 / 2 - (1 - f**2) ** 2 / 4), sp.simplify(sp.diff(f, X, 2) + (1 - f**2) * f))


def kinkE(N, R):
    """energy of the kink in B_R of R^N and R times the energy density integrated over the sphere"""
    e = lambda y: 0.5 * (1 - np.tanh(y / np.sqrt(2)) ** 2) ** 2           # e = 2V
    om = lambda n: np.pi ** (n / 2) / sp.gamma(sp.Rational(n, 2) + 1)      # volume of the unit ball in R^n
    c = float(om(N - 1))
    vol = 2 * quad(lambda y: e(y) * c * (R * R - y * y) ** ((N - 1) / 2), 0, R, points=[min(5, R / 2)], limit=400)[0]
    h = 1e-4
    vol2 = 2 * quad(lambda y: e(y) * c * ((R + h) ** 2 - y * y) ** ((N - 1) / 2), 0, R + h, points=[min(5, R / 2)], limit=400)[0]
    return vol, R * (vol2 - vol) / h


for N in (2, 3, 4, 5):
    row = []
    for R in (5, 20, 80, 320):
        E, B = kinkE(N, R)
        assert B >= (N - 1) * E * (1 - 1e-3)
        row.append((E / R ** (N - 1), E / (R ** (N - 2) * np.log(R) ** 2)))
    print(f"   N={N}: E/R^(N-1) = " + " ".join(f"{a:.4f}" for a, _ in row)
          + " |  E/(R^(N-2)log^2R) = " + " ".join(f"{b:.3f}" for _, b in row))
print("all assertions passed")
