#!/usr/bin/env python3
"""P257, second audit. Test 7: Proposition 4 (the logarithm is necessary). f = e^{C5 n z} prod (z - xi_j), xi_j = square grid in D_{1/4}.
Mean over theta of the total curvature of {Re e^{i theta} f = 0} in D_1 = (1/pi) int_{D_1} |Im(b' bbar/b)| dA, b = f'/f.
Exact (up to sampling) evaluation: discs |z - xi_j| < t/2 in log-polar coordinates, the rest of D_1 by a midpoint rule.
Expected from the proof: at least (3/(4 pi)) n log n = 0.2387 n log n for large n. Also N <= 8 C5 n + n log 9 + log 2."""
import numpy as np
rng = np.random.default_rng(0)
def run(n0, C5):
    t = np.sqrt(np.pi/16/n0); m = int(0.25/t)+1
    X, Y = np.meshgrid(np.arange(-m, m+1), np.arange(-m, m+1)); xi = (t*(X+1j*Y)).ravel(); xi = xi[np.abs(xi) < 0.25]; n = len(xi)
    def G(z):
        out = np.empty(len(z))
        for k in range(0, len(z), 2000):
            d = 1/(z[k:k+2000, None]-xi[None, :]); b = C5*n+d.sum(1); bp = -(d*d).sum(1); out[k:k+2000] = np.abs((bp*np.conj(b)/b).imag)
        return out
    js = rng.choice(n, min(n, 60), replace=False)
    u = (np.arange(48)+.5)/48; lo, hi = np.log(1e-3/(C5*n)), np.log(t/2)
    ld = lo+(hi-lo)*u; al = 2*np.pi*(np.arange(48)+.5)/48
    LD, AL = np.meshgrid(ld, al); d = np.exp(LD).ravel()
    near = np.mean([(G(xi[j]+d*np.exp(1j*AL.ravel()))*d*d).mean()*(hi-lo)*2*np.pi for j in js])*n
    pts = np.sqrt(rng.random(60000))*np.exp(2j*np.pi*rng.random(60000))
    dist = np.array([np.abs(p-xi).min() for p in pts]) if n < 3000 else np.min(np.abs(pts[:, None]-xi[None, :]), 1) if n*60000 < 1e8 else None
    if dist is None:
        g = np.round(pts/t); dist = np.where(np.abs(t*(np.round(pts.real/t)+1j*np.round(pts.imag/t))) < .25, np.abs(pts-t*(np.round(pts.real/t)+1j*np.round(pts.imag/t))), 9)
    q = pts[dist >= t/2]
    q = q[:6000]; far = np.pi*np.mean(dist >= t/2)*G(q).mean()
    mean = (near+far)/np.pi; N = 8*C5*n+n*np.log(9)+np.log(2)
    print(f"C5={C5:5.1f} n={n:6d}  mean K = {mean:12.1f}   mean K/(n log n) = {mean/(n*np.log(n)):.4f}   mean K/n = {mean/n:8.3f}   mean K/((1+N)log(2+N)) >= {mean/((1+N)*np.log(2+N)):.5f}", flush=True)
for C5 in (3.0, 20.0):
    for n0 in (30, 120, 500, 2000, 8000, 30000):
        run(n0, C5)
