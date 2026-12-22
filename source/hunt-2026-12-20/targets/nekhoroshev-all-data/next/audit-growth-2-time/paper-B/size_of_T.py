# lower bound for the time T in the proof of Theorem 2 (A = delta = |mu| = 1, nu = 1), for the largest admissible c_* = 1/2 and for smaller ones
from mpmath import mp, mpf, log10, sqrt, ceil
mp.dps = 60
def T(sigma, cs, A=1, nu=1):
    sigma = mpf(sigma); cs = mpf(cs)
    N = 1
    while mpf(N)**sigma < 2**(sigma+1)*A: N += 1
    Theta = 1 + 220*N
    ok = lambda R: 3*(220*N*R**2)*(3*sqrt(mpf(Theta))/R)**(2*sigma) <= (cs/(220*N*R**2))**2 and 220*N*R**2 >= 100
    hi = mpf(3)
    while not ok(hi): hi *= 2
    lo = max(mpf(3), hi/2)
    if ok(lo): R = lo
    else:
        while hi - lo > 1:
            mid = mp.floor((lo+hi)/2)
            if ok(mid): hi = mid
            else: lo = mid
        R = hi
    J = 220*N*R**2; eta = cs/J
    M = mpf(10)**134 * J**78 * R**2 * (R**2+J)**2
    lam = sqrt(nu*2**(2*sigma+1)) * M**sigma * eta
    t = J*lam**4/240
    W = mpf('1.2')*Theta*M
    t2 = J*(J**16*W)**4/240          # T is also at least this, since rho <= c_1 J^{-16} W^{-1} and c_1 < 1
    return N, R, J, log10(M), log10(max(t, t2))
for s in ('3.5', '4', '6', '20', '100'):
    for cs in ('0.5', '0.1', '0.025', '0.001'):
        N, R, J, lM, lT = T(s, cs)
        print(f'sigma={s} c_*={cs}: N={N}, log10 R={mp.nstr(log10(R),4)}, log10 J={mp.nstr(log10(J),4)}, log10 M_*={mp.nstr(lM,6)}, log10 T >= {mp.nstr(lT,7)}')
