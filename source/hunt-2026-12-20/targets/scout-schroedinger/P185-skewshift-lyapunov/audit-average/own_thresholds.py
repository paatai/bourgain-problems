# thresholds hidden in "small lambda" in Theorem C (only the explicit powers, all constants set to 1)
from mpmath import mp, mpf, log, exp, findroot, sqrt, asinh
mp.dps=30
def lam(L): return exp(-L)
# largest lambda with lambda^2 Lambda^15 <= 4 (longest possible window) on the branch Lambda>7.5
f=lambda L: 15*log(L)-2*L-log(4)
L1=findroot(f,22.7); print('lambda^2 Lambda^15 = 4      : Lambda=%s lambda=%s'%(mp.nstr(L1,8),mp.nstr(lam(L1),4)))
f=lambda L: 15*log(L)-2*L-log(mpf('0.1'))
L2=findroot(f,26); print('lambda^2 Lambda^15 = 0.1    : Lambda=%s lambda=%s'%(mp.nstr(L2,8),mp.nstr(lam(L2),4)))
f=lambda L: 13*log(L)-2*L
L3=findroot(f,20); print('t = lambda^2 Lambda^13 = 1  : Lambda=%s lambda=%s'%(mp.nstr(L3,8),mp.nstr(lam(L3),4)))
f=lambda L: 13.5*log(L)-L/2
L4=findroot(f,132); print('sqrt(lambda) t = lambda^2 Lambda^(-1/2): Lambda=%s lambda=%s'%(mp.nstr(L4,8),mp.nstr(lam(L4),4)))
print('max over lambda of sqrt(lambda) t/(lambda^2 Lambda^(-1/2)) = (27/e)^13.5 = %s at Lambda=27'%mp.nstr((27/exp(1))**mpf('13.5'),4))
f=lambda L: 4*log(L)-2*L
print('lambda^2 Lambda^4 at lambda=.1,.01,.001:',[mp.nstr(exp(-2*l)*l**4,4) for l in [log(10),log(100),log(1000)]])
print('rate Lambda^(-1/2) at lambda=1e-10, 1e-57: %s %s'%(mp.nstr(1/sqrt(log(mpf(10)**10)),4),mp.nstr(1/sqrt(log(mpf(10)**57)),4)))
print('arsinh(1/2)=%s, exp(-0.96)=%s, max rho-function=%s'%(mp.nstr(asinh(mpf(1)/2),8),mp.nstr(exp(-mpf('0.96')),8),mp.nstr((mpf(1)/3)**mpf('1.5')+(mpf(2)/3)**mpf('1.5'),8)))
