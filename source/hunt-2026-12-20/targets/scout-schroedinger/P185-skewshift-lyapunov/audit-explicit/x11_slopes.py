# m(tau) = mean of log|f_1(Gamma + i tau)|: on zero free lines its slope in tau must be an integer (f_1 is holomorphic in e^{iz}).
# So the growth of Step 1, 2 log|a| + m(tau) + 2 tau, has an integer slope. Test at the heights (7.7).
import mpmath as mp, random
mp.mp.dps = 30; rng = random.Random(7); worst = 0; sl = []
for sp in (33.2, 35.0, 41.7, 60.3):
    for rep in range(3):
        beta = mp.mpf(rng.uniform(0, 6.283)); P = 0 if mp.cos(beta) >= 0 else mp.pi; u = mp.mpf(sp)**-.5
        k = mp.ceil((2 * sp * mp.cosh(u) - P) / (2 * mp.pi)); t = mp.acosh((P + 2 * mp.pi * k) / (2 * sp)); assert u <= t <= 2.7 * u
        n = 6000
        def m(tau):       # trapezoid rule, exponentially accurate on a zero free line; via log|P| + log|1+Q/P| or its mirror
            s = mp.mpf(0)
            for j in range(n):
                w = 2 * mp.pi * (j + mp.mpf(1) / 3) / n; D = 2 * sp * mp.sinh(tau) * mp.sin(w) + 2 * tau; th = 2 * sp * mp.cosh(tau) * mp.cos(w) - 2 * w + beta
                s += -tau + mp.log(2 * mp.cosh(D) + 2 * mp.cos(th)) / 2
            return s / n
        h = mp.mpf('1e-6'); d = (m(t + h) - m(t - h)) / (2 * h); sl.append(int(mp.nint(d))); worst = max(worst, abs(d - mp.nint(d))); print('s\'=%.1f beta=%.3f tau=%.4f slope of m = %s' % (sp, beta, t, mp.nstr(d, 12)))
print('largest distance of a slope from an integer: %s' % mp.nstr(worst, 3))
