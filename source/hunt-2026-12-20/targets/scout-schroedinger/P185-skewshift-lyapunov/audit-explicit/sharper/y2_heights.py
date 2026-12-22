# adversarial test of Lemma "heights" with the true h0 = exp(-s^2/16), 90 digits.
# (i) beta chosen such that one sign kills h_a and, for special s', the other sign kills h_b at the same time; (ii) beta near these values; (iii) random beta
import mpmath as mp, random, sys
mp.mp.dps = 90; rng = random.Random(3)
def setup(sp, h, iota): return (h + iota / 2) / (sp * mp.sinh(h))
def Phi(sp, h, iota): sg = setup(sp, h, iota); return 2 * sp * mp.cosh(h) * mp.sqrt(1 - sg**2) + 2 * mp.asin(sg)
def F(sp, beta, iota, h, w):
    D = 2 * sp * mp.sinh(h) * mp.sin(w) + 2 * h + iota; th = 2 * sp * mp.cosh(h) * mp.cos(w) - 2 * w + beta
    return mp.exp(-h - iota / 2) * mp.sqrt(4 * mp.sinh(D / 2)**2 + 4 * mp.cos(th / 2)**2)
def minline(sp, beta, iota, h, d0):
    sg = setup(sp, h, iota); best = mp.mpf(9)
    for wi in (-mp.asin(sg), mp.pi + mp.asin(sg)):
        lam = d0 / (sp * h)                    # natural width of the bad set in w
        # |D| ~ 2 s h |x| lam, theta nearly constant: scan then golden section
        xs = [mp.mpf(k) / 8 for k in range(-40, 41)]; v = [F(sp, beta, iota, h, wi + x * lam) for x in xs]; i = min(range(len(v)), key=v.__getitem__)
        a, b = xs[max(i - 1, 0)], xs[min(i + 1, len(xs) - 1)]; g = (mp.sqrt(5) - 1) / 2
        for _ in range(60):
            c, d = b - g * (b - a), a + g * (b - a)
            if F(sp, beta, iota, h, wi + c * lam) < F(sp, beta, iota, h, wi + d * lam): b = d
            else: a = c
        best = min(best, F(sp, beta, iota, h, wi + (a + b) / 2 * lam), v[i])
    # coarse scan of the whole line (far from w1,w2 the modulus must be much larger)
    far = min(F(sp, beta, iota, h, 2 * mp.pi * k / 400 + mp.mpf('.001')) for k in range(400)); return min(best, far)
worst = {'double': 9, 'near': 9, 'random': 9}; cnt = {k: 0 for k in worst}; killed = 0
for s in (15, 15.7, 17.3, 20, 24, 30):
    for (a, b) in ((1, 2), (1, 3), (2, 3), (2, 1), (3, 1), (3, 2), (1, 1), (2, 2), (3, 3)):
        s_ = mp.mpf(s); h0 = mp.exp(-s_**2 / 16); iota = h0**4 * rng.uniform(.3, 1.01)
        # find s' close to s with Phi(h_a)+Phi(h_b) = 0 mod 2 pi
        G = lambda sp: Phi(sp, a * h0, iota) + Phi(sp, b * h0, iota); k = mp.nint(G(s_) / (2 * mp.pi)); sp = mp.findroot(lambda t: G(t) - 2 * mp.pi * k, s_ + (2 * mp.pi * k - G(s_)) / 4)
        d0 = sp * h0**2 / 2; beta0 = mp.pi - Phi(sp, a * h0, iota)
        for typ, beta in [('double', beta0)] + [('near', beta0 + mp.mpf(rng.uniform(-6, 6)) * sp * h0**2) for _ in range(6)] + [('random', mp.mpf(rng.uniform(0, 6.28)))]:
            m = [minline(sp, beta, iota, j * h0, d0) / d0 for j in (1, 2, 3)]; cnt[typ] += 1; worst[typ] = min(worst[typ], max(m)); killed += sum(x < 1 for x in m)
            if typ == 'double' and s in (15, 30): print('s=%s s\'=%s kill h%d,h%d: min|f|/delta0 at the three heights: %s' % (s, mp.nstr(sp, 8), a, b, [mp.nstr(x, 4) for x in m]))
print('best of the three heights, worst case, in units of delta0 (needed >= 1):', {k: mp.nstr(v, 5) for k, v in worst.items()}, cnt, 'heights with min < delta0:', killed)
