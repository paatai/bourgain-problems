"""Audit C of paper 2, Section 6 (Lemma 6.1, Proposition 6.2): rerun of the elementary parts.
1  Step 1: bounds of f, f', f^2-1, zeta >= beta, for many beta (chi = quintic step, |chi'| <= 15/(8 beta))
2  Step 2: exact test of  a = grad phi + b  for random polynomial fields a in the unit ball of R^3 (rational arithmetic)
3  Step 2: Monte Carlo test of the substitution z = y+t(x-y)  (exponent N+1) for N = 3, 4
4  Step 3: beta^2 and beta^-4 P against P^(1/3);  Step 4: beta' and P/beta'^2
5  Proposition 6.2 and Section 7: exponents of i
"""
import itertools, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

print("== 1. the function f")
worst = dict(f=0, fp=0, f2=0, zeta=9)
for beta in [0.25, 0.2, 0.1, 0.03, 0.01, 1e-3, 1e-4]:
    t = np.linspace(1 - 2 * beta, 1, 200001)
    s = np.clip((t - (1 - 2 * beta)) / beta, 0, 1)
    chi = s**3 * (10 - 15 * s + 6 * s * s)
    chip = np.where((s > 0) & (s < 1), 30 * s**2 * (1 - s) ** 2, 0) / beta
    f = chi / t + 1 - chi
    fp = chip * (1 / t - 1) - chi / t**2
    assert f.min() >= 1 - 1e-12
    r = (np.max(f - 1) / (4 * beta), np.max(np.abs(fp)) / 12, np.max(f**2 - 1) / (12 * beta))
    # the bound of |f'| for an arbitrary chi with |chi'| <= 2/beta
    fpgen = np.max(2 / beta * (1 / t - 1) + 1 / t**2)
    tt = np.linspace(0, 1 - beta, 1001)
    z = np.min(1 - tt**2) / beta
    print(f"beta={beta:8.4f}  (f-1)/(4b)={r[0]:.3f}  |f'|/12={r[1]:.3f} (any chi: {fpgen/12:.3f})  (f^2-1)/(12b)={r[2]:.3f}  min zeta/b on t<=1-b: {z:.3f}")
    assert max(r) <= 1 and fpgen <= 12 and z >= 1

print("== 2. Poincare's formula, exact, N = 3")
x = sp.symbols('x1:4'); y = sp.symbols('y1:4'); t = sp.symbols('t')

def ballmean(poly):
    """mean value over B_1 in R^3 of a polynomial in y (exact)"""
    P = sp.Poly(sp.expand(poly), *y)
    res = 0
    for (a, b, c), co in P.terms():
        if a % 2 or b % 2 or c % 2:
            continue
        # int_{S^2} = 4 pi * (a-1)!!(b-1)!!(c-1)!!/(a+b+c+1)!!, radial factor 1/(d+3), |B| = 4 pi/3
        d = a + b + c
        res += co * sp.Rational(3, d + 3) * sp.factorial2(a - 1) * sp.factorial2(b - 1) * sp.factorial2(c - 1) / sp.factorial2(d + 1)
    return sp.expand(res)

random.seed(5)
mons = [m for m in itertools.product(range(3), repeat=3) if sum(m) <= 3]
for trial in range(3):
    a = [sum(random.randint(-3, 3) * x[0]**m[0] * x[1]**m[1] * x[2]**m[2] for m in random.sample(mons, 6)) for _ in range(3)]
    om = [[sp.diff(a[n], x[l]) - sp.diff(a[l], x[n]) for n in range(3)] for l in range(3)]
    sub = {x[i]: y[i] + t * (x[i] - y[i]) for i in range(3)}
    at = lambda h: sp.sympify(h).subs(sub, simultaneous=True)
    phi = ballmean(sp.integrate(sp.expand(sum(at(a[i]) * (x[i] - y[i]) for i in range(3))), (t, 0, 1)))
    ok = []
    for n in range(3):
        b = ballmean(sp.integrate(sp.expand(t * sum(at(om[l][n]) * (x[l] - y[l]) for l in range(3))), (t, 0, 1)))
        ok.append(sp.simplify(a[n] - sp.diff(phi, x[n]) - b) == 0)
    print("trial", trial, "a - grad phi - b = 0:", ok, "  curl a = 0:", all(sp.simplify(om[l][n]) == 0 for l in range(3) for n in range(3)))
    assert all(ok)

print("== 3. the substitution z = y+t(x-y), Monte Carlo")
rng = np.random.default_rng(1)
for N in (3, 4):
    M = 4_000_000
    x0 = np.zeros(N); x0[0] = 0.4; x0[1] = -0.3
    h = lambda z: 1 / (0.2 + np.sum((z - 0.3) ** 2, axis=1))
    def ball(M):
        g = rng.normal(size=(M, N)); g /= np.linalg.norm(g, axis=1)[:, None]
        return g * rng.random(M)[:, None] ** (1 / N)
    Y = ball(M); T = rng.random(M)
    Z = Y + T[:, None] * (x0 - Y)
    v = h(Z) * np.linalg.norm(x0 - Y, axis=1)
    lhs = v.mean(); el = v.std() / M**.5
    # right side: mean over z in B_1 of h(z)|x-z| * int (1-t)^(-N-1) 1{(z-tx)/(1-t) in B_1} dt ; the t-set is (0,tz)
    Z = ball(M); D = np.linalg.norm(x0 - Z, axis=1)
    # y = z - s (x0-z), s = t/(1-t) >= 0, |y| < 1 : largest s
    dvec = Z - x0; A = (dvec**2).sum(1); B = (Z * dvec).sum(1); C = (Z**2).sum(1) - 1
    smax = (-B + np.sqrt(B * B - A * C)) / A
    q = 1 + smax                       # 1/(1-t) at the end point
    v = h(Z) * D * (q**N - 1) / N
    assert np.all(1 / q >= D / 2 - 1e-9)   # 1-t >= |x-z|/2
    print(f"N={N}: left {lhs:.5f} +- {el:.5f}   right {v.mean():.5f} +- {v.std()/M**.5:.5f}")

print("== 4. powers of P")
P = sp.symbols('P', positive=True)
be = sp.Rational(1, 4) * P**sp.Rational(1, 6); bp = P**sp.Rational(1, 3)
print("beta^2 =", sp.simplify(be**2), "; beta^-4 P =", sp.simplify(P / be**4), "; P/beta'^2 =", sp.simplify(P / bp**2))

print("== 5. exponents of i")
i, d1, N = sp.symbols('i delta1 N', positive=True)
de = d1 * i**sp.Rational(-1, 2)
e1 = sp.powsimp(sp.expand_power_base(de**2 * i**2)); e2 = sp.simplify(sp.powsimp(sp.expand_power_base(de**(2 - N) * i**2, force=True)) / (d1**(2 - N) * i**(1 + N / 2)))
print("delta^2 i^2 =", e1, "; delta^(2-N) i^2 / (d1^(2-N) i^(1+N/2)) =", sp.simplify(e2))
print("P >= c (i / i^(1+N/2))^3 = i^", sp.simplify(3 * (1 - (1 + N / 2))))
al, p = sp.symbols('alpha p', positive=True)
print("(7.1): V-sum exponent of i:", sp.expand(3*N/2 + 2*al + 2), " of 2^i:", sp.expand(-2*al - 2 + 2))
print("(7.2): exponent of i:", sp.expand(3*N/2 + p), " of 2^i:", sp.expand(2 - p))
print("(7.3): exponent of i:", 3*N/2 + 4, " of 2^i:", 2 - 4)
print("ALL ASSERTIONS PASSED")
