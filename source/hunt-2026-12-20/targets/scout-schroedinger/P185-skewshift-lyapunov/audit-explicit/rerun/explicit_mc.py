"""Auditor A: random tests of the statements of the section "A direct proof of Lemma 3 and explicit constants".
 (1) formula (7.2); (2) Lemma 3'(a),(b) with tau given by the rule of the proof; (3) inequality (7.3) pointwise and the lower bound of m(tau);
 (4) the growth formula of Lemma 4' for products of the matrices T_K (random real phases), and the upper bound (7.6)."""
import math, cmath, random, time
import numpy as np
rng = random.Random(4); t0 = time.time(); TP = 2 * math.pi
def f1(sp, ph0, k1, z): ze = sp * np.cos(z + ph0); return np.exp(1j * ze) + k1 * np.exp(2j * z - 1j * ze)
def parts(sp, ph0, k1, G, tau):
    w = G + ph0; io = -math.log(abs(k1)); D = 2 * sp * math.sinh(tau) * np.sin(w) + 2 * tau + io; th = 2 * sp * math.cosh(tau) * np.cos(w) - 2 * w + 2 * ph0 - cmath.phase(k1); return D, th, io
def rule(sp, ph0, k1, ta, tb):
    """smallest tau in [ta,tb] with 2 s' cosh tau = P* mod 2 pi"""
    P = 0.0 if math.cos(2 * ph0 - cmath.phase(k1)) >= 0 else math.pi; a = 2 * sp * math.cosh(ta); n = math.ceil((a - P) / TP - 1e-13); v = P + TP * n; t = math.acosh(max(1.0, v / (2 * sp))); return t if t <= tb + 1e-12 else None
# (1)
e = 0
for _ in range(300):
    sp = rng.uniform(1, 60); ph0 = rng.uniform(0, TP); k1 = rng.uniform(.3, 1) * cmath.exp(1j * rng.uniform(0, TP)); tau = rng.uniform(0, .5); G = np.array([rng.uniform(0, TP) for _ in range(20)]); D, th, io = parts(sp, ph0, k1, G, tau)
    L = np.abs(f1(sp, ph0, k1, G + 1j * tau))**2; Rr = np.exp(-2 * tau - io) * (2 * np.cosh(D) + 2 * np.cos(th)); e = max(e, np.max(np.abs(L - Rr) / (np.exp(-2 * tau - io) * 2 * np.cosh(D))))
print("(1) formula (7.2), 6000 points: largest relative error %.1e" % e)
# (2), (3)
print("(2),(3)   s' range | cases | (a) min |f_1| on the line [needed .6] | (b) min |f_1| [needed .5] | (b) min of (1/2)log(..)-|D|/2+(5/4)e^{-|D|} [needed >= 0] | (b) min of m - (2/pi)B + tau + .50125/B [needed >= 0] | largest m - ((2/pi)B - tau)")
for lo, hi in ((33, 34), (34, 40), (40, 60), (60, 120), (120, 400), (400, 3000)):
    A_ = B_ = 9e9; H = M = 9e9; MX = -9e9; N = 1200 if hi <= 400 else 300; none = 0
    for _ in range(N):
        sp = rng.uniform(lo, hi); ph0 = rng.uniform(0, TP); io = 10**rng.uniform(-14, -6); k1 = math.exp(-io) * cmath.exp(1j * rng.uniform(0, TP)); n = int(60 * sp) + 4000; G = np.arange(n) * TP / n + rng.random() * TP / n
        t = rule(sp, ph0, k1, .25, .5)
        if t is None: none += 1
        else:
            D, th, io_ = parts(sp, ph0, k1, G, t); A_ = min(A_, math.exp(-t - io_ / 2) * math.sqrt(np.min(2 * np.cosh(np.minimum(np.abs(D), 50)) + 2 * np.cos(th))))
        t = rule(sp, ph0, k1, sp**-.5, 2.7 * sp**-.5)
        if t is None: none += 1
        else:
            D, th, io_ = parts(sp, ph0, k1, G, t); aD = np.abs(D); Q = aD / 2 + .5 * np.log1p(np.exp(-2 * aD) + 2 * np.exp(-aD) * np.cos(th)); B_ = min(B_, math.exp(-t - io_ / 2 + np.min(Q)))
            H = min(H, np.min(Q - aD / 2 + 1.25 * np.exp(-aD))); m = -t - io_ / 2 + np.mean(Q); B = sp * math.sinh(t); M = min(M, m - (2 / math.pi * B - t - .50125 / B)); MX = max(MX, m - (2 / math.pi * B - t))
    print("  [%4d,%4d] | %4d | %.4f | %.4f | %+.4f | %+.4f | %+.4f   (no tau: %d)" % (lo, hi, N, A_, B_, H, M, MX, none))
# (4)
print("(4) products of 400 matrices T_K at the height of Lemma 3'(b): (1/N) log|product| against (1/N) sum(2log|a| + log|f_1(z_K)| + log|p_K|), and the mean formula 2log|a| + m(tau) + 2tau - iota, and the upper bound (7.6)")
for s in (5., 8., 12., 35., 36.5):
    for rep in range(3):
        a = math.exp(s * s / 8); b = math.sqrt(a * a - 1); r = lambda: cmath.exp(1j * rng.uniform(0, TP)); a1, a3, b1, b3 = a * r(), a * r(), b * r(), b * r(); a2, a4, b2, b4 = a1.conjugate(), a3.conjugate(), b1.conjugate(), b3.conjugate(); ph0 = math.pi / 4; chi = rng.uniform(0, TP); k1 = b2 * b3 / (a1 * a3) * cmath.exp(1j * chi); io = -math.log(abs(k1)); sp = s
        t = rule(sp, ph0, k1, sp**-.5, 2.7 * sp**-.5)
        n = 8000; G = np.arange(n) * TP / n; m = np.mean(np.log(np.abs(f1(sp, ph0, k1, G + 1j * t)))); N = 400; v = np.array([1.0 + 0j, .3]); lg = 0; pred = 0; zm = None
        for K in range(N):
            z = rng.uniform(0, TP) + 1j * t; d = rng.uniform(0, TP); zp = z + d; zmn = 2 * z + chi - zp; ze = sp * cmath.cos(z + ph0)
            Mp = np.array([[a1, b1 * cmath.exp(-1j * zp)], [b2 * cmath.exp(1j * zp), a2]]); Mm = np.array([[a3, b3 * cmath.exp(1j * zmn)], [b4 * cmath.exp(-1j * zmn), a4]]); v = Mm @ (np.array([cmath.exp(1j * ze), cmath.exp(-1j * ze)]) * (Mp @ v)); nv = np.linalg.norm(v); v = v / nv
            if K >= 10: lg += math.log(nv); pred += 2 * math.log(a) + math.log(abs(f1(sp, ph0, k1, np.array([z]))[0])) + math.log(abs(1 + b1 * b4 / (a1 * a3) * cmath.exp(-1j * (zp + zm))))
            zm = zmn
        k = N - 10; print("   s=%5.1f tau=%.3f: per cell, minus s^2/4: product %+.6f   sum %+.6f   difference %+.1e  | mean formula %+.4f | lower bound (2/pi)B + tau - .50125/B: %+.4f | upper bound (7.6): %+.4f" % (s, t, lg / k - s * s / 4, pred / k - s * s / 4, (lg - pred) / k, 2 * math.log(a) - s * s / 4 + m + 2 * t - io, 2 / math.pi * sp * math.sinh(t) + t - .50125 / (sp * math.sinh(t)), 2 * math.log(2 * math.cosh(t)) + 2 / math.pi * sp * math.sinh(t)))
print("time %.0f s" % (time.time() - t0))
