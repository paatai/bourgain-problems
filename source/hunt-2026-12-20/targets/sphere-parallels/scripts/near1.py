"""Scaling limit rho -> 1 (m -> 0) of the small-prime integrand J = 2v0 - kappa - vM + vK + zeta, t <= m.
Variables: u = rho/t (fast, enters via frac(u)), s = m/t >= 1 (slow)."""
from math import floor
import numpy as np
def fl(z): return floor(z + 1e-12)
def J(u, s, nsig=400):
    v0 = fl(2*u + 4*s) - fl(u + 2*s) - fl(2*s)
    vM = fl(2*u + 2*s) - fl(s) - fl(u + s)
    vK = fl(2*s) + fl(2*u + 2*s) - fl(u) + fl(u + 0.5) - 2*fl(u + 2*s + 0.5)
    # kappa: min over sigma in [0, s] -- breakpoints
    bps = {0.0, s}
    for j in range(-2, int(4*s + 2*u) + 4):
        for b in ((2*u + 4*s - j)/2, j, u + 2*s - j, (2*s - j)/2):
            if 0 <= b <= s: bps.add(b)
    bps = sorted(bps)
    kap = min(fl(2*u + 4*s - 2*sg) - fl(sg) - fl(u + 2*s - sg) - fl(2*s - 2*sg)
              for sg in [(a+b)/2 for a, b in zip(bps, bps[1:])])
    # zeta: max over psi in [0, 2s]
    bps = {0.0, 2*s}
    for j in range(-2, int(2*s + u) + 4):
        for b in (j - 0.5 - u, j - 0.5):
            if 0 <= b <= 2*s: bps.add(b)
    bps = sorted(bps)
    zeta = max(fl(u + ps + 0.5) - fl(u + 0.5) - fl(ps + 0.5) for ps in [(a+b)/2 for a, b in zip(bps, bps[1:])])
    zeta = max(zeta, 0)
    return 2*v0 - kap - vM + vK + zeta, (v0 - fl(u), kap - fl(u), vM - fl(u), vK, zeta)
rng = np.random.default_rng(1)
best = -99; arg=None
tot = 0; cnt = 0
# average: A* = int_1^inf Jbar(s) ds/s^2 ; sample s = 1/tau, tau uniform in (0,1]
for it in range(40000):
    tau = rng.uniform(1e-3, 1.0); s = 1/tau
    u = 50 + rng.uniform(0, 1)
    val, parts = J(u, s)
    tot += val; cnt += 1
    if val > best: best, arg = val, (u, s, parts)
print("sup J (sampled):", best, arg)
print("A* ~ E[J] over tau uniform:", tot/cnt)
