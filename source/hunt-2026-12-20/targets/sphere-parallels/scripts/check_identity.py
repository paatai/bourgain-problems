#!/usr/bin/env python3
"""Exact check of the root identity used in the size comparison.

Q(y) = sum_{k=0}^M (-1)^k a_k y^{M-k},  a_k = (2l-2k)!/(k!(l-k)!(n-2k)!),  n = l-r = 2M+delta,
so that P_l^{(r)}(x) = 2^{-l} x^delta Q(x^2).
Q is orthogonal on (0,1) for the weight y^{delta-1/2} (1-y)^r, normalized moments
   mu_j = (delta+1/2)_j / (delta+r+3/2)_j.
Second-kind polynomial  Q_H(t) = I_s[(H(t)-H(s))/(t-s)].
Claim: sigma(y) H'(y) Q_H(y) == lc(H)^2 * K  (mod H),  sigma = y(1-y), with
   K = M! (al+1)_M (be+1)_M (al+be+2)_{M-1} / (al+be+2)_{2M-1}^2,  al = delta-1/2, be = r.
"""
import sympy as sp
from math import factorial
from fractions import Fraction

y, s = sp.symbols('y s')


def poch(a, j):
    p = Fraction(1)
    for i in range(j):
        p *= (a + i)
    return p


def Qpoly(l, r):
    n = l - r
    M, d = divmod(n, 2)
    return sp.Poly(sum((-1)**k * sp.Rational(factorial(2*l-2*k), factorial(k)*factorial(l-k)*factorial(n-2*k)) * y**(M-k)
                       for k in range(M+1)), y), M, d


ok = True
for l in range(2, 26):
    for r in range(0, l - 1):
        Q, M, d = Qpoly(l, r)
        if M < 1:
            continue
        al = Fraction(2*d - 1, 2); be = Fraction(r)
        mu = [poch(al + 1, j) / poch(al + be + 2, j) for j in range(2*M)]
        coeffs = Q.all_coeffs()[::-1]  # coeffs[i] = coefficient of y^i
        # Q_H(t) = sum_k h_k sum_{i+j=k-1} t^i mu_j
        QH = 0
        for kk in range(1, M+1):
            for i in range(kk):
                j = kk - 1 - i
                QH += coeffs[kk] * sp.Rational(mu[j].numerator, mu[j].denominator) * y**i
        expr = sp.Poly(sp.expand(y*(1-y)*Q.diff(y).as_expr()*QH), y)
        rem = expr.rem(Q)
        K = Fraction(factorial(M)) * poch(al+1, M) * poch(be+1, M) * poch(al+be+2, M-1) / poch(al+be+2, 2*M-1)**2
        lc = Q.LC()
        C = sp.Rational(lc)**2 * sp.Rational(K.numerator, K.denominator)
        if not (rem.degree() <= 0 and sp.simplify(rem.as_expr() - C) == 0):
            ok = False
            print("FAIL", l, r, rem, C)
print("identity sigma*H'*Q_H == lc^2*K mod H checked for 2 <= l <= 25, all r with M >= 1:", ok)
