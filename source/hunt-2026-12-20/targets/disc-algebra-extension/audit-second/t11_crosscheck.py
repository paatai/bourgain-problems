"""AI-generated (second audit of P027). Written after the first verdict.

A. Second check of the certificate found by t10_climb.py: direct sums, no FFT, other grid.
   (1) ||w: A -> X_eps|| <= max(||p||_1, max|m_k|/eps),  p = sum_{k<=D} m_k z^{-k} + (positive frequencies up to d), m_k = multiplier.
   (2) every extension >= |sum_{0<=k<=D} g_k m_k| / (||g||_inf + eps sum_{k<0}|g_k|).
   ||p||_1 <= mean_M|p| / (1 - (pi d/M)^2/2): trapezoidal rule, |p|'' >= -|p''| (Kato), ||p''||_1 <= d^2 ||p||_1 (Bernstein).
   ||g||_inf <= max_M|g| / cos(pi d/M).
B. Comparison with the exact numbers of the first audit (AUDIT.md 9.6): log ||P_+ rho||_2 and log rank(w_n) for n = 400, 800.
   I_m exactly: I_m = (i/2)(2i)^(-m) sum_j (-1)^j C(m,j) T(m-2j), T odd, T(k) = k/nu (0<=k<=nu), (2nu-k)/nu (nu<=k<=2nu), 0 beyond.
C. Threshold in the longer version of Fix 1.
"""
from fractions import Fraction
from math import comb, log, lgamma, sqrt
import numpy as np

print("A. certificate on the circle T")
q = np.load("t10_best.npz"); p, g, eps, D, d = q["p"], q["g"], float(q["eps"]), int(q["D"]), int(q["d"])
L = len(p); idx = np.arange(-d, d + 1)
outside = np.setdiff1d(np.arange(L), idx % L)
assert np.abs(p[outside]).max() == 0 and np.abs(g[outside]).max() == 0          # degree <= d
P, Gc = p[idx % L], g[idx % L]
assert np.abs(P[idx > D]).max() == 0                                             # p^(k) = 0 for k > D
mult = np.conj(P[(idx >= 0) & (idx <= D)])                                       # m_0..m_D
Q = np.conj(P)[::-1]                                                             # coefficients of sum conj(p_k) z^{-k}, frequencies -d..d
assert np.allclose(Q[(-idx)[::-1] >= -10 ** 9][d - np.arange(D + 1)], mult)
M = 50 * d + 7; s1 = 0.0; mx = 0.0; c = 400
for a in range(0, M, c):
    x = 2 * np.pi * np.arange(a, min(a + c, M)) / M
    E = np.exp(1j * np.outer(x, idx)); s1 += np.abs(E @ Q).sum(); mx = max(mx, np.abs(E @ Gc).max())
l1 = s1 / M / (1 - (np.pi * d / M) ** 2 / 2); sup = mx / np.cos(np.pi * d / M)
up = max(l1, np.abs(mult).max() / eps)
lo = abs((Gc[(idx >= 0) & (idx <= D)] * mult).sum()) / (sup + eps * np.abs(Gc[idx < 0]).sum())
print(f"   eps={eps}, D={D}, d={d}, grid {M}: ||w|| <= {up:.5f}, every extension >= {lo:.5f}, quotient >= {lo/up:.5f}")
print(f"   (L1 norm <= {l1:.5f}, max|m_k|/eps = {np.abs(mult).max()/eps:.5f}, sup norm of g <= {sup:.5f})")

print("B. exact numbers for w_n (kernel of Lemma 6)")
lb = lambda n, k: lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)

def T(k, nu):
    s = 1 if k >= 0 else -1; k = abs(k)
    return s * (Fraction(k, nu) if k <= nu else max(Fraction(2 * nu - k, nu), Fraction(0)))

def I(m, nu):                                   # m odd: (i/2)(2i)^(-m) = (1/2) 2^(-m) i^(1-m) = (1/2) 2^(-m) (-1)^((m-1)/2)
    S = sum((-1) ** j * comb(m, j) * T(m - 2 * j, nu) for j in range(max(0, (m - 2 * nu) // 2), min(m, (m + 2 * nu) // 2 + 1) + 1))
    return Fraction((-1) ** ((m - 1) // 2), 2 ** (m + 1)) * S

def logsum(v):
    t = max(v); return t + log(sum(np.exp(np.array(v) - t)))

for n in (100, 400, 800):
    nu = 1
    while 4 ** nu < n: nu += 1
    r2, rk = [], []
    for m in range(3, n + 1, 2):
        Im = I(m, nu)
        if m <= nu: assert Im == 0
        if Im == 0: continue
        cnt = lb(n, m) + lb(m, (m - 1) // 2) + log((m - 1) / (2 * m)); rk.append(cnt)
        a = abs(Im); r2.append(cnt + 2 * ((1 - m) * log(2) + log(a.numerator) - log(a.denominator)))
    assert I(1, nu) == Fraction(1, 2 * nu)
    print(f"   n={n}: nu={nu}, log ||P_+ rho||_2 = {0.5*logsum(r2):.4f}, log rank(w_n) = {logsum(rk):.3f}")

print("C. longer version of Fix 1: first n with (2 n^(1/3) - 4)/(42 (1+log n)^(1/2)) > 1")
f = lambda n: (2 * n ** (1 / 3) - 4) / (42 * sqrt(1 + log(n)))
lo_, hi_ = 1000, 10 ** 7
while hi_ - lo_ > 1:
    mid = (lo_ + hi_) // 2
    if f(mid) > 1: hi_ = mid
    else: lo_ = mid
print(f"   n = {hi_}: f(n-1) = {f(hi_-1):.8f}, f(n) = {f(hi_):.8f}, log(n 4^(n+1)) = {log(hi_)+(hi_+1)*log(4):.1f}")
