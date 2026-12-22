#!/usr/bin/env python3
"""Audit of GROWTH-2, section 3: the parameters N, R, J, M_*, W, kappa_0, rho_*, T are computed (log10, 200 digits) for real values of A;
(3.1), (3.2) and the inequalities of 3.2, 3.3 are checked, and the slope of log T against log A is compared with b = 648 sigma/(sigma-3).
c_8 = |mu| = delta = 1 here; other values change only the constant C."""
from mpmath import mp, mpf, log10, ceil, sqrt
mp.dps = 200

def params(sig, A, nu=2):
    sig = mpf(sig); N = int(ceil((2**(sig + 1)*A)**(1/sig)))
    while mpf(N - 1)**sig >= 2**(sig + 1)*A: N -= 1
    while mpf(N)**sig < 2**(sig + 1)*A: N += 1
    Th = mpf(1 + 220*N)
    ok31 = lambda R: 4800*mpf(220*N*R*R)**3*mpf(9)**sig*Th**sig*mpf(R)**(-2*sig) <= 1
    R = 3
    if not ok31(R):
        hi = 6
        while not ok31(hi): hi *= 2
        lo = hi//2
        while hi - lo > 1:
            m = (lo + hi)//2
            if ok31(m): hi = m
            else: lo = m
        R = hi
    J = 220*N*R*R; eta = 1/mpf(40*J); Ms = mpf(10)**134*mpf(J)**78*R*R*mpf(R*R + J)**2; W = mpf(12)/10*Th*Ms
    direct = 3*J*(3*sqrt(Th)/R)**(2*sig) <= eta**2*(1 + mpf(10)**-60)
    k0 = sqrt(nu*2**(2*sig + 1))*Ms**sig*eta; rs = mpf(J)**-16/W
    T1 = mpf(J)/80*k0**4; T2 = mpf(J)/80*2**(4*sig)*rs**-4
    checks = dict(J400=J >= 400, R2J=R*R <= J, N3=N >= 3, direct=bool(direct), MsJ81=Ms <= 4*mpf(10)**134*mpf(J)**81, jensen=mpf(220*N)/mpf('212.1') >= N, final=mpf('0.99')*(1 + N)**(2*sig) >= A**2*2**(2*sig + 1), k_is_1=1/k0 <= rs)
    return N, R, J, Ms, T1, T2, checks

print('sigma, A: N, log10 R, log10 J, log10 M_*, log10 T (first term, second term), all checks')
for sig in ('3.5', '4', '6', '20'):
    b = 648*mpf(sig)/(mpf(sig) - 3); prev = None
    for e in (0, 1, 3, 10, 40, 160):
        A = mpf(10)**e; N, R, J, Ms, T1, T2, c = params(sig, A); t = max(log10(T1), log10(T2)); sl = '' if prev is None else ' slope %.2f' % ((t - prev[1])/(e - prev[0]))
        print('sigma=%-4s A=1e%-3d N=%s R~1e%.1f J~1e%.1f M*~1e%.1f T~max(1e%.0f, 1e%.0f) %s%s' % (sig, e, mp.nstr(mpf(N), 5), log10(R), log10(J), log10(Ms), log10(T1), log10(T2), 'all true' if all(c.values()) else [k for k in c if not c[k]], sl))
        prev = (e, t)
    print('   b = 648 sigma/(sigma-3) = %s;  log10 of T A^-b for A=1: %.0f' % (mp.nstr(b, 8), params(sig, mpf(1))[4] and log10(params(sig, mpf(1))[4])))
