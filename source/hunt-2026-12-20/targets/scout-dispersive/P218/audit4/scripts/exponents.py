#!/usr/bin/env python3
"""Exact check of every exponent and numerical constant used in CONSTRUCTOR4 (frozen 13:50), written
independently by the auditor.  Every claim 'A >= B' with a parameter p >= 1 is proved for ALL real p >= 1:
put p = 1+s and check that numerator and denominator of A-B, as polynomials in s, have coefficients of one sign.
Exponents: 'eps^A <= eps^B for eps < 1' means A >= B; a slow factor is absorbed if A > B strictly."""
import sympy as sp

p, s, mu = sp.symbols('p s mu', positive=True)
R = sp.Rational
iota = R(1, 1000)
J = 999
nbad = 0


def nonneg(expr, strict=False):
    e = sp.together(sp.sympify(expr).subs(p, 1 + s))
    n, d = sp.fraction(e)
    cn = sp.Poly(sp.expand(n), s).all_coeffs() if n.has(s) else [sp.nsimplify(n)]
    cd = sp.Poly(sp.expand(d), s).all_coeffs() if d.has(s) else [sp.nsimplify(d)]
    if all(c <= 0 for c in cd):
        cd = [-c for c in cd]
        cn = [-c for c in cn]
    ok = all(c >= 0 for c in cn) and all(c >= 0 for c in cd) and any(c > 0 for c in cd)
    if strict:
        ok = ok and cn[-1] > 0          # value at p = 1 positive, all coefficients >= 0
    return bool(ok)


def check(name, A, B, strict=True):
    """A >= B (strict: A > B) for all p >= 1."""
    global nbad
    ok = nonneg(sp.sympify(A) - sp.sympify(B), strict)
    v1 = sp.N((sp.sympify(A) - sp.sympify(B)).subs(p, 1), 6)
    vi = sp.N(sp.limit(sp.sympify(A) - sp.sympify(B), p, sp.oo), 6)
    if not ok:
        nbad += 1
    print(f"{'ok ' if ok else 'BAD'} {name:74s} margin p=1: {v1}   p=inf: {vi}")


rp = (J + 1)**2 * p + 1
a = mu / (32 * rp)
M = (J + 1) * p + 1
kap = 4 * a * (M - 1)
print('--- Section 2')
check('M-1 = p/iota (>=)', M - 1, p / iota, False)
check('M-1 = p/iota (<=)', p / iota, M - 1, False)
check('largest index J+(J+1)J: degree <= r_+', rp, (J + (J + 1) * J) * p + 1)
check('kap <= mu/8 (divided by mu)', R(1, 8), sp.simplify(kap / mu))
check('4 a r_+ <= mu/8', R(1, 8), sp.simplify(4 * a * rp / mu), False)
check('Lemma 2: 2a <= mu/(16 r_+)', 1 / (16 * rp), sp.simplify(2 * a / mu), False)
check('Lemma 2 (2.1): mu/(4r_+) > 2a (room for c)', 1 / (4 * rp), sp.simplify(2 * a / mu))
check('Lemma 2 (2.2): mu/(8r_+) > 2a', 1 / (8 * rp), sp.simplify(2 * a / mu))
check('Lemma 5: mu/(4r_+) > 4a', 1 / (4 * rp), sp.simplify(4 * a / mu))
check('Lemma 6: 4a < mu/16', R(1, 16), sp.simplify(4 * a / mu))
check('Lemma 6: 4a(p-1) < mu/16', R(1, 16), sp.simplify(4 * a * (p - 1) / mu))
check('action of Mat: beta = 4a <= mu/4', R(1, 4), sp.simplify(4 * a / mu))
check('Lemma 6, i>=2: ip-1 >= (p-1)+p at i=2', 2 * p - 1, 2 * p - 1, False)
print('--- constants of Lemma 6')
from fractions import Fraction as Fr
from math import factorial, comb
worst = 1
for q in range(1, 200):
    th = Fr(1, 200 * 3**q * factorial(q + 1))
    lo = (1 - th)**(q + 1)
    worst = min(worst, lo)
    assert lo >= Fr(99, 100)
    assert 2 * 3**(q - 1) + 1 <= 3**q
    assert q * factorial(q + 1) * 3**q * th == Fr(q, 200)
    # total of |d_n d_j Z| over n != j, divided by p|lam|eta^{p-1}: 1/200 + 1/100 <= 1/32
    assert Fr(1, 200) + Fr(1, 100) <= Fr(1, 32)
    # diagonal: 0.99 - 0.01 >= 1/2
    assert Fr(99, 100) - Fr(1, 100) >= Fr(1, 2)
    assert Fr(1, 2) - Fr(1, 32) - Fr(2, 32) >= Fr(1, 4)
    # Bernoulli for all q: (1-th)^{q+1} >= 1-(q+1)th = 1-1/(200*3^q*q!) >= 1-1/600
    assert (q + 1) * th <= Fr(1, 600)
print('ok  (1-theta_p)^{p+1} >= 0.99 for p<200 (min', float(worst), '), all p by Bernoulli: (p+1)theta_p <= 1/600')
print('ok  1/2-1/32-2/32 =', Fr(1, 2) - Fr(3, 32), '>= 1/4;  2*3^{p-1}+1 <= 3^p')
print('--- Section 3')
e_w2 = sp.simplify(4 * a * R(12, 5) / kap)     # w_n^2 >= eps^{e_w2}
print('    e^{-4aL} = eps^x with x =', sp.factor(e_w2))
check('w_n^2 >= eps^{3 iota}', 3 * iota, e_w2)
e_d2 = R(2) / (2 * M - 1)                       # delta^2 = eps_0^{e_d2}
check('delta^2 >= eps_0^{iota/p}', iota / p, e_d2)
e_eta = iota / p + 2 * e_w2                     # eta_s >= eps^{e_eta}
check('eta_s >= eps^{6 iota/p}', 6 * iota / p, e_eta)
check('eta_s^p >= eps^{6 iota}', 6 * iota, p * e_eta)
check('rho eta_s >= eps^{15 iota}', 15 * iota, 9 * iota + e_eta)
check('r_0 <= delta: (3/8)(2M-1) >= 1', R(3, 8) * (2 * M - 1), 1)
import mpmath as mp
print('ok ' if mp.sqrt(mp.mpf(5) / 2) * mp.e < 5 else 'BAD', 'sqrt(5/2)*e =', mp.sqrt(mp.mpf(5) / 2) * mp.e, '< 5')
tot = 5 * mp.pi**2 / 6 / 20
print('ok ' if tot < 0.5 else 'BAD', 'sum 5 sig_nu = pi^2/24 =', tot, '< 1/2, so vs_nu > 1/2')
sig = [mp.mpf(1) / (20 * (n + 1)**2) for n in range(200)]
assert all(mp.coth(x / 4) <= 5 / x for x in sig)
print('ok  Th_nu: sum_k e^{-sig|k|/2} = coth(sig/4) <= 5/sig for sig <= 1/20')
sp6 = R(6, 5)
check('e^{-kap L} = eps^{12/5} = eps_{nu+1}^2', R(12, 5), 2 * sp6, False)
print('--- Section 4')
b0 = R(3, 8)                                    # r = eps^{3/8}
check('start: 4*(3/8) > 1', 4 * b0, 1)
check('Qh entries: 1-2*(3/8)-3iota >= 1/4-3iota', 1 - 2 * b0 - 3 * iota, R(1, 4) - 3 * iota, False)
check('HS norm of Qh (slow N): 1/4-3iota > 1/4-4iota', R(1, 4) - 3 * iota, R(1, 4) - 4 * iota)
check('dg/dy on half radius: 1-15iota', 1 - (9 * iota + e_eta), 1 - 15 * iota)
check('dQh/dy: 1/4-3-15 > 1/4-19', R(1, 4) - 18 * iota, R(1, 4) - 19 * iota)
check('(4.2) g: 1-15-9 > 1-25', 1 - 24 * iota, 1 - 25 * iota)
check('(4.2) Qh: 1/4-4-9 > 1/4-14', R(1, 4) - 13 * iota, R(1, 4) - 14 * iota)
check('rho_{nu+1} <= rho_nu/8 : (6/5)*9iota > 9iota', sp6 * 9 * iota, 9 * iota)
check('Step 2: rho K < al : 9iota > 8iota', 9 * iota, 8 * iota)
check('F0: 1-8 > 1-9', 1 - 8 * iota, 1 - 9 * iota)
check('p_k l2: w_n^{-1} <= eps^{-2iota}', 2 * iota, e_w2 / 2)
check('F1: 1-2-8 (slow) >= 1-10', 1 - 10 * iota, 1 - 10 * iota, False)
check('added term in P2: 1+3/4-8iota > 1', 1 + 2 * b0 - 8 * iota, 1)
check('F2: 1-3-8 >= 1-11', 1 - 11 * iota, 1 - 11 * iota, False)
check('(4.8): 1-11 > 1-12', 1 - 11 * iota, 1 - 12 * iota)
check('dF/dth: 1-12 > 1-13', 1 - 12 * iota, 1 - 13 * iota)
check('dF/dy: 1-12-15 >= 1-27', 1 - 12 * iota - 15 * iota, 1 - 27 * iota, False)
check('flow stays, y: 1-13 > 15', 1 - 13 * iota, 15 * iota)
check('flow stays, z: 1-12iota > 3/4+3iota', 1 - 12 * iota, 2 * b0 + 3 * iota)
check('I_n change: 1-13 > 1-14', 1 - 13 * iota, 1 - 14 * iota)
check('|Phi-id|_*: y part 1-13-6 > 3/5', 1 - 19 * iota, R(3, 5))
check('|Phi-id|_*: z part 5/8-15iota > 3/5', 1 - 12 * iota - b0 - 3 * iota, R(3, 5))
check('(4.10): 3/5-3/8 > 1/5', R(3, 5) - b0, R(1, 5))
check('P^{>=3}: 1+3*(3/8)*(1/5) > 6/5', 1 + 3 * b0 / 5, sp6)
check('cut-off in k: 2 > 6/5', 2, sp6)
check('Er: 1-13+3/4 > 3/2', 1 - 13 * iota + 2 * b0, R(3, 2))
check('{G,F} (y,th): 2-1-12-15 > 5/4-17', 2 - 28 * iota, R(5, 4) - 17 * iota)
check('{G,F} (z,zt): 2-3/4-3-1-12 > 5/4-17', 2 - 2 * b0 - 16 * iota, R(5, 4) - 17 * iota)
check('P^+ : 5/4-17iota > 6/5', R(5, 4) - 17 * iota, sp6)
check('Step 6(a): 2 > 1', 2, 1)
check('Step 6(b): (5/12)(1-14iota)+3/4 > 1.1', R(5, 12) * (1 - 14 * iota) + R(3, 4), R(11, 10))
check('   mu/4 >= kap', R(1, 4), sp.simplify(kap / mu))
check('   (5/24)(12/5) = 1/2', R(5, 24) * R(12, 5), R(1, 2), False)
check('Step 6(c): 4*(3/8) > 1', 4 * b0, 1)
print('--- Section 5')
check('non-diagonal part: 1/4-14 > 1/4-15 and 1-25 > 1/4-15', R(1, 4) - 14 * iota, R(1, 4) - 15 * iota)
check('dominated by the twist: 1/4-15iota > 6iota', R(1, 4) - 15 * iota, p * e_eta)
check('al/eta^p : 8iota-6iota > iota', 8 * iota - p * e_eta, iota)
check('sum: (2M-1) iota >= 2p', (2 * M - 1) * iota, 2 * p)
print('--- Section 6')
check('frequency change 1-15 > 1-16', 1 - 15 * iota, 1 - 16 * iota)
check('small divisor of om: 8iota < 1-16iota', 1 - 16 * iota, 8 * iota)
check('X_P: z part 5/8-3iota > 3/5', 1 - b0 - 3 * iota, R(3, 5))
check('eps_0^{3/5} <= delta^{2p+1}', R(3, 5) * (2 * M - 1), 2 * p + 1)
print('number of failed checks:', nbad)
