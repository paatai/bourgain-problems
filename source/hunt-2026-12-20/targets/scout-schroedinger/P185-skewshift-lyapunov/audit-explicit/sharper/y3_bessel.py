# (a) sqrt(S) K(S), K(S)=sum |J_2k(2kS)|/k, against 1.48 for S>=14.9; (b) pointwise bound of J; (c) identity (kapteyn) at r=1 and r<1 by quadrature;
# (d) both bounds of Lemma bessel for m(tau) at tau = h (true h0) and at larger tau; (e) sup over beta of the series (is s^{-1/2} the true size?)
import numpy as np, mpmath as mp
from scipy.special import jv, jvp
rng = np.random.default_rng(11)
k = np.arange(1, 20001); TAIL = 2 / np.sqrt(np.pi) * (len(k) + .0)**-.5    # tail of sum k^{-3/2}/sqrt(pi) is <= this * S^{-1/2} * 1.003
Sg = np.concatenate([np.linspace(14.9, 40, 1500), np.linspace(40, 400, 300)]); mx = 0; mxp = 0; ser = []
for S in Sg:
    J = jv(2 * k, 2 * k * S); K = np.sum(np.abs(J) / k); mx = max(mx, np.sqrt(S) * K + TAIL * 1.003); mxp = max(mxp, np.max(np.abs(J) * np.sqrt(np.pi * k * S) * np.sqrt(1 - S**-2)))
print('(a) max sqrt(S) K(S) (with a bound for the tail k>20000): %.4f  (claimed <= 1.48)' % mx)
print('(b) max |J_2k(2kS)| / bound = %.8f (claimed <= 1)' % mxp)
def series(S, beta, r=1.0): return -np.sum(r**k / k * jv(2 * k, 2 * k * S) * np.cos(k * beta))
def mean_log(S, beta, r):      # mean over w of log|1+r e^{i theta}|, theta = 2S cos w - 2w + beta; singularities handled by subtracting them (r=1) via substitution near zeros
    if r < 1:
        n = 2**20; w = (np.arange(n) + .5) * 2 * np.pi / n; t = 2 * S * np.cos(w) - 2 * w + beta; return np.mean(.5 * np.log(1 + r * r + 2 * r * np.cos(t)))
    # zeros of cos(theta/2): find them, integrate piecewise with Gauss-Legendre after the substitution x -> x^3 at both ends
    n = 200001; w = np.linspace(0, 2 * np.pi, n); g = lambda w: np.cos(S * np.cos(w) - w + beta / 2); v = g(w); i = np.where(v[:-1] * v[1:] < 0)[0]; z = []
    for j in i:
        a, b = w[j], w[j + 1]
        for _ in range(60):
            c = .5 * (a + b)
            if g(a) * g(c) <= 0: b = c
            else: a = c
        z.append(.5 * (a + b))
    z = np.array(z); z = np.append(z, z[0] + 2 * np.pi); x, wt = np.polynomial.legendre.leggauss(200); u = .5 * (x + 1); tot = 0
    for a, b in zip(z[:-1], z[1:]):
        m = .5 * (a + b)
        for e, sg in ((a, 1), (b, -1)):
            L = m - a if sg == 1 else b - m; y = e + sg * L * u**4; tot += np.sum(wt * .5 * 4 * u**3 * L * np.log(np.abs(2 * g(y)) + 1e-300))
    return tot / (2 * np.pi)
e1 = e2 = 0
for _ in range(60):
    S = rng.uniform(1.5, 40); b = rng.uniform(0, 2 * np.pi); e1 = max(e1, abs(mean_log(S, b, 1) - series(S, b)) - TAIL * S**-.5 * 1.35); r = rng.uniform(.2, .999); e2 = max(e2, abs(mean_log(S, b, r) - series(S, b, r)))
print('(c) identity: largest error minus tail bound, r=1: %.2e ; r<1: %.2e' % (e1, e2))
# (d) m(tau) for f with iota: direct mean of log|f| at Im z = tau
def m_direct(sp, beta, iota, tau, n=2**22):
    w = (np.arange(n) + .5) * 2 * np.pi / n; D = 2 * sp * np.sinh(tau) * np.sin(w) + 2 * tau + iota; t = 2 * sp * np.cosh(tau) * np.cos(w) - 2 * w + beta
    return np.mean(-tau - iota / 2 + .5 * np.log(4 * np.sinh(D / 2)**2 + 4 * np.cos(t / 2)**2))
Kf = lambda S: np.sum(np.abs(jv(2 * k, 2 * k * S)) / k) + TAIL * 1.003 * S**-.5
worst = [9, 9]
for _ in range(60):
    sp = rng.uniform(15, 30); b = rng.uniform(0, 6.283); h0 = np.exp(-sp**2 / 16); tau = rng.choice([h0, 2 * h0, 3 * h0, 10**rng.uniform(-5, 0)]); iota = h0**4; mm = m_direct(sp, b, iota, tau)
    worst[0] = min(worst[0], mm + Kf(sp * np.cosh(tau)) + tau + iota / 2); worst[1] = min(worst[1], Kf(sp) + tau * (1.2 * sp + 2) - mm)
print('(d) smallest slack: lower bound %.4f, upper bound %.4f (needed >= 0)' % tuple(worst))
# at tau = h (3 h0) m equals the series up to O(s h0)
d = 0
for _ in range(20):
    sp = rng.uniform(15, 17); b = rng.uniform(0, 6.283); h0 = np.exp(-sp**2 / 16); mm = m_direct(sp, b, h0**4, 3 * h0); d = max(d, abs(mm - series(sp, b)))
print('    |m(3h0) - series(s\', beta)| <= %.2e (tail %.1e, quadrature error of the direct mean about 1e-6)' % (d, TAIL * 15**-.5))
# (e)
be = np.linspace(0, np.pi, 721); out = []
for S in np.linspace(15, 60, 451):
    J = jv(2 * k[:2000], 2 * k[:2000] * S) / k[:2000]; v = -(np.cos(np.outer(be, k[:2000])) @ J); out.append(np.sqrt(S) * np.max(np.abs(v)))
print('(e) sqrt(S) * sup over beta |series|: min %.3f, median %.3f, max %.3f over S in [15,60]; the theorem uses 1.5' % (min(out), np.median(out), max(out)))
print('(f) |J\'_2k(2kS)| sqrt(k S): max %.3f' % max(np.max(np.abs(jvp(2 * k[:3000], 2 * k[:3000] * S)) * np.sqrt(k[:3000] * S)) for S in np.linspace(15, 60, 91)))
