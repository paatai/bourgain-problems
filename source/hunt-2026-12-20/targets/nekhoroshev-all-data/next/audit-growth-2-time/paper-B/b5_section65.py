#!/usr/bin/env python3
"""Audit of paper p151 version B, Section 6.5: all parameters N,R,J,eta,Theta,M_*,W,lambda,k,rho,T with 2500 digits, for the explicit
constants c_*=0.02, J_*=100 (b3_lemma15.py) and a small c_1; every inequality of Section 6.5, and T <= C A^gamma delta^-4."""
from mpmath import mp, mpf, log10, sqrt, ceil, floor
mp.dps = 2500
cs = mpf('0.02'); Js = 100; mu = mpf(1); C0 = mpf(10)**134
def params(sigma, A, delta, nu, c1):
    A = mpf(A); delta = mpf(delta); N = ceil((mpf(2)**(sigma+1)*A)**(1/sigma)); N = N-1 if (N-1)**sigma >= mpf(2)**(sigma+1)*A else N
    ok = N**sigma >= mpf(2)**(sigma+1)*A and (N-1)**sigma < mpf(2)**(sigma+1)*A and N >= 3
    Th = 1+220*N; cond = lambda R: 3*(220*N*R**2)*(3*sqrt(Th)/R)**(2*sigma) <= (cs/(220*N*R**2))**2 and 220*N*R**2 >= Js
    R = max(mpf(3), ceil((3*mpf(220*N)**3*(3*sqrt(Th))**(2*sigma)/cs**2)**(1/(2*sigma-6))))      # smallest R with (6.20)
    ok &= cond(R) and (R == 3 or not cond(R-1)); J = 220*N*R**2; eta = cs/J; M = C0*J**78*R**2*(R**2+J)**2; W = mpf('1.2')*Th*M
    ok &= J % 2 == 0 and R**2 <= J and Th <= J and Th == 1+J/R**2 and M <= 4*C0*J**81 and W <= mpf('4.8')*C0*J**82
    lam = sqrt(nu*mpf(2)**(2*sigma+1))*M**sigma*eta; rs = c1*J**-16/W if c1 else delta/lam/mpf(10)**50          # c1=0: artificial value, so that the case k>1 is tested
    k = ceil((delta/(lam*rs))**(1/sigma)); k = max(k, mpf(1)); k = k-1 if k > 1 and delta/(lam*(k-1)**sigma) <= rs else k
    rho = delta/(lam*k**sigma); ok &= rho <= rs and (k == 1 or rho > mpf(2)**-sigma*rs)
    # norm at time 0 from (6.6), (6.20): upper bound for ||u(0)||^2;  M_0<=1.01M_*
    up0 = nu*mpf(2)**sigma*k**(2*sigma)*rho**2*(3*J*(3*sqrt(Th)/R*M)**(2*sigma)+(mpf('1.01')*M)**(2*sigma)*eta**2); ok &= up0 <= delta**2
    # norm at time T: lower bound with S between 0.99 and 1.01 (rho eta)^2
    S = [mpf('0.99')*(rho*eta)**2, mpf('1.01')*(rho*eta)**2]; low = min(nu*k**(2*sigma)*s*M**(2*sigma)*(1+J*(rho*eta)**2/(210*R**2*s))**(2*sigma) for s in S); ok &= low >= (A*delta)**2
    T = J*rho**-4/(240*mu); return ok, N, R, J, k, T
bad = 0; print('columns: sigma, delta, nu; log10 of J/A^(2/(sigma-3)) and of T/(A^gamma delta^-4) for A=1,1e10,1e40,1e160 (must stay bounded); local slope of log T in log A; gamma')
for s in ('3.2', '3.5', '4', '6', '20'):
    sigma = mpf(s); g = 648*sigma/(sigma-3)
    for delta, nu, c1 in (('1', 1, '1e-9'), ('1e-30', 2, '1e-9'), ('1e-3', 2, '0')):
        row = []; last = None
        for A in ('1', '1e10', '1e40', '1e160'):
            ok, N, R, J, k, T = params(sigma, A, delta, nu, mpf(c1)); bad += not ok
            row.append((log10(J)-2/(sigma-3)*log10(mpf(A)), log10(T)-g*log10(mpf(A))+4*log10(mpf(delta)))); prev, last = last, (log10(mpf(A)), log10(T))
        sl = (last[1]-prev[1])/(last[0]-prev[0])
        print('  %-4s %-6s %d ' % (s, delta, nu), ' '.join('%6.2f/%9.1f' % (float(a), float(b)) for a, b in row), '  slope %9.2f  gamma %9.2f' % (float(sl), float(g)))
print('violated inequalities:', bad)
