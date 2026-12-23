# AUDIT-2, test 4 (AI-generated referee code).  Exact (sympy) checks in R^4 and R^3.
# "direct" = from the surface area measures of K and of L = Pi K, with the elementary averages
#     mean over e' in S^2 of |s w.e' + a| = (s^2+a^2)/(2s) if a <= s, a if a >= s         (n = 4),
# "claimed" = formulas (1.1), (1.4), (1.5), (1.7), (3.1), (4.1) of CONSTRUCTOR-2-revolution.md.
# Body: slope 0 on (0,r0), slope p on (r0,1), belt b  (r0 = b = 0: double cone).
import sympy as sp

x, s, t, u, sig = sp.symbols('x s t u sigma', positive=True)
R_ = sp.Rational


def body4(r0, p, b):
    k = 4 * sp.pi / 3; m = 3
    F = k * r0 ** 3; W = k - F; gam = 2 * sp.pi
    # direct: h_{Pi K}(eta,zeta) = F zeta + W (p^2 eta^2 + zeta^2)/(2 p eta) + 2 pi b eta   for zeta <= p eta
    eta, zeta = sp.symbols('eta zeta', positive=True)
    h = F * zeta + W * (p ** 2 * eta ** 2 + zeta ** 2) / (2 * p * eta) + 2 * sp.pi * b * eta
    Rd = sp.expand(sp.diff(h, eta).subs({eta: 1, zeta: sig}))       # boundary point of Pi K with normal (1, sigma)
    Zd = sp.expand(sp.diff(h, zeta).subs({eta: 1, zeta: sig}))
    # claimed (1.4), Lemma 1: t(s) = F + W min(1, s/p),  R(t(s)) = b gamma + W p E[U ; U > s/p], U uniform on (0,1)
    Rc = b * gam + W * p * (1 - (sig / p) ** 2) / 2
    Zc = F + W * sig / p
    assert sp.simplify(Rd - Rc) == 0 and sp.simplify(Zd - Zc) == 0
    R0 = Rc.subs(sig, 0)
    dZ = sp.diff(Zd, sig)
    # direct rho(s) = d/ds h_{Pi L}(s w, 1), s < p and s > p
    lat = lambda top: 4 * sp.pi * sp.integrate(sp.expand(Rd ** 2 * dZ * (R_(1, 2) - sig ** 2 / (2 * s ** 2))), (sig, 0, top))
    dir_small = 2 * sp.pi * F * R0 ** 2 + lat(s); dir_big = 2 * sp.pi * F * R0 ** 2 + lat(p)
    # claimed (1.7) : m k E[ U ( F R0^2 + int_0^{min(p, sU)} R^2 dt ) ]
    prim = sp.integrate(sp.expand(Rc ** 2 * sp.diff(Zc, sig)), (sig, 0, x))
    cl_small = m * k * (F * R0 ** 2 / 2 + sp.integrate(sp.expand(u * prim.subs(x, s * u)), (u, 0, 1)))
    cl_big = m * k * (F * R0 ** 2 / 2 + sp.integrate(sp.expand(u * prim.subs(x, s * u)), (u, 0, p / s)) + prim.subs(x, p) * (1 - p ** 2 / s ** 2) / 2)
    assert sp.simplify(dir_small - cl_small) == 0 and sp.simplify(dir_big - cl_big) == 0
    volPi = 2 * k * (F * R0 ** 3 + sp.integrate(sp.expand(Rc ** 3 * sp.diff(Zc, sig)), (sig, 0, p)))
    vol = 2 * k * b + R_(2, 3) * sp.integrate(p * x * 4 * sp.pi * x ** 2, (x, r0, 1))
    # volume directly: horizontal sections
    H = b + p * (1 - r0); vol_d = 2 * (k * b + sp.integrate(k * (1 - (x - b) / p) ** 3, (x, b, H)))
    assert sp.simplify(vol - vol_d) == 0
    flat = sp.simplify(sp.limit(cl_small, s, 0, '+')); base = sp.simplify(sp.limit(cl_big, s, sp.oo)); half = sp.simplify(k * R0 ** 3)
    assert sp.simplify(flat - gam * F * R0 ** 2) == 0
    return dict(P=sp.nsimplify(sp.simplify(volPi / vol ** 3)), flat=flat, base=base, half=half, H=H,
                r_flat=sp.simplify(flat / base), ratio=sp.simplify((base / 1) / (half / H)))


print("R^4: (1.1), (1.4), Lemma 1(iii), (1.7) for s<p and s>p, rho(0+): claimed = direct, exactly (sympy), for the bodies")
for r0, p, b in ((0, 1, 0), (R_(1, 2), 2, 0), (R_(1, 2), R_(7, 5), R_(3, 10)), (R_(1, 20), R_(3, 2), R_(1, 5))):
    d = body4(sp.Integer(0) + r0, sp.Integer(0) + p, sp.Integer(0) + b)
    print(f"  r0={r0}, p={p}, b={b}:  P = {d['P']} = {sp.N(d['P'], 8)};  Pi^2K: flat top/base radius = {d['r_flat']} (K: {r0});"
          f"  (base radius ratio)/(height ratio) = {d['ratio']} = {sp.N(d['ratio'], 6)}")

# (3.1) with M = double cone, K = cylinder C (r_0 = 1) and K = ball
k3 = 4 * sp.pi / 3
lhs = (2 * sp.pi) ** 2 * sp.integrate((k3 ** 2 - t ** 2) / (2 * k3), (t, -k3, k3)); rhs = (2 * sp.pi) ** 3 * k3 * (k3 / 2) / k3
print("(3.1), n=4, K = cylinder, M = double cone: lhs/rhs =", sp.simplify(lhs / rhs), " (< 1: the inequality is false for a body with flat top)")
lhsB = sp.integrate((k3 ** 2 - t ** 2) / (2 * k3) * (k3 ** 2 - t ** 2), (t, -k3, k3)); rhsB = k3 ** 4 * (k3 / 2) / k3
print("(3.1), n=4, K = ball,     M = double cone: lhs/rhs =", sp.simplify(lhsB / rhsB))
lhs = 4 * sp.integrate(2 * sp.cos(t / 2), (t, -sp.pi, sp.pi)); rhs = 16 * sp.pi * (2 * sp.pi / 3) / sp.pi
print("(3.1), n=3, K = cylinder, M = double cone: lhs/rhs =", sp.simplify(lhs / rhs), "=", sp.N(lhs / rhs, 6))
print("P(double cone), n=3:", sp.simplify(sp.pi * sp.integrate(4 * sp.cos(t / 2) ** 2, (t, -sp.pi, sp.pi)) / (2 * sp.pi / 3) ** 2),
      "; P(C): n=3:", sp.simplify(2 * sp.pi * 4 ** 2 * sp.pi / (2 * sp.pi) ** 2), ", n=4:", sp.simplify(2 * k3 * (2 * sp.pi) ** 3 * k3 / (2 * k3) ** 3),
      "; P(B): n=3:", sp.simplify(sp.pi ** 3 / (4 * sp.pi / 3)), ", n=4:", sp.simplify(k3 ** 4 / (sp.pi ** 2 / 2) ** 2))
# constants of Section 4 and Lemma 6
th = sp.symbols('theta', positive=True)
Emax2 = 1 - (4 / sp.pi ** 2) * sp.integrate(th ** 2 * sp.cos(th), (th, 0, sp.pi / 2))
print("m=2: E max(U,U') =", sp.simplify(Emax2), ", m E max/(2 E U) =", sp.simplify(2 * Emax2 / (2 * 2 / sp.pi)), ";  m=3:", 3 * R_(2, 3) / (2 * R_(1, 2)),
      ";  Lambda_0 for m=3:", 3 * R_(2, 3) ** 2 / R_(1, 2))
