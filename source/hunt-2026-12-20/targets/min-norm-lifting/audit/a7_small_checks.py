"""Audit, part 7: small independent checks.

(a) Section 0.4: int |1 + conj z| = 4/pi, and the quotient norm of x_1 + x_2 is exactly 5/4 (primal and dual value agree).
(b) Section 8.1: int |Q_rho| = (2/pi) log((1+rho)/(1-rho)), int |P_rho - 1| <= 2.
(c) Section 8.2: the logarithmic bumps: int max_j |w_j + h_j| against int max_j w_j, and the l^2 version of the same family.
(d) Section 8.3, last item: g_m(z) = ((1-r)/(1 - r z conj(z_m)))^2, 1-r = 10/n: sup_T sum_m |g_m| and min over the m-th arc of Re g_m.
(e) Section 2.4: the real-martingale counterexample (convex P impossible).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
print("(a) int|1+conj z| =", mp.nstr(mp.quad(lambda t: abs(1 + mp.expjpi(-2 * t)), [0, 0.5, 1]), 12), " 4/pi =", mp.nstr(4 / mp.pi, 12))
print("    primal 5/4: int|conj z (1+z/2)^2| =", mp.nstr(mp.quad(lambda t: abs(1 + mp.expjpi(2 * t) / 2) ** 2, [0, 0.5, 1]), 12))
# dual: u in the unit ball of H^infty with u(0) + u'(0) maximal: a + 1 - a^2, attained by a Moebius map; maximum 5/4 at a = 1/2
best = max((a + 1 - a * a, a) for a in [mp.mpf(k) / 1000 for k in range(1001)])
print("    dual value max_a (a + 1 - a^2) =", mp.nstr(best[0], 12), "at a =", mp.nstr(best[1], 5))
for rho in ('0.9', '0.99', '0.999'):
    rho = mp.mpf(rho)
    pts = [-mp.pi, -mp.mpf(1) / 10, -(1 - rho), 0, 1 - rho, mp.mpf(1) / 10, mp.pi]
    ker = lambda t: (1 + rho * mp.expj(t)) / (1 - rho * mp.expj(t))
    q = mp.quad(lambda t: abs(ker(t).imag), pts) / (2 * mp.pi)
    p = mp.quad(lambda t: abs(ker(t).real - 1), pts) / (2 * mp.pi)
    print("(b) rho=%s  int|Q| = %s  formula %s   int|P-1| = %s" % (mp.nstr(rho, 4), mp.nstr(q, 10), mp.nstr(2 / mp.pi * mp.log((1 + rho) / (1 - rho)), 10), mp.nstr(p, 6)))

M = 1 << 16
t = 2 * np.pi * (np.arange(M) - M // 2) / M
k = np.fft.fftfreq(M, 1.0 / M)
for n in (4, 16, 64, 256):
    W = np.minimum(1, np.maximum(np.log(1 / np.maximum(np.abs(t), 1e-300)), 0) / np.log(n))
    W = np.fft.ifftshift(W)
    F = np.fft.fft(W) / M
    # a minimises |W + h|_inf only approximately: use h = i(b + i b~ - b^) with b~ = part of W, i.e. b = -conj(W - mean)
    # (a = 0 is not bounded in general, so the choice below is only an upper bound for the true infimum)
    best = None
    for cut in (1, n, 4 * n, 16 * n, M // 4):
        for damp in (0.5, 1.0):
            G = F.copy()
            H = np.where(k > 0, -2 * damp * G * np.exp(-(k / cut) ** 2), 0)
            h = np.fft.ifft(H) * M
            shifts = [int(round(j * M / n)) for j in range(n)]
            mx = np.zeros(M)
            sq = np.zeros(M)
            base = np.abs(W + h)
            for s in shifts:
                r = np.roll(base, s)
                mx = np.maximum(mx, r)
                sq += r ** 2
            val = (mx.mean(), np.sqrt(sq).mean())
            best = val if best is None else (min(best[0], val[0]), min(best[1], val[1]))
    mxw = np.zeros(M)
    sqw = np.zeros(M)
    for s in shifts:
        r = np.roll(W, s)
        mxw = np.maximum(mxw, r)
        sqw += r ** 2
    print("(c) log bumps n=%4d: l^inf ratio int max w / int max|w+h| >= %.3f     l^2 ratio >= %.3f" % (n, mxw.mean() / best[0], np.sqrt(sqw).mean() / best[1]))

for n in (11, 16, 32, 64, 256, 1024):
    r = 1 - 10.0 / n
    K = max(4096, 64 * n)
    th = 2 * np.pi * np.arange(K) / K
    z = np.exp(1j * th)
    S = np.zeros(K)
    for m in range(n):
        S += np.abs((1 - r) / (1 - r * z * np.exp(-2j * np.pi * m / n))) ** 2
    arc = np.linspace(-np.pi / n, np.pi / n, 2001)
    re = (((1 - r) / (1 - r * np.exp(1j * arc))) ** 2).real.min()
    print("(d) n=%5d: sup sum|g_m| = %.3f   min Re g_m on its arc = %.4f   min Re g_m on T = %.4f" % (
        n, S.max(), re, (((1 - r) / (1 - r * z)) ** 2).real.min()))

for n in (10, 100, 10000):
    h = np.full(n, -1.0 / n)
    h[0] += 1
    print("(e) n=%d: |h| = %.4f  dist(h, R_+^n) = %.4f  (h = e_j - (1,..,1)/n, mean zero)" % (n, np.linalg.norm(h), np.linalg.norm(np.minimum(h, 0))))
