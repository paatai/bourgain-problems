# refined formula (eq:next) on the ORIGINAL operator, A = 30..36 (range of the theorem): growth per cell - s^2/4 against -sum J_2k(2ks) cos(k beta)/k,
# beta from the closed form (tested in y5_beta.py). For every (q,p,kappa,A) two values of eps, next to each other, are chosen such that the prediction is maximal / minimal.
import sys, os, time; os.chdir('..'); sys.argv = ['x']
src = open('x6_cell.py').read().split('# h+rho')[0]; exec(src)
from scipy.special import jv, loggamma
kk = np.arange(1, 4001)
def series(s, b): return -np.sum(jv(2 * kk, 2 * kk * s) * np.cos(kk * b) / kk)
def beta_cf(q, p, eps, kf, s):
    t = 2 * q * kf; k = int(np.floor(t)); rho = t - k; assert .05 < rho < .45, rho; r = [r for r in range(q) if (p * r - k) % q == 0][0]; nu = s * s / (8 * pi)
    chi = -2 * pi * ((r * k) % q) / q - 2 * pi * ((rho**2 / (q * q * eps)) % 1); argb = 3 * pi / 4 + np.imag(loggamma(1j * nu)) + nu * np.log(pi * q * q * eps / (2 * sin(2 * pi * rho)**2))
    return (-pi / 2 + 2 * argb - chi) % (2 * pi)
def alpha_eps(q, p, eps):                                   # eps after rounding of alpha to 2^-64, as in x5_operator.c
    pq = ((p << 64) // q); al = pq + int(np.longdouble(eps) * np.longdouble(2)**64); return float((np.longdouble(al - pq) - np.longdouble((p << 64) % q) / q) / np.longdouble(2)**64)
def grow(q, p, eps, kf, A, tau, x, N, seed):
    o = subprocess.run([here, 'grow', str(q), str(p), repr(eps), repr(kf), str(A), repr(tau), repr(x), str(N), str(seed)], capture_output=True, text=True).stdout.split(); return [float(t) for t in o]
def fitbeta(q, p, eps, kf, A, s):
    D = []
    for x in (.31415, .77):
        K0 = -int(q * x + (q - 1) * p / 2); D.append(data(q, p, float(eps), float(kf), A, 0.0, x, K0))
    c = lambda b: sum(np.sum((np.exp(d[2]) - np.exp(pred(s, d[1], 0.0, b)))**2) for d in D); b = min(np.linspace(0, 2 * pi, 721), key=c); return b, sqrt(c(b) / 32)
if __name__ == '__main__':
    t0 = time.time(); bs = np.linspace(0, 2 * pi, 721)
    print('q p   A    E      s      eps        X    | beta closed form, fitted (rms) | predicted | measured: runs (err) ... mean (err) | bound 1.5 s^-1/2'); tot = []
    for q, p, starget, A, X, cells in ((1, 0, 16.17, 30, .1, 160), (2, 1, 16.17, 30, .1, 160), (3, 1, 17.74, 30, .1, 120), (5, 2, 17.74, 30, .1, 120), (1, 0, 19.31, 36, .1, 90),
                                       (1, 0, 16.17, 30, .05, 60), (2, 1, 16.17, 30, .05, 60), (3, 2, 17.74, 32, .05, 45), (4, 1, 16.17, 30, .05, 60), (1, 0, 17.0, 32, .05, 50)):
        kf0 = np.arcsin(A / (2 * starget)) / (2 * pi); ok = [kf for kf in (kf0, .5 - kf0) if .06 < (2 * q * kf) % 1 < .44 and abs((4 * q * kf + .5) % 1 - .5) > .1]
        if not ok: print('skip', q, p, starget, A, [(2 * q * kf) % 1 for kf in (kf0, .5 - kf0)]); continue
        kf = float(ok[0]); s = A / (2 * sin(2 * pi * kf)); v = np.array([series(s, b) for b in bs]); e0 = (X / s**2)**2 / q
        for tgt in (bs[v.argmax()], bs[v.argmin()]):
            rho = (2 * q * kf) % 1; step = q * q * e0**2 / rho**2; es = [alpha_eps(q, p, e0 + step * j / 60) for j in range(121)]; eps = min(es, key=lambda e: abs((beta_cf(q, p, e, kf, s) - tgt + pi) % (2 * pi) - pi))
            b = beta_cf(q, p, eps, kf, s); bf, rms = fitbeta(q, p, eps, kf, A, s); g = [grow(q, p, eps, kf, A, 0.0, x, cells, sd) for x, sd in ((.4242, 5), (.1234, 6))]
            m = .5 * (g[0][4] + g[1][4]); se = .5 * sqrt(g[0][5]**2 + g[1][5]**2); pr = series(s, b); tot.append((q, X, pr, m, se))
            print('%d %d %4.0f %6.3f %6.3f %.6e %.2f | %.3f %.3f (%.2f) | %+.3f | %+.3f (%.3f) %+.3f (%.3f) mean %+.3f (%.3f) | %.3f   %.0f s' % (q, p, A, 2 * cos(2 * pi * kf), s, eps, X, b, bf, rms, pr, g[0][4], g[0][5], g[1][4], g[1][5], m, se, 1.5 / sqrt(s), time.time() - t0)); sys.stdout.flush()
    for X in (.1, .05):
        T = [t for t in tot if t[1] == X]
        if T: P = np.array([t[2] for t in T]); M = np.array([t[3] for t in T]); print('X=%.2f: %d points, correlation %.3f, slope of measured on predicted %.3f, rms(measured - predicted) %.3f, rms(measured) %.3f, mean standard error %.3f' % (X, len(T), np.corrcoef(P, M)[0, 1], np.sum((P - P.mean()) * (M - M.mean())) / np.sum((P - P.mean())**2), sqrt(np.mean((M - P)**2)), sqrt(np.mean(M**2)), np.mean([t[4] for t in T])))
    print('done')
