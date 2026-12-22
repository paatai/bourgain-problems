"""Auditor A: direct replacement for Lemma 3. Rule: choose tau in [1/4,1/2] with 2 s' cosh(tau) = P* mod 2 pi, P* = 0 if u >= pi/2, P* = pi if u < pi/2, where u in [0,pi] is the distance of beta = 2 phi0 - arg kappa_1 to pi (mod 2 pi).
Claim: |f_1(G + i tau)| >= 1/2 for all real G if s' >= 40 and |kappa_1| >= 0.9."""
import numpy as np, math, random, time
random.seed(9); t0 = time.time(); worst = {}
def minf(sp, p0, k, tau):
    c = np.linspace(-1, 1, 4001) * 12 / sp; G = np.concatenate([np.linspace(0, 2 * np.pi, 4000), -p0 + c, np.pi - p0 + c]); D = 2 * sp * math.sinh(tau) * np.sin(G + p0) + 2 * tau - math.log(abs(k)); th = 2 * sp * math.cosh(tau) * np.cos(G + p0) - 2 * G - np.angle(k)
    return math.sqrt(abs(k) * math.exp(-2 * tau) * np.min(2 * np.cosh(np.clip(D, -60, 60)) + 2 * np.cos(th)))
for lo, hi in ((33, 36), (36, 40), (40, 45), (45, 60), (60, 100), (100, 300), (300, 3000)):
    w = 9; none = 0
    for _ in range(1500):
        sp = random.uniform(lo, hi); p0 = random.uniform(0, 2 * math.pi); k = random.uniform(.9, 1) * np.exp(1j * random.uniform(0, 2 * math.pi)); be = 2 * p0 - np.angle(k); u = abs((be - math.pi + math.pi) % (2 * math.pi) - math.pi); Ps = 0 if u >= math.pi / 2 else math.pi
        a, b = 2 * sp * math.cosh(.25), 2 * sp * math.cosh(.5); m = math.ceil((a - Ps) / (2 * math.pi)); P = Ps + 2 * math.pi * m
        if P > b: none += 1; continue
        w = min(w, minf(sp, p0, k, math.acosh(P / (2 * sp))))
    print("s' in [%4d,%4d]: worst min_G |f_1| over 1500 random (phi0, kappa_1): %.4f   (no tau found: %d)" % (lo, hi, w, none))
print("time %.0f s" % (time.time() - t0))
