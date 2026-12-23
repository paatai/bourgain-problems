#!/usr/bin/env python3
"""Audit: adversarial numerical search for a counterexample to the theorem of CONSTRUCTOR.md.
Minimise L(E; f) over E and over real trigonometric polynomials f of degree <= d with mean 0 and
int f^2 = rho^2 fixed, by Nelder-Mead with common random numbers.  No rigour.
usage: search_small.py K d rho starts seconds   (search_small.c compiled to libs.so in the current folder)"""
import sys, ctypes, time, numpy as np
from scipy.optimize import minimize
K, d = int(sys.argv[1]), int(sys.argv[2]); rho = float(sys.argv[3]); starts = int(sys.argv[4]); tmax = float(sys.argv[5])
lib = ctypes.CDLL('./libs.so')
lib.lyap.restype = ctypes.c_double
dp = ctypes.POINTER(ctypes.c_double)
def prep(N, seed): lib.prepare(K, ctypes.c_long(N), ctypes.c_uint64(seed))
def coef(v):
    w = np.asarray(v[:2*d], float); w = w * rho * np.sqrt(2) / np.linalg.norm(w)
    return np.ascontiguousarray(w[:d]), np.ascontiguousarray(w[d:])
def L(v):
    a, b = coef(v)
    return lib.lyap(d, a.ctypes.data_as(dp), b.ctypes.data_as(dp), ctypes.c_double(v[2*d]))
rng = np.random.default_rng(1); t0 = time.time(); best = []
for s in range(starts):
    if time.time() - t0 > tmax: break
    prep(300000, 100 + s)
    # coarse: random f, energies on a grid
    cand = min(((L(np.append(v, E)), tuple(np.append(v, E))) for v in rng.normal(size=(12, 2*d)) for E in rng.uniform(-2.2, 2.2, 6)), key=lambda z: z[0])
    r = minimize(L, np.array(cand[1]), method='Nelder-Mead', options=dict(maxfev=400*(2*d+1), xatol=1e-4, fatol=1e-7, initial_simplex=None, adaptive=True))
    prep(1000000, 999)
    r2 = minimize(L, r.x, method='Nelder-Mead', options=dict(maxfev=120*(2*d+1), xatol=1e-5, fatol=1e-8, adaptive=True))
    prep(20000000, 12345)
    val = L(r2.x); a, b = coef(r2.x)
    best.append((val, r2.x[2*d], a, b))
    print(f"start {s}: L = {val:.6f} at E = {r2.x[2*d]:.4f}, a = {np.round(a,4)}, b = {np.round(b,4)}", flush=True)
best.sort(key=lambda z: z[0])
print(f"K={K} degree<={d} rho={rho}: smallest L found = {best[0][0]:.6f}")
