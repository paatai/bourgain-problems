"""Tests of global_torus_metric.py.  AI-generated (Grok Build).
(a) K_g, K_flat and length of the level curve cos x + cos y + c = 0 in the metric rho|dx|^2: marching squares against direct quadrature.
(b) convergence of the Galerkin method: eigenvalues and K_g for NB = 14 and NB = 20."""
import sys, numpy as np
src = open('global_torus_metric.py').read().split("res = []")[0]
def load(nb, emax):
    sys.argv = ['x', str(nb), str(emax)]; G = {}; exec(src, G); return G
def psi_grad(x, y):
    r = 1 + .3*np.cos(2*x+y) + .3*np.sin(x-3*y) + .25*np.cos(y)
    return (-.6*np.sin(2*x+y) + .3*np.cos(x-3*y))/(2*r), (-.3*np.sin(2*x+y) - .9*np.cos(x-3*y) - .25*np.sin(y))/(2*r)
def direct(c0, m=400001):
    x0 = np.pi if c0 > 0 else 0.0; a = 2*np.pi*(np.arange(m)+.5)/m; R = np.full(m, 1.0)
    for _ in range(80):
        x = x0 + R*np.cos(a); y = x0 + R*np.sin(a); F = np.cos(x) + np.cos(y) + c0; dF = -np.sin(x)*np.cos(a) - np.sin(y)*np.sin(a); R = R - np.clip(F/dF, -.2, .2)
    x = x0 + R*np.cos(a); y = x0 + R*np.sin(a); gx, gy = -np.sin(x), -np.sin(y); G = np.hypot(gx, gy); nx, ny = gx/G, gy/G
    tx, ty = np.roll(x, -1)-x, np.roll(y, -1)-y; dl = np.hypot(tx, ty); th = np.arctan2(ny, nx); d = np.angle(np.exp(1j*(np.roll(th, -1)-th)))
    p1, p2 = psi_grad(x, y); return np.abs(d*np.sign(tx*ny - ty*nx) - (p1*nx + p2*ny)*dl).sum(), np.abs(d).sum(), dl.sum()
G = load(14, 60)
for c0 in (.5, 1.2, 1.9, -.3, -.7, -1.5):
    n, idx = G['n'], G['idx']; c = np.zeros(n, complex); c[idx[(1, 0)]] = c[idx[(-1, 0)]] = .5; c[idx[(0, 1)]] = c[idx[(0, -1)]] = .5; c[idx[(0, 0)]] = c0
    print("c=%5.2f   marching squares: K_g %.5f K_flat %.5f L %.5f    direct: %.5f %.5f %.5f" % ((c0,) + G['curv'](c)[:3] + direct(c0)))
G2 = load(20, 60); a, b = G['w'], G2['w']; print("eigenvalues up to 60: %d and %d, max |difference| %.2e" % (len(a), len(b), np.abs(a - b[:len(a)]).max()))
d = []
for q in range(0, len(a), 9):
    if min(abs(a[q]-a[q-1]) if q else 1, abs(a[q+1]-a[q]) if q+1 < len(a) else 1) < 1e-3: continue
    d.append((a[q], G['curv'](G['C'][:, q])[0], G2['curv'](G2['C'][:, q])[0]))
d = np.array(d); print("K_g for %d eigenfunctions, NB=14 against NB=20: max relative difference %.2e" % (len(d), np.max(np.abs(d[:, 1]-d[:, 2])/np.maximum(d[:, 2], 1))))
