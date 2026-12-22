#!/usr/bin/env python3
"""Numerical checks of the parts of paper v8 (096c55ee...) that are new: consistency tests, not proofs. One core.
(1) Step 3(iii) and Step 4 of Lemma 38 (formulas, signs, constants)   (2) Remark 26   (3) Remark 41, each gap
(4) Section 11(a) on closed countable sets of Section 5.1: both inequalities   (5) Remark 42   (6) Example 21, second half
(7) Section 11(b): N_F >= K^-4 N_E, one gap."""
import math, random, sys
import numpy as np
random.seed(5)
def say(*a): print(*a); sys.stdout.flush()

say('(1) Lemma 38 (40 digits)')
import mpmath as mp
mp.mp.dps = 40
# rho(x) = c (1-x^2)^12 on [-1,1] (11 derivatives vanish at the ends), exact polynomial derivatives
co = [mp.mpf(0)]*25
for i in range(13): co[2*i] = mp.mpf((-1)**i*math.comb(12, i))
nrm = sum(2*co[i]/(i+1) for i in range(0, 25, 2)); co = [c/nrm for c in co]
def der(c, k):
    for _ in range(k): c = [i*c[i] for i in range(1, len(c))]
    return c
def ev(c, x):
    r = mp.mpf(0)
    for a in reversed(c): r = r*x+a
    return r
def mul(a, b):
    r = [mp.mpf(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for m, y in enumerate(b): r[i+m] += x*y
    return r
def qk(k):
    p = [mp.mpf(1)]
    for _ in range(k): p = [-c/2 for c in der(mul([mp.mpf(1), mp.mpf(0), mp.mpf(1)], p), 1)]
    return p
def qder(k, x): s = mp.cot(x/2); return (1+s*s)*ev(qk(k), s)
worst = 0
for k in range(0, 5):
    dk = der(co, k)
    for j in (4, 9, 40):
        for t in (mp.mpf('0.4'), mp.mpf('-0.7'), mp.mpf(3)):
            lhs = -2/mp.pi*mp.quad(lambda y: mp.mpf(j)**k*ev(dk, y)/(t-y/j)**3, [-1, 0, 1])      # s = y/j, u(s) ds = j^k rho^(k)(y) dy
            rhs = (-1)**(k+1)*mp.factorial(k+2)/mp.pi*mp.quad(lambda y: ev(co, y)/(t-y/j)**(k+3), [-1, 0, 1])
            worst = max(worst, abs(lhs/rhs-1))
say('  3(iii): formula for g, k<=4, j in {4,9,40}: largest relative error', mp.nstr(worst, 3))
worst = 0
for k in range(0, 8):
    assert len(qk(k)) == k+1 and qk(k)[-1] != 0
    for x in (mp.mpf('0.6'), mp.mpf('-2.2'), mp.mpf(3)):
        ex = mp.diff(lambda y: 1/mp.sin(y/2)**2, x, k) if k else 1/mp.sin(x/2)**2
        worst = max(worst, abs(qder(k, x)/ex-1))
say('  4: q^(k) = (1+s^2) q_k(s), degree exactly k, k<=7: largest relative error', mp.nstr(worst, 3))
worst = 0
for k in range(0, 4):
    dk = der(co, k)
    for j in (4, 9, 40):
        for x in (mp.mpf('0.5'), mp.mpf('-1.3'), mp.pi, mp.mpf('2.9')):
            lhs = mp.quad(lambda y: mp.mpf(j)**k*ev(dk, y)/mp.sin((x-y/j)/2)**2, [-1, 0, 1])
            rhs = mp.quad(lambda y: ev(co, y)*qder(k, x-y/j), [-1, 0, 1])
            worst = max(worst, abs(lhs-rhs)/(1+abs(rhs)))
say('  4: 4 pi R_v(x) = int j rho(j.) q^(k)(x-.), k<=3, j in {4,9,40}: largest error', mp.nstr(worst, 3))

say('(2) Remark 26: max over d of  d * int_{d<|s|<pi} sin^-2(s/2) ds / (2 pi^2) = %.4f (<= 1)' %
    max(d*4/math.tan(d/2)/(2*math.pi**2) for d in [10**(-i/10)*math.pi for i in range(0, 80)]))

say('(3) Remark 41, one gap (rho, rho+L) seen from x = 0')
def I_gap(r, L, cut=np.inf):
    """int over theta in (r, min(r+L,cut)) of min(theta-r, r+L-theta)/theta^2, vectorized"""
    top = np.minimum(r+L, cut); m = r+L/2; a = np.minimum(top, m)
    out = np.log(a/r)+r/a-1
    return out+np.where(top > m, -(r+L)/top-np.log(top)+(r+L)/m+np.log(m), 0.0)
rng = np.random.default_rng(3)
r = 10**rng.uniform(-3, 0, 10**6); L = 10**rng.uniform(-2, 1, 10**6)*r
sm = L <= r
z = I_gap(r, L)[sm]/(L/r)[sm]**2
say('  |l|<=rho: I/(|l|/rho)^2 in [%.5f, %.5f] (claim: in [1/16, 1/4]);  |l|>rho: min of the part at distance < 2rho %.5f (claim >= 1/16)' % (z.min(), z.max(), I_gap(r, L, 2*r)[~sm].min()))

say('(4) Section 11(a) on closed countable sets of Section 5.1 (c = 1)')
def build(b, zeta, zeta0=1.0, tmin=1e-5):
    G = []
    def seq(tau, z):
        t = tau; out = [t]
        while t > tmin and len(out) < 6000: t = t-min(t/2, z*t*t/4); out.append(t)
        return np.array(out)
    s = seq(1-b[0], zeta0); G.append(np.stack([b[0]+s[1:], b[0]+s[:-1]]))
    for j in range(len(b)-1):
        s = seq((b[j]-b[j+1])/2, zeta[j])
        G.append(np.stack([b[j+1]+s[1:], b[j+1]+s[:-1]])); G.append(np.stack([b[j]-s[:-1], b[j]-s[1:]]))
    G = np.concatenate(G, axis=1)
    # the long gap (1, 2 pi), cut geometrically at both ends (dist is measured to 1 and to 2 pi)
    return G
gx, gw = np.polynomial.legendre.leggauss(10)
def cells(G):
    l, r = G; m = (l+r)/2
    a = np.concatenate([l, m]); b = np.concatenate([m, r]); L0 = np.concatenate([l, l]); R0 = np.concatenate([r, r])
    pts = 2.0**-np.arange(0, 30.0); mid = (1+2*math.pi)/2; h = mid-1
    e1 = np.concatenate([[1.0], (1+h*pts)[::-1]]); e2 = 2*math.pi+1-e1[::-1]
    e = np.concatenate([e1, e2[1:]])
    a = np.concatenate([a, e[:-1]]); b = np.concatenate([b, e[1:]]); n = len(e)-1
    L0 = np.concatenate([L0, np.full(n, 1.0)]); R0 = np.concatenate([R0, np.full(n, 2*math.pi)])
    th = ((a+b)/2)[:, None]+((b-a)/2)[:, None]*gx[None, :]; w = ((b-a)/2)[:, None]*gw[None, :]
    dist = np.minimum(th-L0[:, None], R0[:, None]-th)
    return th.ravel(), (w*dist).ravel()
def cd(a): a = np.abs(a) % (2*math.pi); return np.minimum(a, 2*math.pi-a)
best1 = best2 = 0; rows = 0; mn = {}
for name, b, zeta in [
    ('2^-k, zeta=1', [2.0**-k for k in range(1, 11)], [1.0]*10),
    ('2^-k, zeta=1/(j+1)', [2.0**-k for k in range(1, 11)], [1/(j+2) for j in range(10)]),
    ('1/(k+1)^2, zeta=1/(j+1)', [1/(k+1)**2 for k in range(1, 11)], [1/(j+2) for j in range(10)]),
    ('pairs of Example 21, zeta=1/(j+1)', sorted([2.0**-i for i in range(1, 6)]+[2.0**-i*(1-1/(8*i)) for i in range(1, 6)], reverse=True), [1/(j+2) for j in range(10)])]:
    th, w = cells(build(b, zeta)); inf = 9
    for i in range(0, 10):
        for k in range(i+1, 10):
            x, y = b[i], b[k]; d = float(cd(x-y))
            fx = w/np.sin((x-th)/2)**2; fy = w/np.sin((y-th)/2)**2; D = np.abs(fx-fy).sum(); inf = min(inf, D)
            nx = w/cd(th-x)**2; ny = w/cd(th-y)**2
            for A in (2.0, 5.0, 40.0):
                N1 = nx[cd(th-x) < (A+1)*d].sum()+ny[cd(th-y) < (A+1)*d].sum()
                best1 = max(best1, D/(math.pi**2*N1+16*math.pi**3/A))
                M = max(nx[cd(th-x) < A*d].sum(), ny[cd(th-y) < A*d].sum())
                for z in (0.25, 0.05, 0.01, 0.001): best2 = max(best2, 4*M/(2*(A+1)**2/z*D+16*math.pi**2*z))
                rows += 1
    mn[name] = inf
say('  %d tests: max D_E/(pi^2 (N+N) + 16 pi^3/A) = %.4f, max 4N/(2(A+1)^2 D_E/zeta + 16 pi^2 zeta) = %.4f (both must be <= 1)' % (rows, best1, best2))
for n, v in mn.items(): say('   min D_E over the pairs of the first 10 points b_k, %s: %.4f' % (n, v))

say('(5) Remark 42: int_0^1 s/(1+s)^2 ds = log 2 - 1/2 = %.5f >= 1/8' % (math.log(2)-0.5))

say('(6) Example 21, second half: zeta_j = exp(-1/d_j)')
bs = sorted([2.0**-i for i in range(1, 300)]+[2.0**-i*(1-1/(8*i)) for i in range(1, 300)], reverse=True)
d = -np.diff(np.array(bs)); S = d*(2+np.log(16/d**2)+1/d)          # integral form of the sum in (5.x)
say('  integral form of the contribution of (b_{j+1}, b_j), j < %d: min %.4f (claim >= 1)' % (len(bs), S.min()))
for dd in (0.5, 0.25, 0.15):
    z = math.exp(-1/dd); t = dd/2; S = Lc = 0.0; n = 0
    while t > 2e-3*dd and n < 2*10**6: g = min(t/2, z*t*t/4); S += 2*g*math.log(1/g); Lc += 2*g; t -= g; n += 1
    say('   direct sum, d=%.2f, zeta=%.2e: %d gaps cover %.4f of %.4f, partial sum %.3f, largest gap/zeta %.4f' % (dd, z, 2*n, Lc, dd, S, (dd/2)**2/4))

say('(7) Section 11(b), one gap (r, r+L), map with slopes in [1/K, K], K = 3')
K = 3.0; n = 4*10**5
r = 10**rng.uniform(-3, -1, n); L = 10**rng.uniform(-3, -1, n); s0 = K**rng.uniform(-1, 1, n); s1 = K**rng.uniform(-1, 1, n)
say('  min N_F K^4/N_E = %.3f (must be >= 1)' % (I_gap(s0*r, s1*L)/I_gap(r, L)*K**4).min())
