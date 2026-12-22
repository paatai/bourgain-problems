# AI-generated (second audit of P027). Consistency with Bourgain, Acta Math. 152 (1984), Theorem 2.5 (p = 2):
#   T in Pi_2(A,Y) has an extension with ||T~|| <= C ||T|| log( pi_2(T)/||T|| ).
# For w_n f = (rho*f)(s): averaging the Pietsch measure over rotations gives
#   R <= pi_2(w_n) <= R + 2,  R = ||P_+ rho||_2  (first norm of X_n; the second norm of X_n contributes at most 2).
# So Proposition 5 and Theorem 2.5 together FORCE   sqrt(n) kappa <= C (1 + log R)   for every admissible rho.
# Direct proof of the forced inequality (independent of both theorems): ||P_+ rho||_{1,infty} <= C||rho||_1 and ||P_+ rho||_2 = R give
#   ||P_+ rho||_1 <= C(1+log R), hence ||P_- rho||_1 <= C'(1+log R), and Paley gives (sum_j |rho^(-4^j)|^2)^(1/2) <= 2C'(1+log R).
# Here: exact values of R for the three kernels of the paper, by the formula for the coefficients (log-scale, large n possible).
import numpy as np
from math import lgamma, log, sqrt, pi, exp
lb = lambda n, k: lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)

def logsum(v):
    m = max(v); return m + log(sum(exp(t - m) for t in v))

def Ip(nu, pmax):
    M = 4 * (pmax + 2 * nu) + 16; y = 2 * pi * np.arange(M) / M
    F = np.ones(M)
    for k in range(1, nu): F += 2 * (1 - k / nu) * np.cos(k * y)
    w = np.sin(nu * y) * F / M; s = np.sin(y); out = []; q = np.ones(M)
    for p in range(pmax + 1):
        out.append(float(np.sum(w * q))); q = q * s
    return out

print("kernel of Lemma 6:   n   nu   sqrt(n)*kappa   log R      sqrt(n)*kappa/(1+log R)")
for n in (1, 2, 4, 8, 16, 64, 256, 1024, 4096):
    nu = 1
    while 2.0 ** (-nu) > n ** -0.5 + 1e-15: nu += 1
    I = Ip(nu, min(n, 1500))
    v = []
    for m in range(1, min(n, 1500) + 1, 2):         # sigma(eps) = -1 forces |eps| odd
        if abs(I[m]) < 1e-13: continue
        # number of eps with |eps|=m, sigma=-1: C(n,m) C(m,(m-1)/2); half of the l2 mass sits at k>0 or k<0 (top sign), m=1 only at k<0
        half = 0.0 if m == 1 else (m - 1) / 2 / m   # share of eps with positive top sign = share with k(eps) > 0
        if half == 0: continue
        v.append(lb(n, m) + lb(m, (m - 1) // 2) + log(half) + 2 * ((1 - m) * log(2) + log(abs(I[m]))))
    logR = 0.5 * logsum(v) if v else float("-inf")
    k = sqrt(n) / (2 * nu)
    print(f"                 {n:6d}  {nu:2d}   {k:9.3f}    {logR:9.3f}   {k/(1+max(logR,0)):.4f}")

print("one amplitude a = n^(-1/6), average over zeta (Remark 7(2)): sqrt(n)*a, log R, ratio to 1+log R")
for n in (4, 16, 64, 256, 1024, 4096, 16384):
    a = n ** (-1 / 6); v = []
    for m in range(3, min(n, 3000) + 1, 2):
        v.append(lb(n, m) + lb(m, (m - 1) // 2) + log((m - 1) / 2 / m) + 2 * (log(2) + m * log(a / 2)))
    logR = 0.5 * logsum(v); k = sqrt(n) * a
    print(f"                 {n:6d}       {k:9.3f}    {logR:9.3f}   {k/(1+max(logR,0)):.4f}")

# two products, a = n^(-1/4): for eps != 0 the coefficient is (a/2)^m (1 - i prod(-i eps_j)), m = |eps|. m even: modulus sqrt(2)(a/2)^m.
# m odd: 0 or 2(a/2)^m, each for half of the eps. m = 1: 0 at 4^j, a at -4^j. Hence, exactly, R^2 = (1+a^2/2)^n - 1 - n a^2/2
# (compared with a direct enumeration of all eps for n = 2, 4, 6, 8: equal up to rounding).
print("two products, a = n^(-1/4) (Remark 7(2)): sqrt(n)*a, log R (exact), ratio to 1+log R")
for n in (16, 256, 4096, 65536):
    a = n ** -0.25; e = n * log(1 + a * a / 2)
    logR = 0.5 * (e + log(1 - (1 + n * a * a / 2) * exp(-e))); k = sqrt(n) * a
    print(f"                 {n:6d}       {k:9.3f}    {logR:9.3f}   {k/(1+max(logR,0)):.4f}")
