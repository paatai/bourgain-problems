"""K_phi / E for families of spherical harmonics, own code (audit/nodal_adaptive.c, adaptive triangles).  AI-generated (Grok Build).
phi = sum_m Re(c_m (x+iy)^m) Qbar_l^m(z), Qbar_l^m(z) sin^m = fully normalised P_l^m.   E = l(l+1).
Families: random; Re(x+iy)^l + eps*random (l-fold zero at the poles opened: about l critical points in a disc of radius << E^{-1/2});
tesseral P_l^m cos(m t), m = l/2, + eps*random (about l^2/2 crossings opened); zonal + eps*sectorial; sums of two sectorial ones."""
import numpy as np, subprocess, time, sys
from numpy.polynomial import legendre as Lg
rng = np.random.default_rng(2026)
def run(l, c, tol=.12, depth=20):
    G = max(4, l//2); t = f"S {l} {G}\n" + "".join(f"{float(z.real)!r} {float(z.imag)!r}\n" for z in c)
    r = subprocess.run(["timeout", "900", "/tmp/aud257/nodal", str(tol), str(depth)], input=t, capture_output=True, text=True).stdout.split()
    return (float(r[0]), float(r[1]), int(r[2]), int(r[3])) if r else (np.nan,)*4
def rnd(l):
    c = np.sqrt(2)*(rng.normal(size=l+1) + 1j*rng.normal(size=l+1)); c[0] = rng.normal(); return c
def unit(l, m, ph=0.0): c = np.zeros(l+1, complex); c[m] = (1 if m == 0 else np.sqrt(2)*np.exp(1j*ph)); return c
t0 = time.time()
print("known: K <= 2 pi l(l-1) on the round sphere; random mean sqrt(2E(E-2)), i.e. K/E -> 1.414")
def show(name, l, cs, tol=.12):
    v = np.array([run(l, c, tol)[:4] for c in cs], float); E = l*(l+1)
    print("%-44s l=%4d E=%6d  K/E: mean %.4f max %.4f   K: mean %10.3f   L/sqrt(E): %.3f   (%.0f s)" % (name, l, E, v[:, 0].mean()/E, v[:, 0].max()/E, v[:, 0].mean(), v[:, 1].mean()/np.sqrt(E), time.time()-t0), flush=True)
c = rnd(20); a = run(20, c, .12); b = run(20, c, .04); print("tolerance test l=20: K = %.4f (tol .12), %.4f (tol .04);  L = %.4f, %.4f" % (a[0], b[0], a[1], b[1]))
for l, r in ((5, 40), (10, 40), (20, 20), (40, 10), (80, 4), (160, 1)): show("random", l, [rnd(l) for _ in range(r)])
for eps in (1e-2, 1e-5, 1e-9):
    for l, r in ((10, 6), (20, 4), (40, 3), (80, 2)): show("Re(x+iy)^l + %.0e random" % eps, l, [unit(l, l, .3) + eps*rnd(l) for _ in range(r)])
for eps in (1e-1, 1e-3):
    for l, r in ((10, 6), (20, 4), (40, 2), (80, 1)): show("tesseral m=l/2 + %.0e random" % eps, l, [unit(l, l//2, .3) + eps*rnd(l) for _ in range(r)])
for l in (10, 20, 40): show("tesseral m=l/2, limit pi*(crossings+2(m-1))+..", l, [unit(l, l//2, .3) + 1e-7*rnd(l)])
for eps in (1e-1, 1.0):
    for l in (10, 20, 40): show("zonal + %.1f sectorial" % eps, l, [unit(l, 0) + eps*unit(l, l, .3)])
