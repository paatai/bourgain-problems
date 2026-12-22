#!/usr/bin/env python3
"""P257, second audit. Test 5: torus eigenfunctions with the highest possible vanishing order at 0 (hard case for the global part:
N and n are large near 0), exact and slightly perturbed inside the eigenspace. Printed: vanishing order m at 0, K/E, L/sqrtE,
and the part of K inside discs |x| < R around 0 for several R (in units of m/sqrtE)."""
import numpy as np, scipy.linalg as sl, contourpy
from t2_torus import reps, evaluate
rng = np.random.default_rng(3)
def basis_high(E):
    R = reps(E); n = len(R)
    a = np.arctan2([p[1] for p in R], [p[0] for p in R])
    # phi = sum c cos(k.x) + s sin(k.x) = sum over l of i^l J_l(sqrtE r) e^{il alpha} * hat(l): vanishing order >= m iff the angular Fourier
    # coefficients of the measure vanish for |l| < m.  cos-part: even l, sin-part: odd l.
    out = []
    for par in (0, 1):
        ls = np.arange(par, 4*n, 2)
        best = None
        for q in range(1, len(ls)):
            rows = []
            for l in ls[:q]:
                rows.append(np.cos(l*a)); 
                if l: rows.append(np.sin(l*a))
            A = np.array(rows)
            if np.linalg.matrix_rank(A, tol=1e-9) == n: break
            best = (ls[q], sl.null_space(A, rcond=1e-10)[:, 0])
        out.append(best)
    return R, out
def Kparts(R, c, s, M, radii):
    g = np.linspace(-np.pi, np.pi, M+1); h = g[1]-g[0]; f = 0
    for (a, b), cc, ss in zip(R, c, s): f = f + np.real((cc-1j*ss)*np.outer(np.exp(1j*a*g), np.exp(1j*b*g)))
    K = L = 0; part = np.zeros(len(radii))
    for q in contourpy.contour_generator(g, g, f.T).lines(0.0):
        x, y = q[:, 0].copy(), q[:, 1].copy()
        for _ in range(2):
            v = evaluate(R, c, s, x, y); n2 = v[1]**2+v[2]**2; st = v[0]/np.maximum(n2, 1e-300); fac = np.minimum(1, h/np.maximum(np.abs(st)*np.sqrt(n2), 1e-300))
            x, y = x-fac*st*v[1], y-fac*st*v[2]
        l = np.hypot(np.diff(x), np.diff(y)); mx, my = (x[1:]+x[:-1])/2, (y[1:]+y[:-1])/2
        _, fx, fy, fxx, fxy, fyy = evaluate(R, c, s, mx, my)
        k = np.abs(fxx*fy**2-2*fxy*fx*fy+fyy*fx**2)/np.maximum(fx**2+fy**2, 1e-300)**1.5
        k = np.minimum(k, 1/h)
        K += (k*l).sum(); L += l.sum()
        for i, r in enumerate(radii): part[i] += (k*l)[np.hypot(mx, my) < r].sum()
    return K, L, part
if __name__ != "__main__": E_LIST = []
else: E_LIST = [325, 1105, 5525, 27625]
if E_LIST: print("    E  dim/2  kind     order m   pert      K/E    L/sqrtE   K in |x|<R, R = (0.5, 1, 2, 4) m/sqrtE   (random waves: K/E about 4.44, K in the disc: E*pi R^2*0.1125)")
for E in E_LIST:
    R, hi = basis_high(E)
    M = int(min(4200, 40*np.sqrt(E)))
    for par, name in ((0, "even"), (1, "odd")):
        m, v = hi[par]
        for pert in (0, 1e-3, 1e-1):
            c, s = (v.copy(), 0*v) if par == 0 else (0*v, v.copy())
            z1, z2 = rng.normal(size=len(v)), rng.normal(size=len(v)); nn = np.sqrt((z1**2+z2**2).sum())
            c, s = c + pert*z1/nn, s + pert*z2/nn
            rad = np.array([.5, 1, 2, 4])*m/np.sqrt(E)
            K, L, part = Kparts(R, c, s, M, rad)
            print(f"{E:6d} {len(R):4d}  {name:5s} {m:7d} {pert:9.0e} {K/E:9.4f} {L/np.sqrt(E):9.3f}   ", " ".join(f"{p:8.2f}({E*np.pi*r*r*0.1125:7.2f})" for p, r in zip(part, rad)), flush=True)
