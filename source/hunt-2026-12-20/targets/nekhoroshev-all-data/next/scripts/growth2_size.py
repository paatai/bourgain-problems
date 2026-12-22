from mpmath import mp, mpf, log10, ceil, sqrt, power
mp.dps = 60
def case(sig, A=1, nu=1):
    sig = mpf(sig)
    N = 1
    while power(N, sig) < power(2, sig+1)*A: N += 1
    N = max(N, 3)
    Th = 1 + 220*mpf(N)
    # least integer R>=3 with 4800 J^3 9^s Th^s R^(-2s) <= 1, J = 220 N R^2
    c = 4800*power(220*N, 3)*power(9, sig)*power(Th, sig)
    R = ceil(power(c, 1/(2*sig-6)))
    R = max(R, 3)
    J = 220*N*R*R
    Mst = mpf(10)**134*power(J, 78)*R**2*(R**2+J)**2
    eta = 1/(40*J)
    k0 = sqrt(nu*power(2, 2*sig+1))*power(Mst, sig)*eta
    T = J/80*k0**4       # |mu| = delta = 1, k = 1: lower bound for the time of section 3
    return N, log10(R), log10(J), log10(Mst), log10(T)
for s in ('3.5', '4', '6', '20'):
    print(s, [mp.nstr(x, 8) for x in case(s)])
