#!/usr/bin/env python3
"""Audit of GROWTH-2, Lemma 10: number of integers y in an interval for which F(y) is the square of an integer.

(1) Exact counts for families chosen to have many square values (near squares, Pell, x^3-type, double roots, products),
    against 510 H^(1/9) L^(2/3).  Only the coefficients change; the bound must not depend on them.
(2) The steps of the proof: at most 34 intervals, the length of the part where |h'''| > lambda, and the inequality
    (y3-y0)^6 max|h'''| >= 6 for quadruples of integers with integer values of h."""
import math, random, itertools
import numpy as np
from fractions import Fraction as Fr
random.seed(5)
isq = lambda n: n >= 0 and math.isqrt(n)**2 == n
def ev(c, y):
    s = Fr(0)
    for a in reversed(c): s = s*y + a
    return s
def is_square_poly(c):
    c = [Fr(x) for x in c] + [Fr(0)]*(5 - len(c)); c0, c1, c2, c3, c4 = c
    if c4: return c4 > 0 and 8*c1*c4*c4 - 4*c2*c3*c4 + c3**3 == 0 and 64*c0*c4**3 == (4*c2*c4 - c3*c3)**2
    if c3: return False
    if c2: return c2 > 0 and c1*c1 == 4*c0*c2
    return c1 == 0 and c0 >= 0
fam = {
 'y': [0, 1], 'y^3': [0, 0, 0, 1], '2y^2+1': [1, 0, 2], 'y^2+y (near square)': [0, 1, 1], 'y(y+1)(2y+1)/6': [0, Fr(1, 6), Fr(1, 2), Fr(1, 3)],
 '(y^2)^2+1': [1, 0, 0, 0, 1], '(y^2+y)^2+720720': [720720, 0, 1, 2, 1], 'y^2+720720': [720720, 0, 1], '4y(y-1)(y-2)(y-3)... +1': [1, -24, 44, -24, 4],
 'double root y^2(2y^2+1)': [0, 0, 1, 0, 2], 'double root (y-7)^2 y': [0, 49, -14, 1], '-(y-500)^2+500^2+...': [0, 1000, -1], '-(y^2)+10^6': [10**6, 0, -1],
 'y^2(5000-y)': [0, 0, 5000, -1], 'constant 2': [2], 'triangular 8y+1': [1, 8], 'y^4+y^3+y^2+y+1': [1, 1, 1, 1, 1], 'negative': [-1, 0, -1]}
# real polynomials through five prescribed squares, and sums square + small perturbation with rational coefficients
def interpolate(pts):
    n = len(pts); c = [Fr(0)]*n
    for i, (xi, yi) in enumerate(pts):
        p = [Fr(1)]; d = Fr(1)
        for j, (xj, _) in enumerate(pts):
            if j != i: p = [(-xj*(p[k] if k < len(p) else 0)) + (p[k - 1] if k else 0) for k in range(len(p) + 1)]; d *= xi - xj
        for k in range(len(p)): c[k] += yi*p[k]/d
    return c
for k in range(6):
    xs = sorted(random.sample(range(0, 40), 5)); fam['through 5 squares, no. %d' % k] = interpolate([(x, random.randrange(0, 60)**2) for x in xs])
for q in (24, 120): fam['((y^2+y)/2)^2 + (y^2+y)/%d' % q] = [0, Fr(1, q), Fr(1, 4) + Fr(1, q), Fr(1, 2), Fr(1, 4)]
worst = 0
for L in (100, 1000, 10000):
    for nm, c in fam.items():
        if is_square_poly(c): print('is a square, skipped:', nm); continue
        vals = [ev(c, y) for y in range(L)]; cnt = sum(1 for v in vals if v.denominator == 1 and isq(v.numerator))
        top = max(float(max(vals)), 1.0); H = max(1.0, math.sqrt(top)*1.0000001); ok_h = H <= L**3; b = 510*H**(1/9)*L**(2/3)
        worst = max(worst, cnt/b)
        if L == 10000: print('L=%6d  H=%9.3g  H<=L^3 %s  squares: %5d   bound %9.0f   %s' % (L, H, ok_h, cnt, b, nm))
        assert not ok_h or cnt <= b
print('largest ratio count/bound: %.2e' % worst)
# (2) steps of the proof
def poly_np(c): return np.polynomial.Polynomial([float(x) for x in c])
mxint = 0; mxlen = 0; q_ok = 0; q_min = 9e99
for nm, c in fam.items():
    if is_square_poly(c) or len([x for x in c if x]) == 0 or len(c) == 1: continue
    F = poly_np(c); N = 4*F**2*F.deriv(3) - 6*F*F.deriv()*F.deriv(2) + 3*F.deriv()**3; L = 1000
    ys = np.linspace(0, L, 200001); Fv = F(ys); H = math.sqrt(max(Fv.max(), 1)); lam = min(1.0, H**(2/3)/L**2)
    pos = Fv > 0; h3 = np.zeros_like(ys); h3[pos] = N(ys[pos])/(8*Fv[pos]**2.5)
    state = np.where(~pos, 0, np.where(np.abs(h3) > lam, 2, 1)*np.sign(h3) + 5); ch = np.nonzero(np.diff(state))[0]
    mxint = max(mxint, len(ch) + 1); st = [0] + [int(i) + 1 for i in ch] + [len(ys)]
    for a, b in zip(st[:-1], st[1:]):
        if state[a] in (3, 7): mxlen = max(mxlen, (ys[b - 1] - ys[a])/(5*(H/lam)**(1/3)))
    good = [y for y in range(0, 300) if (lambda v: v.denominator == 1 and isq(v.numerator) and v > 0)(ev(c, y))]
    for a, b in zip(st[:-1], st[1:]):
        if state[a] in (0, 5): continue
        g = [y for y in good if ys[a] <= y <= ys[b - 1]]
        for i in range(len(g) - 3):
            t = np.linspace(g[i], g[i + 3], 2001); m = np.max(np.abs(N(t)/(8*F(t)**2.5))); r = (g[i + 3] - g[i])**6*m/6; q_min = min(q_min, r); q_ok += 1
print('largest number of intervals seen: %d (at most 34)' % mxint)
print('largest (length of an interval with |h\'\'\'| > lambda)/(5 (H/lambda)^(1/3)): %.3f (must be <= 1)' % mxlen)
print('quadruples: %d, smallest (y3-y0)^6 max|h\'\'\'|/6: %.3g (must be >= 1)' % (q_ok, q_min))
