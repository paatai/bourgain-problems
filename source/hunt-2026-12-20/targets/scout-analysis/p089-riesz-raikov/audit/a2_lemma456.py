# Audit of P089, script A2: Lemmas 4, 5, 6 and the constants.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
import mpmath as mp
rng = np.random.default_rng(7)
mp.mp.dps = 60

# ---- C_1 ---------------------------------------------------------------------------------------
C1 = mp.nsum(lambda m: mp.exp(-mp.pi * m * m), [-mp.inf, mp.inf])
print("C_1 =", mp.nstr(C1, 12), " (< 1.09:", C1 < mp.mpf("1.09"), ")  (20 C_1)^(1/2) =", mp.nstr(mp.sqrt(20 * C1), 6), " 320*C_1 =", mp.nstr(320 * C1, 6))

# ---- Lemma 4: dyadic chain, every L from 1 to 300 -----------------------------------------------
bad = 0
for L in range(1, 301):
    kap = int(np.ceil(np.log2(L + 1) - 1e-12))
    assert 2 ** kap >= L + 1 and 2 ** (kap - 1) < L + 1
    for p in range(L + 1):
        ps = [(p >> (kap - i)) << (kap - i) for i in range(kap + 1)]
        ok = ps[0] == 0 and ps[-1] == p
        for i in range(1, kap + 1):
            step = 2 ** (kap - i)
            ok &= ps[i] - ps[i - 1] in (0, step) and ps[i - 1] % (2 * step) == 0
            if ps[i] != ps[i - 1]:
                m = ps[i - 1] // step
                ok &= 0 <= m < 2 ** i and (m + 1) * step == ps[i]
        bad += not ok
print("Lemma 4: chains checked for L = 1..300, failures:", bad)

# random test of the inequality itself, in an abstract Hilbert space valued model: the tails of orthogonal
# series with b_p = ||Z_p||^2, for random L (not only powers of two), and finite probability spaces
worst = 0
for _ in range(400):
    L = int(rng.integers(1, 90))
    n = int(rng.integers(L + 1, 200))
    Q, _r = np.linalg.qr(rng.standard_normal((n, L + 1)))
    phi = Q * np.sqrt(n)                              # orthonormal for the uniform measure on n points
    c = rng.random(L + 1) ** rng.integers(1, 6)
    Z = np.cumsum((phi * c)[:, ::-1], axis=1)[:, ::-1]
    b = (Z ** 2).mean(axis=0)
    lhs = np.sqrt((np.abs(Z - Z[:, :1]).max(axis=1) ** 2).mean())
    rhs = np.ceil(np.log2(L + 1)) * np.sqrt(b[0] - b[-1])
    worst = max(worst, lhs / rhs)
print("Lemma 4: worst ratio lhs/rhs on random orthogonal tails:", round(worst, 4))

# ---- Lemma 5 -------------------------------------------------------------------------------------
viol = 0
for th in (1.001, 1.01, 1.1, 1.5, 2.0, np.pi):
    for K in (1, 1.5, 2, 7.3, 50, 1000):
        D = np.log(2 * K) / np.log(th)
        for N in (1, 2, 5, 40, 300):
            cnt = sum(max(0, N - abs(d)) for d in range(-N + 1, N) if abs(d) < D)
            viol += cnt > N * (1 + 2 * D) + 1e-9
print("Lemma 5: count of near pairs <= N(1+2log(2K)/log theta): violations", viol)
ks = np.linspace(1, 30, 200001)
print("Lemma 5: max of 2K exp(-pi K^2), K >= 1:", float((2 * ks * np.exp(-np.pi * ks ** 2)).max()))
# far pairs, real K, theta near 1: |k th^n - l th^(n+d)| >= K th^n
mn = np.inf
for _ in range(200000):
    th = 1 + rng.random() ** 3 * 2 + 1e-3
    K = 1 + 40 * rng.random()
    d = int(np.ceil(np.log(2 * K) / np.log(th)))
    n = int(rng.integers(1, 6))
    k = int(rng.integers(1, int(K) + 1)) * rng.choice([-1, 1])
    l = int(rng.integers(1, int(K) + 1)) * rng.choice([-1, 1])
    mn = min(mn, abs(k * th ** n - l * th ** (n + d)) / (K * th ** n))
print("Lemma 5: min |k th^n - l th^(n+d)|/(K th^n) over far pairs:", mn)


# full inequality (9), with the explicit constant that the proof gives
def normA2(ks, c, th, N):
    s = 0.0
    lam = th ** np.arange(1, N + 1)
    for n in range(N):
        for m in range(n, N):
            t = (np.outer(c, c) * np.exp(-np.pi * np.subtract.outer(ks * lam[n], ks * lam[m]) ** 2)).sum()
            s += t if n == m else 2 * t
    return s / N ** 2


w9 = 0
for _ in range(120):
    th = rng.choice([1.02, 1.1, 1.3, 1.7, 2.0, 3.0])
    top = int(rng.integers(2, 60))
    kk = np.arange(1, top + 1)
    c = rng.random(top) * (rng.random(top) < 0.6)
    ks = np.concatenate([-kk[::-1], kk]); cc = np.concatenate([c[::-1], c])
    if c.sum() == 0:
        continue
    N = int(rng.integers(1, 40)); K = 1 + (top - 1) * rng.random()
    cth = sum(np.exp(-np.pi * (th ** (2 * n) - 1)) for n in range(1, 4000))
    C = 2 * (2 * cth + float(C1) * (1 + 2 * np.log(2 * K) / np.log(th)))
    rhs = C / N * (cc ** 2).sum() + 2 * float(C1) * (cc[np.abs(ks) > K] ** 2).sum()
    w9 = max(w9, normA2(ks, cc, th, N) / rhs)
print("Lemma 5: worst ratio lhs/rhs of (9) with the constant of the proof:", round(w9, 4))

# ---- Lemma 6 -------------------------------------------------------------------------------------
print("Lemma 6: log K_i = 2^(2^(i-1)):", [2 ** (2 ** (i - 1)) for i in range(1, 6)])
print("         K_i^(1/2) >= K_(i-1), i = 2..9:", all(2 ** (i - 1) - 1 >= 2 ** (i - 2) for i in range(2, 10)))
lo = mp.inf; hi = mp.mpf(0); bad = 0
for _ in range(20000):
    # y = log|k|, sampled on a triple exponential scale, y > 0
    r = rng.random() * 7 - 2
    y = mp.exp(mp.exp(mp.mpf(r))) if r > -1 else mp.mpf(rng.random() * 3)
    if rng.random() < 0.3:                            # near the thresholds log K_i
        i = int(rng.integers(1, 8)); y = mp.mpf(2) ** (2 ** (i - 1)) * (1 + mp.mpf(rng.normal()) * mp.mpf(10) ** (-int(rng.integers(1, 30))))
    T = sum(1 for i in range(1, 14) if mp.mpf(2) ** (2 ** (i - 1)) < y)
    lp = lambda t: mp.log(t) if t > 1 else mp.mpf(0)
    t = lp(lp(y))                                     # log+ log+ log+ |k| with y = log|k|
    if y <= 2:
        bad += T != 0 or t != 0
    else:
        z = mp.log(mp.log(y, 2), 2)
        bad += T != int(mp.ceil(z)) or not (t <= z <= T <= 1 + (t + mp.mpf("0.37")) / mp.log(2))
    q = (1 + mp.mpf(T) * (T + 1) / 2) / (1 + t) ** 2
    lo = min(lo, q); hi = max(hi, q)
print("Lemma 6(a): failures", bad, "; ratio of the weights of || ||_dot^2 and || ||_*^2 lies in [%s, %s]" % (mp.nstr(lo, 5), mp.nstr(hi, 5)))

# (11): multiplier 2(1-S(2 pi |k|/K))
S = lambda u: np.sinc(u / np.pi)
u = np.linspace(1e-9, 4000, 8000001)
m = 2 * (1 - S(u))
print("Lemma 6(b): min of 2(1-S(u)) on u > 2 pi:", m[u > 2 * np.pi].min(), " max over all u:", m.max())
print("            sup over |k| <= K^(1/2) of 2(1-S(2pi k/K)) K/(4 pi^2):",
      max((2 * (1 - S(2 * np.pi * kk / K)) * K / (4 * np.pi ** 2)).max() for K in (1, 2, 10, 100.0, 1e4, 1e6) for kk in [np.linspace(1e-3, np.sqrt(K), 4001)]))
# direct check of the inequality for |f| on random periodic functions (grid of 2^13 points, several K)
G = 2 ** 13; wr = 0
for _ in range(300):
    kind = rng.integers(3)
    if kind == 0:
        F = np.zeros(G, complex); a = rng.integers(1, 900, size=12)
        F[a] = rng.normal(size=12) + 1j * rng.normal(size=12); f = np.fft.ifft(F) * G
    elif kind == 1:
        f = np.sign(np.sin(2 * np.pi * rng.integers(1, 300) * np.arange(G) / G + 1)) * (1 + rng.random(G) * 0.1)
    else:
        f = rng.standard_normal(G)
    p = np.abs(np.fft.fftfreq(G, 1 / G))
    fh, gh = np.abs(np.fft.fft(f) / G) ** 2, np.abs(np.fft.fft(np.abs(f)) / G) ** 2
    for K in (2, 5, 20, 100, 500, 2000):
        l = gh[p > K].sum(); r = 2.5 * fh[p > np.sqrt(K)].sum() + 25 / K * fh.sum()
        wr = max(wr, l / r)
print("Lemma 6(b): worst ratio in 'tail of |f| <= 2.5 tail of f + 25/K':", round(wr, 4))
print("Sum_i i/K_i =", float(sum(i * mp.exp(-mp.mpf(2) ** (2 ** (i - 1))) for i in range(1, 9))), "  Sum_i i N_i^(-1/2) =", float(sum(i * mp.mpf(2) ** (-(2 ** (i - 1))) for i in range(1, 12))))

# ---- Abel summation and the last statement of Theorem 1 -------------------------------------------
worst = 0
for _ in range(2000):
    n = int(rng.integers(1, 30))
    a = np.sort(rng.random(n + 2) ** rng.integers(1, 8))[::-1]
    i = np.arange(1, n + 1)
    worst = max(worst, (i ** 2 * (a[1:n + 1] - a[2:n + 2])).sum() - ((2 * i - 1) * a[1:n + 1]).sum())
print("Abel summation: max of lhs - rhs (must be <= 0):", worst)
print("log log log K_i = (i-1)log2 + loglog2 >= i/2 from i =", next(i for i in range(1, 50) if all((j - 1) * np.log(2) + np.log(np.log(2)) >= j / 2 for j in range(i, 200))))
for M in (16, 100, 1e6, 1e30, 1e300):
    J = int(np.floor(np.log2(M))) + 1
    print("Theorem 2: M = %g, J = %d, (1+ceil(log2(J+1)))/loglog M = %.3f" % (M, J, (1 + np.ceil(np.log2(J + 1))) / np.log(np.log(M))))
