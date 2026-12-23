#!/usr/bin/env python3
"""Theorem I+ (BLIND13-RATES, sections 2, 5.1, 6): exponents and scales for 1 < kappa <= 2 and for the borderline law.
 x = log R_m >= log L.  All conditions are functions of x (and of the ratio of thin rings), so they are checked for x >= x_0
 and the smallest x_0 is printed.  Unspecified constants C are replaced by CC."""
from mpmath import mp, mpf, log, ceil, floor, power
from fractions import Fraction as Fr
mp.dps = 60
CC = mpf(10)**6
bad = 0
# exponents (2.1)-(2.3), exact or with interval-safe margins
for p in range(1, 13):
    for D in range(2, 65):
        b = (D + 2) * p; a = (D + 2) * p * p + 2 * D * p; M = 10 * a; B = M * M + M
        ok = (Fr(b, p) - D == 2) and (a - p * b == 2 * D * p) and (a - b >= 2 * D) and 2 * a > D
        s = mpf(1) / (40 * M * B)                       # log_2 of the largest allowed ratio of Lambda
        ok &= power(2, (2 * B + 1) * s) <= 1 + mpf(1) / (20 * M)
        ok &= M * (power(2, B * s) - 1) <= mpf(1) / 20
        ok &= 4 * a * (power(2, s) - 1) < mpf(1) / 10
        # (4.3): exponents 0.4M+0.2 at X^-, 0.2 at X, loss R^C <= X^{1/100}
        ok &= (mpf(2 * M + 1) / 5 * (1 - mpf(1) / (20 * M)) + mpf(1) / 5 - mpf(1) / 100) >= mpf('0.4') * M + mpf('0.3')
        ok &= (4 * a + mpf('0.3')) / power(2, s) >= mpf('3.8') * a
        # Step 5: r_{N+1} (X^-)^{-2a}
        ok &= 2 * a + 2 * a * (1 - mpf(1) / (20 * M)) - mpf(1) / 100 >= mpf('3.9') * a
        # Case 2: remainder of the corrections against (rho^0)^p X^{-1}; measure exponent
        ok &= 2 * D * p * (1 - mpf(1) / (20 * M)) - mpf(1) / 100 >= D * p + 1
        ok &= mpf(b) / p - D - mpf(1) / 1000 - mpf(1) / 200 > 1
        # 4.6: a-b-1/10 >= 2D-1/2 and 2D-1/2 > D/2
        ok &= (a - b - mpf(1) / 10 >= 2 * D - mpf(1) / 2) and (2 * D - mpf(1) / 2 > mpf(D) / 2 + mpf(1) / 100)
        bad += (not ok)
print('exponents p=1..12, D=2..64: violations', bad)


def conditions(x, law, kap, A, p, d, nu):
    """list of log-type inequalities at log R_m = x (True if satisfied)"""
    D = int(ceil(mpf(A)**kap)) if law == 'pow' else 2 * A
    b = (D + 2) * p; a = (D + 2) * p * p + 2 * D * p; M = 10 * a; B = M * M + M
    f = 1 if law == 'pow' else 2
    q = ceil(40 * f * M * B * (kap if law == 'pow' else 1) * log(A, 2))
    r = mpf(A)**(1 / q)                                 # log R_{m+1} = r log R_m
    Lam = (lambda y: y**kap) if law == 'pow' else (lambda y: Cst * y * log(y))
    ls = log(Lam(r * x) / Lam(x)); lsmin = (kap if law == 'pow' else 1) * log(A) / q
    C9 = 4 * d + 1; C6 = 1000 * (4 * C9 + 5); gst = nu / 2
    out = {}
    out['ratio'] = ls * 40 * M * B <= log(2) * (1 + mpf(10)**(-30))
    out['S2'] = (r**(2 * B + 1) <= 2)
    out['S3'] = log(nu) + x / (2 * r) >= log((M + D) * Lam(x))
    out['S4'] = log(mpf(8)) + r * x / 2 + 1 <= x + log(1 - mp.exp(-(1 - 1 / r) * x)) if (1 - 1 / r) * x > 1 else False
    out['R^C<=X^1/1000'] = CC * x <= Lam(x) / 1000
    out['X0^{a(s-1)}>=16'] = Lam(x) * a * (mp.exp(lsmin) - 1) >= log(mpf(16))
    steps = 1 + 2 * d * x / lsmin
    loss = C6 * log(x) * steps + 2
    out['strip'] = Lam(x) / 4 - 2 - loss >= Lam(x) / 8
    N = q * log(x) / log(A) + steps                     # upper bound for N while the ring is recent (log L >= 1)
    out['count: C c^-1 <= x^3'] = CC * 8000 * N**2 / gst <= x**3
    out['old modes'] = CC * Lam(x)**mpf('0.5') * log(4 * Lam(x)**2 * (CC * log(Lam(x)))**2 + 1) <= Lam(x) / 1000
    return out, dict(D=D, M=M, B=B, q=q, C6=C6)


def smallest(law, kap, A, p, d, nu):
    lo = None
    for e in range(2, 6000):
        x = mpf(10)**(mpf(e) / 2)
        c, info = conditions(x, law, kap, A, p, d, nu)
        if all(c.values()):
            # must stay true for larger x
            tail = all(all(conditions(x * mpf(10)**(mpf(j) / 3), law, kap, A, p, d, nu)[0].values()) for j in range(1, 60))
            if tail:
                prev, _ = conditions(mpf(10)**(mpf(e - 1) / 2), law, kap, A, p, d, nu)
                return e / 2, [k for k, v in prev.items() if not v], info
    return None


for (kap, A, p, d) in [(mpf(2), 2, 1, 1), (mpf('1.5'), 2, 1, 1), (mpf('1.5'), 2, 2, 3), (mpf('1.5'), 3, 1, 2), (mpf('1.2'), 2, 1, 1), (mpf('1.05'), 2, 1, 1)]:
    e, last, info = smallest('pow', kap, A, p, d, mpf('0.01'))
    print('kappa=%s A=%d p=%d d=%d: D=%d M=%d q=%s C_6=%d; all conditions for log L >= 10^%.1f; the last ones to become true: %s' % (
        mp.nstr(kap, 3), A, p, d, info['D'], info['M'], mp.nstr(info['q'], 3), info['C6'], e, ', '.join(last)))
for (A, p, d) in [(2, 1, 1), (2, 2, 2)]:
    D = 2 * A; a = (D + 2) * p * p + 2 * D * p; M = 10 * a; B = M * M + M; q = 80 * M * B * log(A, 2)
    C6 = 1000 * (4 * (4 * d + 1) + 5)
    Cst = ceil(8 * (C6 * 2 * d * q / log(A) + C6) + 1)
    e, last, info = smallest('bord', mpf(1), A, p, d, mpf('0.01'))
    print('borderline law, A=%d p=%d d=%d: C_*=%s; all conditions for log L >= 10^%.1f; last: %s' % (A, p, d, mp.nstr(Cst, 3), e, ', '.join(last)))
