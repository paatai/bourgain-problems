"""Families 'geom' (one critical point per scale) and 'multi' (multiple critical points at several scales) of Section 10.1 of CONSTRUCTOR.md,
recomputed with my own integrator (nodal_adaptive.c).  AI-generated (Grok Build).
f' = prod (z - zeta_j),  u = Re(e^{i th}(f - f(b))),  b close to the innermost critical point.  Roots of f - f(b) with 60 digits (mpmath)."""
import numpy as np, mpmath as mp, time
from local_search import ratio
rng = np.random.default_rng(909); mp.mp.dps = 60
def rdisc(R=1.): return R*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
def solve(z, b):
    p = [mp.mpc(1)]
    for q in z:
        q = mp.mpc(complex(q)); p = [x - q*y for x, y in zip(p + [mp.mpc(0)], [mp.mpc(0)] + p)]
    n = len(p) - 1; P = [c/(n - i + 1) for i, c in enumerate(p)] + [mp.mpc(0)]; P[-1] = -mp.polyval(P, mp.mpc(complex(b)))
    P = [c/P[0] for c in P]; return np.array([complex(x) for x in mp.polyroots(P, maxsteps=400, extraprec=400)])
t0 = time.time(); print("family     n   max K/(1+N+n log(2+n))   max K/(pi n)")
for n, d in ((6, 6.), (10, 4.), (15, 3.), (20, 2.), (30, 1.4), (40, 1.)):
    v = []
    for _ in range(6):
        z = .9*10**(-d*np.arange(n)/n)*np.exp(2j*np.pi*rng.random(n)); xi = solve(z, z[-1]*(1 + rdisc())); v.append(ratio(xi, 0.0, 2*np.pi*rng.random(), .12, 24, n))
    print("geom    %4d   %.4f                  %.3f    (%.0f s)" % (n, max(x[0] for x in v), max(x[1] for x in v)/np.pi/n, time.time()-t0), flush=True)
for m, L, q in ((2, 4, .1), (3, 3, .15), (5, 3, .3), (8, 3, .4), (12, 2, .3), (20, 2, .5)):
    v = []
    for _ in range(6):
        z = np.concatenate([np.full(m, .9*q**l*np.exp(2j*np.pi*rng.random())) for l in range(L)]); xi = solve(z, z[-1]*(1 + .5*rdisc())); v.append(ratio(xi, 0.0, 2*np.pi*rng.random(), .12, 24, len(z)))
    print("multi   %4d   %.4f                  %.3f    (%.0f s)" % (len(z), max(x[0] for x in v), max(x[1] for x in v)/np.pi/len(z), time.time()-t0), flush=True)
