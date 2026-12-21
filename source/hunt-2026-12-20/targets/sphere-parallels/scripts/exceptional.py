#!/usr/bin/env python3
"""Rigorous check that the asymptotic margin

    Psi_{b/c}(m) = m*lam + ((1-2m)/2)*log(c/(c-b)) + kappa_I * f(m)

is positive for all m in [m_lo, 1/2], where
    lam   = log c - min(v2(c-b),2) log 2 - 2(1 - log 2),
    f(m)  = sum_{j odd >= 1} | ((2-2m)/(j+1), (2-2m)/j]  ∩  (m, 2m] |,
    m_lo  = a rational number <= (1 - sqrt(1 - b/c))/2  (left end of the admissible window),
    kappa_I = 1 (use the extra prime contribution) or 0 (do not use it).

f is continuous and piecewise linear in m with breakpoints in {2/(j+2), 1/(j+1)}; the other
terms are linear. Hence Psi is continuous and piecewise linear, and its minimum on [m_lo, 1/2] is
attained at an endpoint or a breakpoint. We evaluate f exactly (Fractions) and the logarithms with
mpmath interval arithmetic (outward rounding), and report a rigorous lower bound for min Psi.
"""
from fractions import Fraction as Fr
import sys
from mpmath import iv, mpf
iv.dps = 50


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    return v


def f_exact(m):
    A = 2 - 2*m
    tot = Fr(0)
    j = 1
    while True:
        lo, hi = A/(j+1), A/j
        if hi <= m:
            break
        a, b = max(lo, m), min(hi, 2*m)
        if b > a:
            tot += b - a
        j += 2
    return tot


def m_lo_rational(b, c):
    # rational m_lo <= (1 - sqrt(1 - b/c))/2 : take a rational upper bound for sqrt(1-b/c)
    s = iv.sqrt(iv.mpf(1) - iv.mpf(b)/iv.mpf(c))
    up = Fr(str(mpf(s.b))).limit_denominator(10**12)
    while up*up < 1 - Fr(b, c):
        up += Fr(1, 10**12)
    return (1 - up)/2


def check(b, c, use_f=True):
    e2 = v2(c - b)
    lam = iv.log(iv.mpf(c)) - min(e2, 2)*iv.log(iv.mpf(2)) - 2*(1 - iv.log(iv.mpf(2)))
    Lc = iv.log(iv.mpf(c)/iv.mpf(c - b))
    mlo = m_lo_rational(b, c)
    pts = {mlo, Fr(1, 2)}
    for j in range(1, 400):
        for q in (Fr(2, j+2), Fr(1, j+1)):
            if mlo < q < Fr(1, 2):
                pts.add(q)
    pts = sorted(pts)
    worst = None
    for m in pts:
        fm = f_exact(m) if use_f else Fr(0)
        mi = iv.mpf(m.numerator)/iv.mpf(m.denominator)
        psi = mi*lam + (1 - 2*mi)/2*Lc + iv.mpf(fm.numerator)/iv.mpf(fm.denominator)
        if worst is None or psi.a < worst[0].a:
            worst = (psi, m, fm)
    return lam, Lc, mlo, len(pts), worst


if __name__ == '__main__':
    print("Rigorous lower bound for min_{m in [m_lo,1/2]} Psi_{b/c}(m)  (interval arithmetic)")
    for (b, c) in [(1, 3), (1, 5), (3, 7)]:
        for use_f in (False, True):
            lam, Lc, mlo, npts, (psi, m, fm) = check(b, c, use_f)
            print(f"y0={b}/{c}  use_f={use_f}:  lam in [{float(lam.a):.6f},{float(lam.b):.6f}]"
                  f"  log(c/(c-b))={float(Lc.a):.6f}  m_lo={float(mlo):.6f}  #pts={npts}"
                  f"  min Psi >= {float(psi.a):.6f} at m={m} (= {float(m):.4f}), f(m)={fm}")
    print()
    print("Non-exceptional sanity: min over a few b/c of lam (crude theorem needs lam > 0):")
    from math import gcd
    bad = []
    for c in range(3, 400, 2):
        for b in range(1, c, 2):
            if gcd(b, c) != 1:
                continue
            e2 = v2(c - b)
            lam = iv.log(iv.mpf(c)) - min(e2, 2)*iv.log(iv.mpf(2)) - 2*(1 - iv.log(iv.mpf(2)))
            if not lam.a > 0:
                bad.append((b, c, float(lam.a)))
    print("pairs (b,c), c < 400 odd, b odd coprime, with lam not certified > 0:", bad)
