# as y6_next.py, smaller eps (X = .025), one pair (largest / smallest predicted next term) for q = 1 and q = 2
import time
src = open('y6_next.py').read().split("if __name__ == '__main__':")[0]; exec(src)
t0 = time.time(); bs = np.linspace(0, 2 * pi, 721); print('q p  A  s  eps  X | beta closed form | predicted | runs (err) | mean (err)')
for q, p, starget, A, X, cells in ((1, 0, 16.17, 30, .025, 90), (2, 1, 16.17, 30, .025, 90)):
    kf0 = np.arcsin(A / (2 * starget)) / (2 * pi); kf = float([k for k in (kf0, .5 - kf0) if .06 < (2 * q * k) % 1 < .44][0]); s = A / (2 * sin(2 * pi * kf)); v = np.array([series(s, b) for b in bs]); e0 = (X / s**2)**2 / q
    for tgt in (bs[v.argmax()], bs[v.argmin()]):
        rho = (2 * q * kf) % 1; step = q * q * e0**2 / rho**2; es = [alpha_eps(q, p, e0 + step * j / 60) for j in range(121)]; eps = min(es, key=lambda e: abs((beta_cf(q, p, e, kf, s) - tgt + pi) % (2 * pi) - pi)); b = beta_cf(q, p, eps, kf, s)
        g = [grow(q, p, eps, kf, A, 0.0, x, cells, sd) for x, sd in ((.4242, 15), (.1234, 16))]; m = .5 * (g[0][4] + g[1][4]); se = .5 * sqrt(g[0][5]**2 + g[1][5]**2)
        print('%d %d %d %.3f %.9e %.3f | %.3f | %+.3f | %+.3f (%.3f) %+.3f (%.3f) | %+.3f (%.3f)   %.0f s' % (q, p, A, s, eps, X, b, series(s, b), g[0][4], g[0][5], g[1][4], g[1][5], m, se, time.time() - t0)); sys.stdout.flush()
print('done')
