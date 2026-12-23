"""Auditor A, Lemma 3: best line tau in [1/4,1/2] for f_1 = e^{i zeta} + kappa_1 e^{2iz} e^{-i zeta}, zeta = s F cos(z + phi0).
Own direct formula: |f_1|^2 = |kappa_1| e^{-2 tau} (2 cosh D + 2 cos th), D = 2 s' sinh(tau) sin(G+phi0) + 2 tau - log|kappa_1|, th = 2 s' cosh(tau) cos(G+phi0) - 2G - arg kappa_1."""
import numpy as np, cmath, math, random, time
random.seed(5); t0 = time.time()
def f1(z, s, F, p0, k1): ze = s * F * np.cos(z + p0); return np.exp(1j * ze) + k1 * np.exp(2j * z - 1j * ze)
m = 0      # check of the formula
for _ in range(2000):
    s, F, p0 = random.uniform(1, 12), random.uniform(.5, 2), random.uniform(0, 6.3); k1 = random.uniform(.3, 1) * cmath.exp(1j * random.uniform(0, 6.3)); G, tau = random.uniform(0, 6.3), random.uniform(.25, .5); sp = s * F
    Dd = 2 * sp * math.sinh(tau) * math.sin(G + p0) + 2 * tau - math.log(abs(k1)); th = 2 * sp * math.cosh(tau) * math.cos(G + p0) - 2 * G - cmath.phase(k1)
    A = abs(f1(G + 1j * tau, s, F, p0, k1))**2; B = abs(k1) * math.exp(-2 * tau) * (2 * math.cosh(Dd) + 2 * math.cos(th)); m = max(m, abs(A - B) / max(math.exp(-2 * tau) * 2 * math.cosh(Dd), 1e-300))
print("formula for |f_1|^2: largest relative error %.1e" % m)
print("  s     worst over 40 phases of max_tau min_G |f_1|   (tau grid 400, G adapted)   best tau in that case")
for s in (2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50, 100, 200, 500):
    worst = (9, 0)
    for i in range(40):
        F, p0 = (1.0, math.pi / 4) if i < 20 else (random.uniform(.5, 2), random.uniform(0, 6.3)); k1 = (1 - min(.9, 4 * math.exp(-s * s / 4))) * cmath.exp(1j * random.uniform(0, 6.3)); sp = s * F
        taus = np.linspace(.25, .5, 400); best = (0, 0)
        for tau in taus:
            G = np.concatenate([np.linspace(0, 2 * np.pi, 400), -p0 + np.linspace(-6, 6, 400) / (1 + sp), np.pi - p0 + np.linspace(-6, 6, 400) / (1 + sp)])
            Dd = 2 * sp * math.sinh(tau) * np.sin(G + p0) + 2 * tau - math.log(abs(k1)); th = 2 * sp * math.cosh(tau) * np.cos(G + p0) - 2 * G - cmath.phase(k1)
            v = math.sqrt(abs(k1) * math.exp(-2 * tau) * np.min(2 * np.cosh(np.clip(Dd, -50, 50)) + 2 * np.cos(th)))
            if v > best[0]: best = (v, tau)
        if best[0] < worst[0]: worst = best
    print("  %4d   %.4f     %.3f" % (s, worst[0], worst[1]))
print("time %.0f s" % (time.time() - t0))
