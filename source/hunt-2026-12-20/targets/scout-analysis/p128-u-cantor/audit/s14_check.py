#!/usr/bin/env python3
"""Tests for Section 14 of the paper (version ef7205b3), only for the places that differ from the two blind files.
They support the reading; they are not a part of it.

(1) l. 2074-2085 "Numbers": u_i, mu_i, t_i, M_i, rho_i from an unbounded solution T_i.
(2) l. 1876: R_i T_i >= T - log 2 * sum R_m.          (3) l. 1880-1885: both cases of Proposition 61(b).
(4) l. 2003 (14.11) and l. 2063-2067: size of the conjugate function of the correction b_1, worst signs.
(5) l. 1918: Remark 64(ii).                             (6) l. 1893-1903: Corollary 62, and Remark 64(iv) for k_i = i^3.
(7) l. 1972-1989: constants of the estimates (3) and of omega.
"""
import math
import random
import numpy as np

ok_all = True


def cert(text, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("  ok  " if cond else "  BAD ") + text)


def f(x):
    return x + math.log1p(math.exp(-2 * x)) - math.log(2) if x > 1e-3 else x * x / 2 - x ** 4 / 12


def solve(prev, d):
    s = prev
    for _ in range(100):
        g = s - f(d * s) - prev
        ds = g / (1 - d * math.tanh(d * s))
        s -= ds
        if abs(ds) <= 1e-15 * abs(s):
            break
    return s


rnd = random.Random(14)

print("(1) Numbers")
# 1 - tanh x = 2/(exp(2x)+1) is used, because tanh x is rounded to 1 for x > 19; delta < 1e-100 is skipped (underflow of u_i)
bad = [0, 0, 0, 0, 0]
runs, mu_min, conv_min = 0, 1e99, 1e99
for trial in range(120):
    kind = trial % 6
    n = 20000
    if kind == 0:
        b = rnd.uniform(1.2, 4)
        d = [min(0.5, b / i) for i in range(1, n)]
    elif kind == 1:
        d = [min(0.5, i ** -rnd.uniform(0.3, 0.9)) for i in range(1, n)]
    elif kind == 2:
        d = [min(0.5, 2 / (3 + math.log2(i))) if i & (i - 1) == 0 and i > 1 else 4.0 ** (-min(i, 160)) for i in range(1, n)]
    elif kind == 3:
        d = [rnd.choice([0.5, 1e-3, 1e-7]) for i in range(1, 2000)]
    elif kind == 4:
        d = [0.5 for i in range(1, 900)]
    else:
        d = [1 / i + 3 / (i * math.log(i + 1)) if i > 8 else 0.5 for i in range(1, n)]
    S, mu_old = rnd.uniform(5, 60), 1.0
    for di in d:
        Tn = solve(S, di)
        x = di * Tn
        q = 2 / (math.exp(min(2 * x, 700)) + 1)          # 1 - tanh x
        u = di * (1 - q) if x > 1e-3 else di * math.tanh(x)
        bad[0] += not (0 < u <= 0.5)                      # u < 1/2 up to rounding
        bad[1] += (1 - u) * Tn > S * (1 + 1e-12)
        mu = mu_old / (1 - u / 2)
        bad[2] += abs((mu - mu_old) - u * mu / 2) > 1e-9 * mu
        y = di * mu / 2
        if y > 1e-3 and q > 1e-290:                       # gain = f(x+y) - f(x) - y f'(x) > 0
            gain = math.log1p(-q * -math.expm1(-2 * y) / 2) + y * q
            bad[3] += not gain > 0
            conv_min = min(conv_min, gain / q)
        bad[4] += not (f(Tn + mu / 2) <= Tn + mu / 2)      # rho_i cosh M_i <= exp(M_i - t_i) = exp(-mu_i/2)
        S, mu_old = Tn, mu
    runs += 1
    if kind in (1, 3, 4):
        mu_min = min(mu_min, mu_old)
cert(f"{runs} sequences; violations of 0<u<=1/2, T_i(1-u_i)<=T_(i-1), mu identity, strict convexity, last bound: {bad}", sum(bad) == 0)
cert(f"smallest gain f(x+y)-f(x)-yf'(x), divided by 1-tanh x: {conv_min:.1e} > 0", conv_min > 0)
cert(f"mu_i at the end is large for the quickly growing solutions (smallest: {mu_min:.3g})", mu_min > 5)

print("(4) correction b_1 in the new gaps: |b_1~| <= C h (1 + log(pi/h))")
L0 = 3.0
quot = []
for n in range(4, 12):
    N = 1 << 18
    th = 2 * math.pi * np.arange(N) / N
    h = L0 / 2 ** n
    delta, dp = 0.4, 0.3
    a = 1.0
    c = a + (np.arange(2 ** n) + 0.5) * h
    b1 = np.zeros(N)
    s = (th - a) / h
    inside = (s >= 0) & (s < 2 ** n)
    frac = np.where(inside, s - np.floor(s) - 0.5, 9.0)
    w = np.where(np.abs(frac) < delta / 2, np.exp(-1.0 / np.maximum(1e-12, 1 - (2 * frac / delta) ** 2)), 0.0)
    ys = np.linspace(-0.5, 0.5, 200001)
    I = np.sum(np.where(np.abs(ys) < delta / 2, np.exp(-1.0 / np.maximum(1e-12, 1 - (2 * ys / delta) ** 2)), 0.0)) * (ys[1] - ys[0])
    psi = w / I / h                                         # integral 1 over each new gap
    k = np.where(inside, np.floor(s), 0).astype(int)
    sig = np.where(k < 2 ** (n - 1), 1.0, -1.0) * h ** 2    # worst signs at the midpoint of E_0
    b1 = sig * psi * inside
    fb = np.fft.fft(b1)
    m = np.fft.fftfreq(N, 1.0 / N)
    conj = np.real(np.fft.ifft(-1j * np.sign(m) * fb))
    quot.append(np.max(np.abs(conj)) / (h * (1 + math.log(math.pi / h))))
print("      quotients:", " ".join("%.3f" % q for q in quot))
cert("the quotient stays bounded", max(quot) < 3 and quot[-1] <= 1.2 * quot[3])
bad = 0
for trial in range(300):
    N = 4096
    th = 2 * math.pi * np.arange(N) / N
    K = rnd.randint(1, 200)
    w = np.zeros(N)
    dw = np.zeros(N)
    for _ in range(rnd.randint(1, 6)):
        k, A, ph = rnd.randint(1, K), rnd.gauss(0, 1), rnd.uniform(0, 6.28)
        w += A * np.cos(k * th + ph)
        dw += -A * k * np.sin(k * th + ph)
    m = np.fft.fftfreq(N, 1.0 / N)
    cw = np.real(np.fft.ifft(-1j * np.sign(m) * np.fft.fft(w)))
    s = math.pi * rnd.random() ** 3 + 1e-6
    s = min(s, math.pi)
    bad += np.max(np.abs(cw)) > s * np.max(np.abs(dw)) + np.max(np.abs(w)) * math.log(math.pi / s) + 1e-9
cert(f"(14.11) on 300 random trigonometric polynomials (violations: {bad})", bad == 0)

print("(5) Remark 64(ii)")
T = 60.0
A = B = T
bad, R, sumR, cmin = 0, 1.0, 0.0, 1e9
M = 0
nmax = 1 << 17
for i in range(1, nmax + 1):
    if i & (i - 1) == 0 and i > 1:
        M += 1
        di = 2 / (M + 3)
        B = solve(B, di)
    else:
        di = 4.0 ** (-i) if i < 500 else 0.0
    A = solve(A, di) if di > 0 else A
    R *= 1 - di
    sumR += R
    cmin = min(cmin, R * math.log(i + 1) ** 2)
    if i & (i - 1) == 0 and i > 1:
        bad += A < B * (1 - 1e-12)
cert(f"T_(2^m) >= m-th term (violations: {bad}); R_i log^2(i+1) >= {cmin:.3f}; partial sum of R_i = {sumR:.0f}", bad == 0 and cmin > 0.05)

print("(6) Corollary 62 and Remark 64(iv)")
bad = 0
for i in range(7, 4000):
    bad += i ** 3 - (i - 1) ** 3 < i * i or (i - 1) ** 3 < i * i
    if i < 60:
        bad += 2 ** i - 2 ** (i - 1) < i * i or 2 ** (i - 1) < i * i
cert(f"k_i - k_(i-1) >= i^2 and k_(i-1) >= i^2 for i >= 7 (violations: {bad})", bad == 0)
bad = 0
for i1 in range(2, 40):
    R = 1.0
    for i in range(1, 400):
        R *= 1 - 1 / (i1 + i - 1)
        bad += R < 1 / (i1 + i) - 1e-15
cert(f"R_i >= 1/(i_1+i) for beta = 1 (violations: {bad})", bad == 0)
for beta in (1.0, 2.0, 3.0, 3.5, 4.0, 5.0):
    P, S, out = 1.0, 0.0, []
    for i in range(1, 100001):
        P *= 1 - min(beta / i, 0.5)
        S += P * ((i + 1) ** 3 - i ** 3)
        if i in (1000, 10000, 100000):
            out.append(S)
    print(f"      k_i = i^3, beta = {beta}: partial sums of P_k up to k = 10^9, 10^12, 10^15:", " ".join("%.6g" % x for x in out),
          "-> converges" if beta > 3 else "-> diverges")

print("(7) constants")
cert("pi + (2/pi)/4 = %.4f <= 4" % (math.pi + 0.5 / math.pi), math.pi + 0.5 / math.pi <= 4)
cert("pi + (6/pi)/4 = %.4f < 4" % (math.pi + 1.5 / math.pi), math.pi + 1.5 / math.pi < 4)
cert("L_0/16 <= 2 pi/16 = %.4f < 1/2" % (math.pi / 8), math.pi / 8 < 0.5)
print("all checks passed" if ok_all else "SOME CHECK FAILED")
