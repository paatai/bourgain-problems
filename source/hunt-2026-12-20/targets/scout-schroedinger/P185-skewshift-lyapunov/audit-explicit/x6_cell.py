# (7.5) and (2.6) against exact cell matrices of the original operator, A = 70.
# |T_11|^2 e^{-s^2/2} must be e^{-2 tau}(2 cosh D + 2 cos theta), s' = s, phi_0 = pi/4 (limit T -> infinity),
# with ONE constant beta for all K, x, y, tau (fitted at tau = 0).
import subprocess, numpy as np, cmath, sys
from math import pi, sin, cos, sqrt
from scipy.optimize import brentq
here = './x5_operator'
def cell(q, p, eps, kf, A, tau, x, K, seed=1):
    out = subprocess.run([here, 'cell', str(q), str(p), repr(eps), repr(kf), str(A), repr(tau), repr(x), str(K), str(seed)], capture_output=True, text=True).stdout.split('\n')
    h = [float(t) for t in out[0].split(':')[1].split()]; d = np.array([[float(t) for t in l.split()] for l in out[1:] if l])
    return h, d
def bK(q, p, K):
    g = sum(cmath.exp(2j * pi * ((p * n * (n - q) % (2 * q)) / (2 * q) - (n * K % q) / q)) for n in range(q)) / q
    assert abs(abs(g) - q**-.5) < 1e-12; return cmath.phase(g)
def data(q, p, eps, kf, A, tau, x, K):
    (E, s, et, ell, cK), d = cell(q, p, eps, kf, A, tau, x, K)
    G = 2 * pi * ((d[:, 0] - et / 2 * cK**2) % 1) + bK(q, p, K)
    return s, G, d[:, 1] - s * s / 4, d       # log(|T_11| / e^{s^2/4})
def pred(s, G, tau, beta):
    w = G + pi / 4; D = 2 * s * np.sinh(tau) * np.sin(w) + 2 * tau; th = 2 * s * np.cosh(tau) * np.cos(w) - 2 * w + beta
    return -tau + .5 * np.log(2 * np.cosh(D) + 2 * np.cos(th))
def tauchoice(s, beta):
    P = 0 if cos(beta) >= 0 else pi; u = s**-.5; out = []
    for lo, hi in ((.25, .5), (u, 2.7 * u)):
        k = np.arange(np.ceil((2 * s * np.cosh(lo) - P) / (2 * pi)), np.floor((2 * s * np.cosh(hi) - P) / (2 * pi)) + 1)
        assert len(k); out.append(float(np.arccosh((P + 2 * pi * k[len(k) // 2]) / (2 * s))))
    return out
# h+rho' = 2 q kf must have fractional part in (0,1/2) (reduction E -> -E in 2.1)
cases = [(1, 0, .137), (2, 1, .3), (3, 1, .2), (4, 3, .15), (5, 2, .23), (6, 1, .19)]
A = 70
print('q p  E  s  eps  X | beta | rms, max of log|T11| - prediction at tau=0 | same at tau_a (Lemma 3\'(a)), tau_b, 2 tau_b | min |f1| measured on line a, on line b | max 2.log growth')
for q, p, kf in cases:
    dist = abs((4 * q * kf + .5) % 1 - .5)
    s = A / (2 * sin(2 * pi * kf))
    for X in (.6, .2, .1) if q <= 3 else (.6, .2):
        eps = (X / s**2)**2 / q
        xs = [.31415, .77]; pts = []
        for x in xs:
            K0 = -int(q * x + (q - 1) * p / 2)
            for K in (K0, K0 - 1):
                pts.append((x, K))
        D0 = [data(q, p, eps, kf, A, 0.0, x, K) for x, K in pts]
        s = D0[0][0]
        bs = np.linspace(0, 2 * pi, 1441)
        def cost(b): return sum(np.sum((np.exp(d[2]) - np.exp(pred(s, d[1], 0.0, b)))**2) for d in D0)
        b0 = min(bs, key=cost); fine = np.linspace(b0 - .01, b0 + .01, 201); beta = min(fine, key=cost)
        def cmpr(tau, sub):
            r = []; mn = 9
            for x, K in sub:
                ss, G, l, d = data(q, p, eps, kf, A, tau, x, K); r.append(l - pred(s, G, tau, beta)); mn = min(mn, np.exp(l).min())
            r = np.concatenate(r); return sqrt((r * r).mean()), abs(r).max(), mn
        r0 = np.concatenate([np.exp(d[2]) - np.exp(pred(s, d[1], 0.0, beta)) for d in D0])
        ta, tb = tauchoice(s, beta); sub = pts[1:3]
        ra, rb, rc = cmpr(ta, sub), cmpr(tb, sub), cmpr(2 * tb, sub)
        print('%d %d %7.4f %7.3f %.2e %.2f | %.3f | |f1|: %.3f %.3f | a %.3f: %.3f %.3f | b %.3f: %.3f %.3f | 2b: %.3f %.3f | min %.3f %.3f' % (q, p, 2 * cos(2 * pi * kf), s, eps, X, beta % (2 * pi), sqrt((r0**2).mean()), abs(r0).max(), ta, *ra[:2], tb, *rb[:2], *rc[:2], ra[2], rb[2])); sys.stdout.flush()
