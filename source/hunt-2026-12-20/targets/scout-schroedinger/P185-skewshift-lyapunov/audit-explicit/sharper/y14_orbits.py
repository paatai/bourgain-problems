# The writer's rows are values on ONE orbit (x,y).  Are the phases z_K of its cells spread over the circle?
# I repeat his random numbers (glibc rand, a30.c) and compute Gamma_K of every cell of his orbit.  W_m = |mean over the cells of exp(i m Gamma_K)|: near 0 for a spread orbit, near 1 if all cells have the same phase.
# "orbit": mean over the cells of log|f(Gamma_K)| + log|p_K| from the model (limit T -> infinity), that is the deviation of this orbit from s^2/4 for eps -> 0; its mean over all (x,y) is the next term (small).
import ctypes, numpy as np
from mpmath import mp, mpf, floor as mfloor
from math import pi, sin, cos, sqrt, log
from scipy.special import loggamma
mp.dps = 50; libc = ctypes.CDLL('libc.so.6')
def R64():
    r = 0
    for _ in range(5): r = ((r << 15) & (2**64 - 1)) ^ (libc.rand() & 0x7fff)
    return r
def bphase(q, p, j):
    n = np.arange(q); return np.angle(np.sum(np.exp(2j * pi * (((p * n * (n - q)) % (2 * q)) / (2 * q) - ((n * j) % q) / q))) / q)
def orbit(p, q, eps, A, cells, X, Y, t):
    al = int((np.longdouble(p) / q + np.longdouble(eps)) * np.longdouble(2)**64); e = mpf(al) / mpf(2)**64 - mpf(p) / q; x = mpf(X) / mpf(2)**64; y = mpf(Y) / mpf(2)**64
    if (q * t) % 1 > .5: sg = True; tt = 1 - t                        # E -> -E is y -> y + 1/2 (and psi -> (-1)^n psi)
    else: sg = False; tt = t
    if sg: y = y + mpf(1) / 2
    k = int(np.floor(q * tt)); rho = q * tt - k; ell = 1 / (q * e); xi = q * x + mpf((q - 1) * p) / 2; s = A / (2 * sin(pi * t)); nu = s * s / (8 * pi)
    r = [r for r in range(q) if (p * r - k) % q == 0][0]; chi = float(((-mpf(r * k) / q - mpf(rho)**2 / (q * q * e)) % 1) * 2 * mp.pi); al0 = 2 * np.imag(loggamma(1j * nu)) + 2 * nu * log(pi * q * q * float(e) / (2 * sin(2 * pi * rho)**2)); beta = pi + al0 - chi
    b = [bphase(q, p, j) for j in range(q)]; ph = lambda v: float((v % 1) * 2 * mp.pi)
    Kmax = int(mfloor(mpf(1) / 2 * (q * e) - xi)); G = []; P = []
    for i in range(1, cells):
        K = Kmax - i; c = mpf(1) / 2 - (xi + K) / (q * e); c1 = c - ell; g = lambda K, c: ph(y - e / 2 * c * c) + b[K % q]
        zp = g(K, c) + b[(K - k) % q] - b[K % q] + ph(mpf(rho) / q * c - mpf(rho)**2 * ell / (2 * q)); zm = g(K + 1, c1) + b[(K + 1 + k) % q] - b[(K + 1) % q] + ph(-mpf(rho) / q * c1 - mpf(rho)**2 * ell / (2 * q))
        G.append(g(K, c)); P.append(zp + zm)
    G = np.array(G); P = np.array(P); w = G + pi / 4; th = 2 * s * np.cos(w) - 2 * w + beta; lf = np.log(np.abs(2 * np.cos(th / 2))); lp = np.log(np.abs(1 + np.exp(1j * (pi / 2 + al0 - P)))); W = [abs(np.mean(np.exp(1j * m * G))) for m in range(1, 9)]
    return s, W, lf.mean() + lp.mean(), G
def rd(f):
    r = {}
    for l in open('num_frozen/' + f):
        if l[0].isdigit():
            w = l.replace('(', ' ').replace(')', ' ').split(); P, Q = map(int, w[0].split('/')); g = lambda k: float([u for u in w if u.startswith(k + '=')][0].split('=')[1]); r[(P, Q, g('A'), g('eps'), round(g('t'), 3))] = (g('lL'), float(w[w.index([u for u in w if u.startswith('lL=')][0]) + 1]))
    return r
auth = {}
for f in ('a30.out', 'a70.out', 'e8.out'): auth.update(rd(f))
own = {}
for f in ('y11_tables_a.txt', 'y11_tables_b.txt'):
    for l in open(f):
        if l.startswith(('Table 1', 'text')):
            w = l.replace('text', 'text x').split(); P, Q = map(int, w[2].split('/')); own[(P, Q, float(w[3][2:]), float(w[4][4:]), w[5][2:])] = l.split('| own ')[1].split(' |')[0]
if __name__ == '__main__':
    print('row | W_1 ... W_8 of the orbit | model: orbit mean of log|f|+log|p| | measured by the writer - s^2/4 | own mean over y - s^2/4')
    for p, q, eps, A, cells, seed, ts in ((0, 1, 1e-7, 30, 200, 1, (.15, .25, .35, .42)), (1, 2, 1e-7, 30, 400, 2, (.17, .30, .41)), (1, 3, 1e-7, 30, 600, 3, (.21, .27, .38)), (2, 5, 1e-7, 30, 1000, 4, (.22, .34)),
                                         (0, 1, 1e-8, 70, 60, 41, (.15, .25, .35, .42)), (1, 2, 1e-8, 70, 120, 42, (.17, .30, .41)), (1, 3, 1e-8, 70, 180, 43, (.21, .27, .38)), (2, 5, 1e-8, 70, 300, 44, (.22, .34))):
        libc.srand(seed)
        for t in ts:
            X, Y = R64(), R64(); s, W, m, G = orbit(p, q, eps, A, cells, X, Y, t); a = auth[(p, q, float(A), eps, round(t, 3))]; o = own.get((p, q, float(A), eps, '%.4f' % (2 * cos(pi * t))), '?')
            print('%d/%d A=%d t=%.2f E=%.4f | %s | %+.3f | %+.3f (%.3f) | %+.3f %s%s' % (p, q, A, t, 2 * cos(pi * t), ' '.join('%.2f' % v for v in W), m, a[0] - s * s / 4, a[1], float(o.split()[0]) - s * s / 4, o.split()[1], '   <== the phases of all cells lie on a short arc' if W[0] > .5 else ''))
    print('done')
