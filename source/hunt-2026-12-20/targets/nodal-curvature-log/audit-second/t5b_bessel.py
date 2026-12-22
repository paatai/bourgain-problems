#!/usr/bin/env python3
"""P257, second audit. Test 5b: control of Test 5 near the point of maximal vanishing order m. There phi is about (sqrtE r)^m/m!, below the rounding
error of the plane-wave sum when sqrtE r < m/4 (this gives false nodal lines in Test 5, first column, rows with pert = 0). Here phi is evaluated by its
Bessel series with only the terms |l| >= m, divided by J_m(sqrtE r) (same zeros, no cancellation). Total curvature = total turning of the nodal polylines."""
import numpy as np, contourpy
from scipy.special import jv
from t5_highorder import basis_high
def K_disc(E, R, v, par, m, Rad, nr=700):
    a = np.arctan2([p[1] for p in R], [p[0] for p in R]); sE = np.sqrt(E)
    ls = np.arange(m, m+400, 2)
    # sum v_k cos(k.x) = sum_l i^l J_l(sE r) sum_k v_k e^{il(alpha-a_k)}, l even; sin: l odd
    co = np.array([(v*np.cos(l*a)).sum() for l in ls]); si = np.array([(v*np.sin(l*a)).sum() for l in ls])
    r = np.linspace(.01*Rad, Rad, nr); na = 24*m+1; al = np.linspace(0, 2*np.pi, na)
    J = np.array([jv(l, sE*r) for l in ls]); J0 = np.maximum(np.abs(jv(m, sE*r)), 1e-280)
    rat = J/J0; sg = np.where(((ls-m)//2) % 2 == 0, 1., -1.)
    if np.any(~np.isfinite(rat)): rat[~np.isfinite(rat)] = 0
    w = 1/np.maximum(1, np.abs(rat).max(0))
    f = ((sg*co)[:, None]*rat*w).T @ np.cos(np.outer(ls, al)) + ((sg*si)[:, None]*rat*w).T @ np.sin(np.outer(ls, al))
    K = np.zeros(2); cnt = 0
    for q in contourpy.contour_generator(al, r, f).lines(0.0):
        x = q[:, 1]*np.cos(q[:, 0]); y = q[:, 1]*np.sin(q[:, 0]); z = x+1j*y; z = z[np.concatenate([[True], np.abs(np.diff(z)) > 1e-12*Rad])]
        if len(z) < 3: continue
        t = np.abs(np.angle(np.diff(z)[1:]/np.diff(z)[:-1])); K[1] += t.sum(); K[0] += t[np.abs(z[1:-1]) < Rad/2].sum(); cnt += 1
    return K, cnt
if __name__ == "__main__":
    print("    E  kind  order m   K in |x| < R for R = 0.5 and 1 times m/sqrtE (random waves)   polylines")
    for E in [325, 1105, 5525, 27625]:
        R, hi = basis_high(E)
        for par, name in ((0, "even"), (1, "odd")):
            m, v = hi[par]; Rad = m/np.sqrt(E); K, c = K_disc(E, R, v, par, m, Rad)
            print(f"{E:6d}  {name:5s} {m:5d}   {K[0]:9.2f} ({E*np.pi*Rad**2/4*.1125:7.2f})   {K[1]:9.2f} ({E*np.pi*Rad**2*.1125:7.2f})   {c}", flush=True)
