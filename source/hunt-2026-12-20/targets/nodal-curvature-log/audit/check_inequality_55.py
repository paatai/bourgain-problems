"""Inequalities (5.4) and (5.5) of CONSTRUCTOR.md, harmonic model (s = 0), tested pointwise.  AI-generated (Grok Build).
At a point z with g != 0 the nodal line of Re(e^{i th} f) can have any direction tau = i|g|/g, so z and arg g are both random.
All derivatives along the line are central differences of the functions themselves; no formula of the text is used for them.
g'/g = W = sum 1/(z - zeta_j) + h,  h = h0 + h1 (z - z0),  P = g/W,  A(P) = arctan(Im P/|Re P|),  chi = chi_0(|W|^2/S)."""
import numpy as np
rng = np.random.default_rng(2024); d = 1/100
def conf(kind, n):
    e = np.exp(2j*np.pi*rng.random(n))
    if kind == 0: return 2*np.sqrt(rng.random(n))*e
    if kind == 1: return .4 + 10**rng.uniform(-5, -1)*np.sqrt(rng.random(n))*e                   # one tight cluster
    if kind == 2: return 1.9*10**(-5*rng.random(n))*e                                              # all scales
    if kind == 3: m = max(1, n//5); return (1.4*np.sqrt(rng.random(m))*np.exp(2j*np.pi*rng.random(m)))[rng.integers(m, size=n)]   # multiple points
    B = np.array([0j]); q = rng.uniform(.02, .3)
    while len(B) < n: B = np.concatenate([B*q - 1, B*q + 1])
    return .7*B[:n]
def quantities(z, zeta, h0, h1, z0, H):
    a = 1/(z[:, None] - zeta[None, :]); m = np.abs(a); W = a.sum(1) + h0 + h1*(z - z0); S0 = (m**2).sum(1); return a, m, W, S0, S0 + H
chi0 = lambda x: np.clip(4*x - 1, 0, 1)
def Afun(P): return np.arctan2(P.imag, np.abs(P.real))
tot = nG = nB = 0; w54 = w55 = -1e9; tight = []
for trial in range(4000):
    n = int(rng.integers(1, 70)); zeta = conf(trial % 5, n); n = len(zeta); H = max(1., n)*10**(rng.choice([0, 0, 1, 2])*rng.random())
    k = 40; z = np.concatenate([1.24*np.sqrt(rng.random(k))*np.exp(2j*np.pi*rng.random(k)), zeta[rng.integers(n, size=k)] + 10**(-6*rng.random(k))*np.exp(2j*np.pi*rng.random(k))])
    z = z[(np.abs(z) < 1.25) & (np.abs(z[:, None] - zeta[None, :]).min(1) > 1e-9)]
    if not len(z): continue
    h1 = .4*H*rng.random()*np.exp(6.283j*rng.random())
    if rng.random() < .5:                                    # put a zero of W near one of the points, if |h| <= H allows it
        t = -(1/(z[0] - zeta)).sum(); h0 = t*(1 + 10**rng.uniform(-6, 0)*np.exp(6.283j*rng.random())) if abs(t) < .55*H else .5*H*rng.random()*np.exp(6.283j*rng.random())
        j = np.arange(len(z)); z = np.concatenate([z, z[0] + 10**(-5*rng.random(30))*np.exp(6.283j*rng.random(30))]); z = z[(np.abs(z) < 1.25) & (np.abs(z[:, None] - zeta[None, :]).min(1) > 1e-9)]
    else: h0 = .55*H*rng.random()*np.exp(6.283j*rng.random())
    z0 = z[0]; a, m, W, S0, S = quantities(z, zeta, h0, h1, z0, H); rho = 1/(np.abs(W) + np.sqrt(S)); A1 = m.sum(1) + H
    D = np.abs(zeta[:, None] - zeta[None, :]); T = np.einsum('ij,jk,ik->i', m**2, D, m**2); Q = (T + H*S0)/A1 + H
    bad = (Q >= d*S0) & (np.abs(W)**2 <= 2*S); Wp = -(a**2).sum(1) + h1; Yp = -Wp/W**2
    tau = np.exp(2j*np.pi*rng.random(len(z))); e = 2e-6*rho
    def side(s):                                             # g(z + s e tau) = i/tau * exp(int W), int by the exact logarithms
        zz = z + s*e*tau; _, _, Wz, _, Sz = quantities(zz, zeta, h0, h1, z0, H)
        lg = np.log1p(s*(e*tau)[:, None]*a).sum(1) + h0*s*e*tau + h1*((zz - z0)**2 - (z - z0)**2)/2
        g = 1j/tau*np.exp(1j*lg.imag); P = g/Wz; return lg.imag, Afun(P), chi0(np.abs(Wz)**2/Sz), P
    f1, A1p, c1, P1 = side(1.); f0, A0p, c0, P0 = side(-1.)
    dF = (f1 - f0)/(2*e); dA = (A1p - A0p)/(2*e); dAc = (c1*A1p - c0*A0p)/(2*e)
    kink = P1.real*P0.real <= 0                              # the difference quotient straddles the fold Re P = 0
    r54 = ((1 + Yp.real)*np.abs(dF) - np.abs(W)*np.abs(Yp.imag) - dA)*rho
    sm = (np.abs(W) > 1e-3*np.sqrt(S)) & ~kink; w54 = max(w54, r54[sm].max(initial=-9))
    r55 = (.5*np.abs(dF) - dAc - np.where(bad, 25/rho, np.abs(W)*np.abs(Yp.imag)))*rho; r55 = r55[~kink]
    w55 = max(w55, r55.max(initial=-9)); tot += len(z); nB += int(bad.sum()); nG += int((~bad).sum()); tight.append(np.quantile(r55, .99) if len(r55) else -9)
print("points %d, in the good set %d, in the bad set %d" % (tot, nG, nB))
print("(5.4): max of rho*(right side - left side) = %.2e  (<= 0 up to the error of the difference quotients, below 1e-4; there is equality for suitable signs, so 0 is attained)" % w54)
print("(5.5): max of rho*(left side - right side) = %.2e  (must be <= 0 up to the same error)" % w55)
