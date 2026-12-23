#!/usr/bin/env python3
"""Audit of paper p151 version B: size of the time T in the proof of Theorem 2 for A=delta=|mu|=1, own computation.
T = J rho^-4/240 with rho = delta/(lambda k^sigma) <= rho_* = c_1 J^-16 W^-1, c_1<1.  So T >= J max(lambda^4, (J^16 W)^4)/240.
The proof leaves free: c_* in (0,1/2], J_* >= 100, R (any integer R>=3 with (6.20)), nu, k.  We minimize over ALL admissible choices:
for given R the smallest admissible c_* is given by equality in (6.20), and lambda is increasing in c_*."""
from mpmath import mp, mpf, log10, sqrt
mp.dps = 80
def N_of(sigma, A=1):
    N = 1
    while mpf(N)**sigma < mpf(2)**(sigma+1)*A: N += 1
    return N
def cmin(R, N, sigma):          # equality in 3J (3 sqrt(Theta)/R)^(2 sigma) = (c/J)^2
    J = 220*N*mpf(R)**2; Th = 1+220*N; return sqrt(3*J**3)*(3*sqrt(mpf(Th))/R)**sigma
def logT(R, c, N, sigma, nu=1):
    R = mpf(R); J = 220*N*R**2; Th = 1+J/R**2; M = mpf(10)**134*J**78*R**2*(R**2+J)**2; lam = sqrt(nu*mpf(2)**(2*sigma+1))*M**sigma*c/J; W = mpf('1.2')*Th*M
    return log10(J/240)+4*log10(lam), log10(J/240)+4*log10(J**16*W), log10(J), log10(M)
for s in ('3.5', '4', '6', '20'):
    sigma = mpf(s); N = N_of(sigma)
    lo, hi = 3, 4                # smallest R with cmin(R)<=1/2 (cmin is decreasing in R for sigma>3)
    while cmin(hi, N, sigma) > mpf(1)/2: hi *= 2
    lo = max(3, hi//2)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if cmin(mid, N, sigma) > mpf(1)/2: lo = mid
        else: hi = mid
    R0 = hi if cmin(lo, N, sigma) > mpf(1)/2 else lo
    J0 = 220*N*R0**2; assert J0 >= 100 and J0 % 2 == 0
    a, b, lj, lm = logT(R0, cmin(R0, N, sigma), N, sigma)
    # monotone in R: check on a long geometric grid
    grid = [R0+i for i in range(0, 50)]+[int(R0*mpf('1.1')**i) for i in range(1, 400)]; best = min(max(*logT(R, cmin(R, N, sigma), N, sigma)[:2]) for R in grid)
    c = mpf('0.02'); hi = R0                                   # the explicit admissible constants of b3_lemma15.py: c_*=0.02, J_*=100
    while cmin(hi, N, sigma) > c: hi *= 2
    lo = max(R0-1, hi//2)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if cmin(mid, N, sigma) > c: lo = mid
        else: hi = mid
    e = logT(hi, c, N, sigma)
    print('sigma=%-4s N=%d: smallest R: log10=%s, log10 J=%s, log10 M_*=%s; over all admissible choices log10 T >= %s (attained at the smallest R: %s);  with c_*=0.02: log10 T >= %s' % (
        s, N, mp.nstr(log10(R0), 5), mp.nstr(lj, 5), mp.nstr(lm, 7), mp.nstr(best, 8), best == max(a, b), mp.nstr(max(e[0], e[1]), 8)))
