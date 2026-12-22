"""Pointwise test of Section 4 of the paper (papers/p257-total-curvature-nodal-lines-linear-bound.tex).  AI-generated (Grok Build).
Own code; it does not use the author's scripts.  At a point z with g != 0 the direction tau = i|g|/g is random (every direction occurs for a suitable
phase of f).  g = e^s F,  F'/F = W = sum 1/(z - zeta_j) + h,  h affine with |h| + |h'| <= H,  s = c1 (z' - z) + c2 conj(z' - z)  (so ds and dbar s are arbitrary).
S = sum|a_j|^2 + H,  A = sum|a_j| + H,  Q = (T + H S)/A + H,  B = {Q >= S/100, |W|^2 <= 2S},  G = the rest,  rho = 1/(|W| + sqrt S),
X = g/W,  theta(X) = arctan(Im X/|Re X|),  chi = chi_0(|W|^2/S).  All derivatives along tau are central differences of the functions themselves.
 1. (3.8): on G |W|^2 >= 3S/4 and 1 + Re Y' >= 1/2; on B |W|^2 <= 2S, S <= 100 Q     2. (4.7)     3. (4.8), with the term 16/rho on B
 4. |grad chi| <= 10 sqrt S     5. Lemma 11(a): |grad rho| <= 2     6. Lemma 11(c): Q(z') >= Q(z)/4 and rho(z)/2 <= rho(z') <= 3 rho(z)/2 for |z' - z| <= rho(z)/4"""
import numpy as np
rng = np.random.default_rng(161616); chi0 = lambda x: np.clip(4*x - 1, 0, 1); theta = lambda X: np.arctan2(X.imag, np.abs(X.real)); ph = lambda k: np.exp(2j*np.pi*rng.random(k))
def conf(kind, n):
    if kind == 0: return 2*np.sqrt(rng.random(n))*ph(n)
    if kind == 1: return .4 + 10**rng.uniform(-5, -1)*np.sqrt(rng.random(n))*ph(n)
    if kind == 2: return 1.9*10**(-5*rng.random(n))*ph(n)
    if kind == 3: m = max(1, n//5); return (1.4*np.sqrt(rng.random(m))*ph(m))[rng.integers(m, size=n)]
    B = np.array([0j]); q = rng.uniform(.02, .3)
    while len(B) < n: B = np.concatenate([B*q - 1, B*q + 1])
    return .7*B[:n]
def fields(z, zeta, h0, h1, z0, H):
    a = 1/(z[:, None] - zeta[None, :]); m = np.abs(a); W = a.sum(1) + h0 + h1*(z - z0); S = (m**2).sum(1) + H; A = m.sum(1) + H
    T = np.einsum('ij,jk,ik->i', m**2, np.abs(zeta[:, None] - zeta[None, :]), m**2); return a, W, S, A, (T + H*S)/A + H
tot = nB = 0; good = [9., 9.]; badm = [0., 0.]; w47 = w48 = -9.; gc = gr = 0.; c11 = [9., 9., 0.]; margin = -9.
for trial in range(6000):
    n = int(rng.integers(1, 70)); zeta = conf(trial % 5, n); H = max(1., n)*10**(rng.choice([0, 0, 1, 2])*rng.random()); k = 40
    z = np.concatenate([1.24*np.sqrt(rng.random(k))*ph(k), zeta[rng.integers(n, size=k)] + 10**(-6*rng.random(k))*ph(k)]); h1 = .4*H*rng.random()*ph(1)[0]
    if rng.random() < .5:                                                 # a zero of W near one of the points, if |h| <= H allows it
        t = -(1/(z[0] - zeta)).sum(); h0 = t*(1 + 10**rng.uniform(-6, 0)*ph(1)[0]) if abs(t) < .55*H else .5*H*rng.random()*ph(1)[0]; z = np.concatenate([z, z[0] + 10**(-5*rng.random(30))*ph(30)])
    else: h0 = .55*H*rng.random()*ph(1)[0]
    z0 = z[0]; h1 = h1 if abs(h0) + 3.8*abs(h1) <= H else h1*max(0, H - abs(h0))/(3.8*abs(h1))      # |h0| + 2.8|h1| + |h1| <= H, so |h| + |h'| <= H on D_{3/2}
    z = z[(np.abs(z) < 1.25) & (np.abs(z[:, None] - zeta[None, :]).min(1) > 1e-9)]
    if not len(z): continue
    a, W, S, A, Q = fields(z, zeta, h0, h1, z0, H); rho = 1/(np.abs(W) + np.sqrt(S)); bad = (Q >= S/100) & (np.abs(W)**2 <= 2*S); Wp = -(a**2).sum(1) + h1; Yp = -Wp/W**2
    if (~bad).any(): good = [min(good[0], (np.abs(W)**2/S)[~bad].min()), min(good[1], (1 + Yp.real)[~bad].min())]
    if bad.any(): badm = [max(badm[0], (np.abs(W)**2/S)[bad].max()), max(badm[1], (S/Q)[bad].max())]
    tau = ph(len(z)); e = 2e-6*rho; size = 10**rng.uniform(-3, 2, len(z))*(rng.random(len(z)) < .7); c1 = size*rng.random(len(z))*ph(len(z)); c2 = size*rng.random(len(z))*ph(len(z)); ds = np.abs(c1) + np.abs(c2)
    def side(sg, dirn):
        zz = z + sg*e*dirn; _, Wz, Sz, _, _ = fields(zz, zeta, h0, h1, z0, H); lF = np.log1p(sg*(e*dirn)[:, None]*a).sum(1) + h0*sg*e*dirn + h1*((zz - z0)**2 - (z - z0)**2)/2
        g = 1j/tau*np.exp(1j*(lF + c1*sg*e*dirn + c2*np.conj(sg*e*dirn)).imag); X = g/Wz; return lF.imag, theta(X), chi0(np.abs(Wz)**2/Sz), X, 1/(np.abs(Wz) + np.sqrt(Sz))
    f1, t1, x1, X1, r1 = side(1., tau); f0, t0, x0, X0, r0 = side(-1., tau); _, _, y1, _, q1 = side(1., 1j*tau); _, _, y0, _, q0 = side(-1., 1j*tau)
    dF = (f1 - f0)/(2*e); ok = X1.real*X0.real > 0; sm = ok & (np.abs(W) > 1e-3*np.sqrt(S)); w = np.abs(W)*np.abs(Yp.imag)          # ok: the difference quotient does not straddle the fold Re X = 0
    w47 = max(w47, (((1 + Yp.real)*np.abs(dF) - w - ds - (t1 - t0)/(2*e))*rho/(1 + ds*rho))[sm].max(initial=-9))
    r48 = (.5*np.abs(dF) - (x1*t1 - x0*t0)/(2*e) - ds - np.where(bad, 16/rho, w))*rho/(1 + ds*rho); w48 = max(w48, r48[ok].max(initial=-9)); margin = max(margin, r48[ok & bad].max(initial=-9))
    gc = max(gc, (np.hypot(x1 - x0, y1 - y0)/(2*e)/np.sqrt(S)).max()); gr = max(gr, (np.hypot(r1 - r0, q1 - q0)/(2*e)).max())
    zz = z + .25*rho*np.sqrt(rng.random(len(z)))*ph(len(z)); _, W2, S2, _, Q2 = fields(zz, zeta, h0, h1, z0, H); rr = 1/(np.abs(W2) + np.sqrt(S2))/rho; c11 = [min(c11[0], (Q2/Q).min()), min(c11[1], rr.min()), max(c11[2], rr.max())]
    tot += len(z); nB += int(bad.sum())
print("points %d, of them %d in B" % (tot, nB))
print("1. (3.8): on G min |W|^2/S = %.4f (>= .75), min 1 + Re Y' = %.4f (>= .5);  on B max |W|^2/S = %.4f (<= 2), max S/Q = %.2f (<= 100)" % (*good, *badm))
print("2. (4.7): max of rho (right - left)/(1 + rho|grad s|) = %.1e  (<= 0 up to the error of the difference quotients, about 1e-4; equality is possible)" % w47)
print("3. (4.8): max of rho (left - right)/(1 + rho|grad s|) = %.1e;  on B alone %.2f" % (w48, margin))
print("4. max |grad chi|/sqrt S = %.3f (<= 10)   5. max |grad rho| = %.4f (<= 2)   6. min Q(z')/Q(z) = %.3f (>= .25), rho(z')/rho(z) in [%.3f, %.3f]" % (gc, gr, *c11))
