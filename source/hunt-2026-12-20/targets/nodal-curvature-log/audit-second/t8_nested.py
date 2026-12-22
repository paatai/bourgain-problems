#!/usr/bin/env python3
"""P257, second audit. Test 8 (after the first verdict): the hardest family of the first audit, nested clusters: f = prod (z - xi_j), m = 2^k zeros in a binary
tree, half-distance s_l = 0.3 * 12^{-l} at level l, random directions. Mean over theta of the total curvature of {Re(e^{i theta} f) = 0} in D_1
= (1/pi) int_{D_1} |Im(b' conj(b)/b)| dA, b = f'/f, computed region by region (annular region of each node, disc around each leaf) with
log-polar sampling. My asymptotic value: each node with 2M zeros below it has 2M hyperbola branches, each turns by pi/2; so K = (pi/2) m log_2 m."""
import numpy as np
rng = np.random.default_rng(5)
q, s0 = 1/12, 0.3
def tree(k):
    lev = [np.zeros(1, complex)]
    for l in range(k):
        c = lev[-1]; o = s0*q**l*np.exp(2j*np.pi*rng.random(len(c)))
        lev.append(np.stack([c+o, c-o], 1).ravel())
    return lev
def G(z, xi):
    out = np.empty(len(z))
    for i in range(0, len(z), 1000):
        d = 1/(z[i:i+1000, None]-xi[None, :]); b = d.sum(1); out[i:i+1000] = np.abs((-(d*d).sum(1)*np.conj(b)/b).imag)
    return out
def annulus(c, r0, r1, xi, excl, rex, ns):
    """int over r0 < |z-c| < r1 minus discs D(excl, rex)"""
    u = np.log(r0)+(np.log(r1)-np.log(r0))*rng.random(ns); d = np.exp(u); z = c+d*np.exp(2j*np.pi*rng.random(ns))
    ok = np.ones(ns, bool)
    for e in excl: ok &= np.abs(z-e) > rex
    v = np.zeros(ns); v[ok] = G(z[ok], xi)*d[ok]**2
    return v.mean()*2*np.pi*(np.log(r1)-np.log(r0))
print("  k     m   mean K     K/(m log2 m) (theory pi/2 = 1.571)   N        K/(1+N+n log(2+n))   K/((1+N)log(2+N))")
for k in range(1, 9):
    T = tree(k); xi = T[-1]; m = len(xi); tot = 0
    for l in range(k):
        idx = rng.choice(len(T[l]), min(len(T[l]), 6), replace=False); s = s0*q**l; R = min(1.0, s*12**.5); vals = []
        for i in idx:
            c = T[l][i]; ch = T[l+1][2*i:2*i+2]; rr = s*q*12**.5
            # near the children: annuli around each child up to s/2; rest: around c
            a = sum(annulus(e, rr, .7*s, xi, [], 0, 6000) for e in ch); b = annulus(c, 1e-3*s, R, xi, ch, .7*s, 12000)
            vals.append(a+b)
        tot += np.mean(vals)*len(T[l])
    s = s0*q**(k-1); idx = rng.choice(m, min(m, 6), replace=False)
    tot += m*np.mean([annulus(xi[i], 1e-5*s, s*q*12**.5, xi, [], 0, 4000) for i in idx])
    K = tot/np.pi; t = np.exp(2j*np.pi*np.arange(720)/720); n = m-1
    N = np.log(np.abs(8*t[:, None]-xi)).sum(1).max()-np.log(np.abs(t[:, None]-xi)).sum(1).max()
    print(f"{k:3d} {m:5d} {K:10.2f}   {K/(m*k):8.4f} {N:28.2f} {K/(1+N+n*np.log(2+n)):16.3f} {K/((1+N)*np.log(2+N)):18.3f}", flush=True)
lim = np.pi/2/np.log(2); print("limits for k -> infinity:", lim, lim/np.log(8/np.sqrt(1.09)))
