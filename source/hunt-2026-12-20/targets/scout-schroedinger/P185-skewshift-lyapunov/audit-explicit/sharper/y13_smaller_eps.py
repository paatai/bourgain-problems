# A = 70: are the large deviations in Table 1 (eps = 1e-8) an effect of the finite eps?  Same energies with eps = 1e-9, own program.
import sys, time
src = open('y6_next.py').read().split("if __name__ == '__main__':")[0]; exec(src)
t0 = time.time(); A = 70; print('p/q  E  s  eps  X = s^2 sqrt(q eps) | bound (5.3) | next term of (5.4), closed form of beta | measured ell L - s^2/4 (standard error) | time')
for p, q, t, N in ((2, 5, .22, 40), (1, 3, .21, 40), (1, 2, .17, 30)):
    kf = t / 2 if (q * t) % 1 < .5 else (1 - t) / 2      # L is even in E, so kappa may be replaced by pi - kappa
    s = A / (2 * sin(pi * t)); eps = alpha_eps(q, p, 1e-9); b = beta_cf(q, p, eps, kf, s)
    g = [grow(q, p, eps, kf, A, 0.0, x, N, sd) for x, sd in ((.2718281828459045, 31), (.5772156649015329, 32))]; m = .5 * (g[0][4] + g[1][4]); se = .5 * sqrt(g[0][5]**2 + g[1][5]**2)
    print('%d/%d  %.4f  %.2f  %g  %.3f | %.3f | %+.3f | %+.3f (%.3f)   %.0f s' % (p, q, 2 * cos(pi * t), s, eps, s * s * sqrt(q * eps), 1.5 / sqrt(s), series(s, b), m, se, time.time() - t0)); sys.stdout.flush()
print('done')
