#!/usr/bin/env python3
"""Section 11 of v03: check (S1)-(S5) and EVERY comparison of scales of Sections 2-10
in logarithmic form for the two families of scales of Theorem 3.

All quantities are logarithms (natural), computed with mpmath.  "CC" is the size that is
given to every unspecified constant C (exponents of R).  The list of inequalities is the
referee's own list, made from the text of Sections 2-10 (line numbers of v03.tex).
"""
from mpmath import mp, mpf, log, exp
mp.dps = 60


def consts(p):
    b1 = (p + 1) * (p + 2)
    b2 = b1 + 4
    b3 = 100 * p * p * b1
    J = 5 * b3
    A0 = 10**4 * p * (2 * J * b2 + 2)
    return b1, b2, b3, J, A0


def case_i(p, kappa, logL):
    b1, b2, b3, J, A0 = consts(p)
    k1 = (mpf(2) + kappa) / 2
    a = 2
    while mpf(a) ** k1 < A0:
        a = a + 1 if a < 1000 else int(a * 1.01) + 1
    A1 = mpf(a) ** k1
    lR = lambda m: mpf(a) ** m * logL
    Th = lambda m: lR(m) ** k1
    lell = lambda m: 2 * k1 * log(lR(m))          # log of ell_m
    delta = min(mpf(1), (k1 - 2) / 2)
    return dict(a=a, A1=A1, lR=lR, Th=Th, lell=lell, k1=k1, delta=delta, eb=1 + delta, bc=delta)


def case_ii(p, d, nu, logL):
    b1, b2, b3, J, A0 = consts(p)
    eta = mpf(1) / 20 / 4**d
    c0 = nu * eta / mpf(A0) ** 2
    lR = lambda m: m * log(mpf(A0)) + logL
    Th = lambda m: c0 * exp(lR(m))
    lell = lambda m: log(eta) + lR(m)
    return dict(a=2, A1=mpf(A0), lR=lR, Th=Th, lell=lell, eb=mpf(2), bc=mpf(1), c0=c0, eta=eta)


def inequalities(p, d, nu, S, m, CC):
    """yield (name, line, lhs, rhs); the inequality is lhs <= rhs"""
    b1, b2, b3, J, A0 = consts(p)
    lR, Th, lell = S['lR'], S['Th'], S['lell']
    ell = lambda q: exp(lell(q)) if lell(q) < 10**6 else mpf('inf')
    R = lambda q: exp(lR(q)) if lR(q) < 10**6 else mpf('inf')
    nl = lambda q: nu * ell(q)
    q = m
    yield 'S1a 100 R_m <= R_{m+1}', 1950, log(100) + lR(m), lR(m + 1)
    yield 'S1b R_{m+1}<=R_m^a', 1950, lR(m + 1), S['a'] * lR(m) * (1 + mpf(10)**-40)
    yield 'S1c 2l_m<=l_{m+1}', 1950, log(2) + lell(m), lell(m + 1)
    yield 'S1d l_m<=c_d R_m', 1950, lell(m), log(mpf(1) / 20 / 4**d) + lR(m) + mpf(10)**-40
    yield 'S2a', 1951, A0 * Th(m), Th(m + 1) * (1 + mpf(10)**-40)
    yield 'S2b', 1951, Th(m + 1), S['A1'] * Th(m) * (1 + mpf(10)**-40)
    yield 'S3', 1952, CC * lR(m + 2), Th(m)
    yield 'S4', 1953, Th(m + 2), nl(m) * (1 + mpf(10)**-40)
    # -------- distances (places 1,6,8c,8d,15,20,30,31,33)
    if lR(m + 1) < 10**5:
        yield 'ring thickness > l_{m+1}+1 (h(x\')=0)', 885, ell(m + 1) + 1, R(m + 1) - R(m)
        yield 'O cap I empty', 473, R(m) + ell(m + 1), R(m + 1) - ell(m + 1)
        yield 'dist >= R/2', 574, R(m + 1) / 2, R(m + 1) - ell(m + 1) - (R(m) + 2 * ell(m + 1))
        yield 'Step1: R_{q-1}/2', 1393, R(m + 1) / 2, R(m + 1) - ell(m + 1) - R(m) - 1
        yield 'Step2: 3/4 l_m', 1406, ell(m + 1) * mpf(3) / 4, R(m + 1) - R(m)
        yield 'max points R_m-3l_m incr.', 1461, R(m) - 3 * ell(m), R(m + 1) - 3 * ell(m + 1)
        yield '3 nu l_+ <= 2 nu R_+', 1719, 3 * nl(m + 1) + CC * lR(m + 1), 2 * nu * R(m + 1)
        yield 'quasi: R^C e^{-2nuR_{q-1}} <= e^{-2nu l_{q-1}}', 1393, CC * lR(m + 1), 2 * nu * (R(m) - ell(m))
    # -------- boundary terms
    yield 'Pbdy in sizesp', 1713, (4 * b3) * Th(m + 1) + CC * lR(m + 1) + mpf('0.2') * Th(m), nl(m) / 2
    yield 'Y in sizesp', 1713, 4 * b3 * Th(m + 1) + CC * lR(m + 1), mpf('2.5') * nl(m + 1)
    yield 'class C', 1813, (2 * b3 + 20) * Th(m + 1) + CC * lR(m + 1), nl(m + 1) / 4
    yield 'class C <= vr^{3b3}', 1824, 3 * b3 * Th(m + 1), nl(m + 1) / 4
    yield 'Pex1', 1751, 3 * (2 * J * b2 + 2) * Th(m) + CC * lR(m + 2), nl(m + 1) / 2
    yield 'Pex2', 1816, 2 * Th(m + 1) + CC * lR(m + 2), nl(m + 1) / 2
    yield 'Pbdy (Em)(b)', 1858, CC * lR(m + 2), nl(m + 1) / 2
    yield 'zaq', 1763, (b3 / mpf(2)) * Th(m) + CC * lR(m + 1), nl(m)
    yield 'newfreq e^{-nu l_m/2}', 1706, Th(m), nl(m) / 2
    yield 'equation', 1326, Th(m + 1), nl(m) / 2
    yield 'replace', 1441, Th(m + 1) + log(2), nl(m)
    yield 'f: vr_0^200', 1451, 200 * Th(m) + CC * lR(m + 1), 2 * nl(m)
    yield 'block a: g', 504, CC * lR(m + 1), 2 * nl(m)
    yield 'eigen: g_{m+1}', 1412, CC * lR(m + 1), nl(m)
    # -------- powers
    yield 'chiboundp', 1748, CC * lR(m + 1), mpf('0.05') * Th(m)
    yield 'r_fin', 1726, (2 * J * b2 + 2) * Th(m), Th(m + 1) / (10**4 * p) * (1 + mpf(10)**-40)
    yield 'small', 1128, CC * lR(m + 2), Th(m + 1)
    yield 'twist: shift 2', 1233, CC * lR(m + 2), mpf('0.7') * Th(m)
    yield 'q">q', 1892, (p + 1) * Th(m), mpf('0.4') * Th(m + 1)
    yield 'measure', 1918, CC * lR(m + 1) + lR(m), 2 * Th(m) / p
    yield 'Uconv', 1339, 10 * Th(m) + CC * lR(m), mpf('0.4') * Th(m + 1)
    yield 'shell', 1357, CC * lR(m + 2), 2 * Th(m)
    yield 'shell2', 1358, 2 * Th(m) + 108 * Th(m), mpf('0.9') * Th(m + 1)
    yield 'c_{m+1}', 1924, 120 * Th(m) + 2 * p * (2 * J * b2 + 2) * Th(m) + 10, Th(m + 1) * (p - mpf(1) / 2)


def logcalL(p, d, S, m, Nst):
    """upper bound of log cal L_m: sum over all labels of the exact maximum over real j>=1"""
    c1 = p * (p + 2) * (d + 2)
    tot = mpf(0)
    nonempty = 0
    for q in range(1, m + 1):
        sig = S['bc'] / (8 * Nst * mpf(m - q + 1) ** S['eb']) * S['Th'](q) / 10
        lRq = S['lR'](q)
        # term of one label: p(p+2) log(1+j^2 R^{d+1}) - sig*j
        jj = max(mpf(1), c1 / sig)
        t = p * (p + 2) * (log(2) + 2 * log(jj) + (d + 1) * lRq) - sig * jj
        if t > 0:
            nonempty += 1
            tot += exp(d * (lRq + log(3))) * t if lRq < 10**7 else mpf('inf')
    return tot, nonempty


if __name__ == '__main__':
    bad = 0
    CC = mpf(10) ** 6
    for p in (1, 2, 3):
        for d in (1, 3):
            nu = mpf('0.01')
            runs = [('i kappa=%s' % k, case_i(p, mpf(k), mpf(10) ** e)) for k, e in
                    ((2.1, 40), (2.5, 30), (3, 25), (6, 20))]
            runs.append(('ii', case_ii(p, d, nu, mpf(200))))
            for name, S in runs:
                worst = {}
                for m in range(0, 40):
                    for nme, line, l, r in inequalities(p, d, nu, S, m, CC):
                        ok = l <= r
                        if not ok:
                            bad += 1
                            print('FAIL', p, d, name, m, nme, line, mp.nstr(l, 8), mp.nstr(r, 8))
                        if r != mpf('inf') and r > 0:
                            worst[nme] = max(worst.get(nme, mpf(0)), l / r)
                print('p=%d d=%d case %-14s a=%s  worst ratios: S2a %s S4 %s Pbdy %s classC %s f200 %s' % (
                    p, d, name, S['a'], *[mp.nstr(worst.get(k, mpf(-1)), 5) for k in
                                          ('S2a', 'S4', 'Pbdy in sizesp', 'class C', 'f: vr_0^200')]))
    print('failures:', bad)
