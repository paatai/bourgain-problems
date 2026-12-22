"""Checks for NOTE-RECURSION.md. f=log cosh, a_i in (0,1/2], recursion (R): s_i-f(a_i s_i)=s_{i-1}.
(1) log(1+tanh^2 x)>=min(1,x^2)/4 and log(1+tanh^2 x)-2aD tanh(2x)>=0 for x=aY, Y>=4, 0<=D<=1/4, 0<a<=1/2.
(2) s_i=2Y_i+sum log(1+tanh^2(a_k Y_k)):  log cosh(2 a_i Y_i)=s_i-s_{i-1};  rho_{i-1}/A_i<=exp(-2^{-i-1})rho_i.
(3) s_0-log2*sum_{k<i}R_k <= R_i s_i <= s_0."""
from mpmath import mp, mpf, log, cosh, tanh, exp, findroot
import numpy as np, random
mp.dps = 60; random.seed(7)
x = np.concatenate([np.linspace(1e-6, 3, 400001), np.linspace(3, 60, 1000)]); l = np.log1p(np.tanh(x)**2)
print('(1) min log(1+tanh^2)/min(1,x^2) =', (l/np.minimum(1, x*x)).min())
r = np.random.default_rng(1); a = .5*r.random(10**7)**2; Y = 4*np.exp(6*r.random(10**7)**2); X = a*Y; D = .25
print('    min [log(1+tanh^2 x)-2aD tanh 2x]/min(1,x^2) =', ((np.log1p(np.tanh(X)**2)-2*a*D*np.tanh(2*X))/np.minimum(1, X*X)).min())
f = lambda t: log(cosh(t))
def solve(a, s):
    z = s*(1+a)
    for _ in range(12): z -= (z-f(a*z)-s)/(1-a*tanh(a*z))
    return z
seqs = {'min(.5,1.5/i)': lambda i: min(mpf(1)/2, mpf(3)/(2*i)), '2/(i+3)': lambda i: mpf(2)/(i+3), 'i^-1/2/2': lambda i: 1/(2*mp.sqrt(i)), 'random<=1/2': lambda i: mpf(random.random())/2+mpf(10)**-9, '1/(i+1)': lambda i: mpf(1)/(i+1)}
for name, e in seqs.items():
    n = 120 if 'random' in name or '1/2/2' in name else 400; A = [None]+[e(i) for i in range(1, n+1)]; R = [mpf(1)]
    for i in range(1, n+1): R.append(R[-1]*(1-A[i]))
    s0 = log(2)*sum(R)+1; Y = s0; lam = mpf(0); S = 2*Y; worst = wr = mpf(0); lo = up = True; sumR = mpf(0); r0 = -S
    for i in range(1, n+1):
        sumR += R[i-1]; Yn = solve(A[i], Y); u = A[i]*Yn; lam += log(1+tanh(u)**2); Sn = 2*Yn+lam
        worst = max(worst, abs(f(2*u)-(Sn-S))); k = 1-mpf(2)**(-i-1)/(2*u) if 2*u > mpf(2)**(-i-1) else mpf(1)/2
        rn = -Sn+1-mpf(2)**-i; wr = max(wr, (r0-f(k*2*u))-(rn-mpf(2)**(-i-1))); r0 = rn; S = Sn; Y = Yn
        lo &= R[i]*Y >= s0-log(2)*sumR; up &= R[i]*Y <= s0*(1+mpf(10)**-40)
    print(f'(2,3) {name:14s} n={n}: identity error {mp.nstr(worst,3)}, max[log(rho_i-1/A_i)-log rho_i+2^-i-1] {mp.nstr(wr,3)} (<=0), lower bound {lo}, upper bound {up}, Y_n={mp.nstr(Y,5)}, lambda_n={mp.nstr(lam,5)}, R_n*Y_n={mp.nstr(R[n]*Y,4)}')
