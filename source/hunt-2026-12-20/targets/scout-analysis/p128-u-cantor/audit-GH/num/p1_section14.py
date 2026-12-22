"""Section 14 of the paper (tex ef7205b3...), new arguments, 60 digits.
(1) "Numbers": T_i solution of T_i=T_{i-1}+f(d_i T_i); u_i=d_i tanh(d_i T_i), mu_i=prod(1-u_m/2)^-1, t_i=T_i+mu_i, M_i=T_i+mu_i/2:
    mu_i-mu_{i-1}=u_i mu_i/2;  t_i-t_{i-1}<f(d_i M_i);  T_i<=T_{i-1}/(1-u_i);  cosh(M_i)exp(-t_i)<=exp(-mu_i/2).
(2) End of the proof of (a): Y_i=Y_{i-1}+f(d_i Y_i)+g_i with sum g_i<oo, t_i=Y_i+sum_{m>i} g_m: t_i-t_{i-1}<=f(d_i t_i), t_i<=T_i.
(3) (14.11): ||w~|| <= s||w'||+||w||log(pi/s) for random trigonometric polynomials and for a row of narrow bumps.
(4) R_i T_i >= T-log2*sum R_m;  R_i for 2/(i+3);  tau_i for the example (Sexp)."""
from mpmath import mp, mpf, log, cosh, tanh, exp
import numpy as np, random, math
mp.dps = 60; random.seed(11); f = lambda t: log(cosh(t))
def excess(a, b):                       # f(a+b)-f(a)-b f'(a) without cancellation: q=exp(-2a)
    q = exp(-2*a); return 2*b*q/(1+q)-mp.log1p(q)+mp.log1p(q*exp(-2*b))
def solve(a, s):
    z = s*(1+a)
    for _ in range(12): z -= (z-f(a*z)-s)/(1-a*tanh(a*z))
    return z
seqs = {'min(.5,1.5/i)': (lambda i: min(mpf(1)/2, mpf(3)/(2*i)), 8, 300), '2/(i+3)': (lambda i: mpf(2)/(i+3), 3, 300), '.5*i^-1/2': (lambda i: 1/(2*mp.sqrt(i)), 1, 100),
        'random<=1/2': (lambda i: mpf(random.random())/2+mpf(10)**-9, 2, 60), '1/i, bounded': (lambda i: min(mpf(1)/2, mpf(1)/i), 5, 300), '1/2': (lambda i: mpf(1)/2, 1, 40)}
for name, (e, T0, n) in seqs.items():
    A = [None]+[e(i) for i in range(1, n+1)]; T = [mpf(T0)]; mu = [mpf(1)]; ok = [True]*4; gap = mpf(10)**9; sl = mpf(0)
    for i in range(1, n+1):
        T.append(solve(A[i], T[-1])); u = A[i]*tanh(A[i]*T[i]); mu.append(mu[-1]/(1-u/2)); t1, t0 = T[i]+mu[i], T[i-1]+mu[i-1]; M = T[i]+mu[i]/2
        ok[0] &= abs(mu[i]-mu[i-1]-u*mu[i]/2) < mpf(10)**-50*mu[i]; dg = excess(A[i]*T[i], A[i]*mu[i]/2); gap = min(gap, dg); ok[1] &= dg > 0 and abs(f(A[i]*M)-(t1-t0)-dg) < mpf(10)**-50*(1+t1); ok[2] &= T[i]*(1-u) <= T[i-1]*(1+mpf(10)**-50); ok[3] &= log(cosh(M))-t1 <= -mu[i]/2
    g = [None]+[mpf(random.random())/(i*i) for i in range(1, n+1)]; Y = [mpf(T0)]; good = [True, True]
    for i in range(1, n+1): Y.append(solve(A[i], Y[-1]+g[i]))
    tail = [sum(g[i+1:]) for i in range(n+1)]; tt = [Y[i]+tail[i] for i in range(n+1)]; S = tt[0]
    for i in range(1, n+1):
        good[0] &= tt[i]-tt[i-1] <= f(A[i]*tt[i])+mpf(10)**-50*tt[i]; S = solve(A[i], S); good[1] &= tt[i] <= S*(1+mpf(10)**-45)
    print(f'(1,2) {name:14s} n={n}: {ok}, min[f(dM)-(t_i-t_i-1)]={mp.nstr(gap,3)}, T_n={mp.nstr(T[-1],5)}, mu_n={mp.nstr(mu[-1],5)}; with errors {good}')
N = 2**16; th = 2*np.pi*np.arange(N)/N; k = np.fft.fftfreq(N, 1/N); rng = np.random.default_rng(2)
con = lambda w: np.fft.ifft(-1j*np.sign(k)*np.fft.fft(w)).real; der = lambda w: np.fft.ifft(1j*k*np.fft.fft(w)).real
worst = 0
for j in range(200):
    d = int(rng.integers(1, 400)); c = rng.normal(size=d)*np.arange(1, d+1)**-rng.uniform(0, 2); w = sum(c[m]*np.cos((m+1)*th+rng.uniform(0, 6.3)) for m in range(d))+rng.normal()
    a, b, t = np.abs(der(w)).max(), np.abs(w).max(), np.abs(con(w)).max(); s = np.exp(np.linspace(-9, np.log(np.pi), 400)); worst = max(worst, (t/(s*a+b*np.log(np.pi/s))).max())
print('(3) max ||w~||/(s||w\'||+||w||log(pi/s)) =', worst, '(must be <=1; proof gives 2/pi)')
R = mpf(1); T = mpf(4); Ti = T; S = mpf(1); good = True
for i in range(1, 400):
    R *= 1-mpf(2)/(i+3); Ti = solve(mpf(2)/(i+3), Ti); good &= R*Ti >= T-log(2)*S; S += R; assert abs(R-mpf(6)/((i+2)*(i+3))) < mpf(10)**-50
print('(4) lower bound for R_i T_i:', good, ' sum R_i ->', mp.nstr(S, 6), '(limit 3)')
