#!/usr/bin/env python3
"""Exact checks of the basic formulas used in NOTE.md / CONSTRUCTOR.md.

1. P_l^{(r)}(x) = 2^{-l} sum_k (-1)^k a_k x^{n-2k},  a_k = (2l-2k)!/(k!(l-k)!(n-2k)!),  n = l-r.
2. a_k = r! * multinomial(2l-2k; k, l-k, n-2k, r)  (so a_k is an integer divisible by r!).
3. P_l^{(r)} = (2r-1)!! C_{l-r}^{(r+1/2)}  (Gegenbauer).
4. Laplace-type formula: P_l^{(r)}(x) is proportional to
       sum_k C(l, r+2k) C(r+2k, k) 4^{-k} x^{l-r-2k} (x^2-1)^k.
5. Associated Legendre P_l^r(x) = (-1)^r (1-x^2)^{r/2} P_l^{(r)}(x) satisfies the associated Legendre ODE,
   and the real spherical harmonics cos(r phi) P_l^r(cos theta), sin(r phi) P_l^r(cos theta) are
   eigenfunctions of the Laplace-Beltrami operator with eigenvalue -l(l+1).
All checks are exact (sympy rational arithmetic).
"""
import sympy as sp
from math import factorial, comb

x, t, th, ph = sp.symbols('x t theta phi')


def a(l, r, k):
    n = l - r
    return sp.Rational(factorial(2*l-2*k), factorial(k)*factorial(l-k)*factorial(n-2*k))


def deriv_formula(l, r):
    n = l - r
    return sp.Rational(1, 2**l) * sum((-1)**k * a(l, r, k) * x**(n-2*k) for k in range(n//2 + 1))


ok = True
for l in range(0, 16):
    Pl = sp.legendre(l, x)
    for r in range(0, l + 1):
        d = sp.diff(Pl, x, r)
        if sp.expand(d - deriv_formula(l, r)) != 0:
            print("FAIL 1", l, r); ok = False
        n = l - r
        for k in range(n//2 + 1):
            mult = factorial(2*l-2*k) // (factorial(k)*factorial(l-k)*factorial(n-2*k)*factorial(r))
            if factorial(r) * mult != a(l, r, k) or (factorial(k)*factorial(l-k)*factorial(n-2*k)*factorial(r)) * mult != factorial(2*l-2*k):
                print("FAIL 2", l, r, k); ok = False
        dfact = sp.factorial2(2*r-1) if r > 0 else 1
        g = sp.gegenbauer(n, sp.Rational(2*r+1, 2), x)
        if sp.expand(d - dfact*g) != 0:
            print("FAIL 3", l, r); ok = False
        lap = sum(comb(l, r+2*k)*comb(r+2*k, k)*sp.Rational(1, 4**k)*x**(n-2*k)*(x**2-1)**k for k in range(n//2 + 1))
        lap = sp.expand(lap)
        if d == 0:
            continue
        ratio = sp.simplify(d / lap)
        if not ratio.is_number:
            print("FAIL 4", l, r, ratio); ok = False
print("formulas 1-4 checked for l <= 15:", ok)

# 5. eigenfunction check on S^2 in spherical coordinates
ok5 = True
for l in range(0, 7):
    for r in range(0, l + 1):
        Plr = (-1)**r * (1 - x**2)**sp.Rational(r, 2) * sp.diff(sp.legendre(l, x), x, r)
        ode = sp.diff((1 - x**2)*sp.diff(Plr, x), x) + (l*(l+1) - sp.Rational(r*r, 1)/(1 - x**2))*Plr
        if sp.simplify(ode) != 0:
            print("FAIL 5a", l, r); ok5 = False
        for trig in (sp.cos(r*ph), sp.sin(r*ph)):
            Y = trig * Plr.subs(x, sp.cos(th))
            lap = sp.diff(sp.sin(th)*sp.diff(Y, th), th)/sp.sin(th) + sp.diff(Y, ph, 2)/sp.sin(th)**2
            if sp.simplify(lap + l*(l+1)*Y) != 0:
                print("FAIL 5b", l, r); ok5 = False
print("eigenfunction checks for l <= 6:", ok5)
