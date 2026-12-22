#!/usr/bin/env python3
"""P257, second audit. Test 3: Theorem 3 (local bound) for harmonic u = Re int F with many kinds of critical-point configurations.
For each configuration: several levels (zstar random in D_1, or close to a critical point, or on the scale of a cluster), several phases.
Printed: the largest K/(n log(2+n)) and K/((1+N) log(2+N)) for each n and each kind.
If Theorem 3 is true, the second column stays bounded in n, uniformly in the kind."""
import numpy as np, sys, time
from localK import Loc, totalK
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
C = lambda n: rng.normal(size=n) + 1j * rng.normal(size=n)
D = lambda n, R=1.0: R * np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
def kind(k, n):
    if k == "uniform": return D(n, 1.2)
    if k == "onepoint": return np.zeros(n) + 0.02j
    if k == "circle": return 0.5 * np.exp(2j * np.pi * (np.arange(n) + 0.3 * rng.random(n)) / n)
    if k == "segment": return np.linspace(-0.9, 0.9, n) + 0.003 * C(n)
    if k == "lacunary": return 0.8 * 2.0 ** (-np.arange(n) * min(1, 25 / n)) * np.exp(2j * np.pi * rng.random(n))
    if k == "cluster+1": return np.concatenate([[0.3 + 0.1j], -0.1 + 1e-3 * C(n - 1)])
    if k == "halves": return np.concatenate([0.3 + 1e-2 * C(n // 2), -0.3 + 1e-2 * C(n - n // 2)])
    if k == "cantor":
        p = np.zeros(1, complex); s = 0.5
        while len(p) < n:
            p = np.concatenate([p + s * np.exp(2j * np.pi * rng.random()), p - s * np.exp(2j * np.pi * rng.random())]); s *= 0.2
        return p[:n]
    if k == "shells":   # n points spread on dyadic circles with sqrt(n) points each
        m = max(1, int(np.sqrt(n))); return np.concatenate([0.9 * 3.0 ** (-(j // m)) * np.exp(2j * np.pi * ((j % m) + rng.random()) / m) * np.ones(1) for j in range(n)])
kinds = ["uniform", "onepoint", "circle", "segment", "lacunary", "cluster+1", "halves", "cantor", "shells"]
t0 = time.time()
print("  n  kind        max K/(n log(2+n))   max K/((1+N)log(2+N))   K at max    N   lost")
for n in [2, 4, 8, 16, 32]:
    for k in kinds:
        best = (0,) * 5; best2 = 0; lost = 0; nan = 0
        for trial in range(4 if n < 32 else 2):
            z = kind(k, n)
            for lev in range(4):
                if lev == 0: zs = D(1, 0.9)[0]
                elif lev == 1: zs = z[rng.integers(n)] + 10 ** rng.uniform(-4, -1) * np.exp(2j * np.pi * rng.random())
                elif lev == 2: zs = z.mean() + 2 * np.abs(z - z.mean()).max() * np.exp(2j * np.pi * rng.random()) * rng.random()
                else: zs = z[rng.integers(n)] + 1e-5
                L = Loc(z, zs, phase=2 * np.pi * rng.random())
                K, ln, nc, lo = totalK(L, eta=0.2, minsize=1e-9, maxcells=1_500_000)
                if not np.isfinite(K): nan += 1; continue
                lost += lo
                N = L.N()
                r1, r2 = K / (n * np.log(2 + n)), K / ((1 + N) * np.log(2 + N))
                if r1 > best[0]: best = (r1, r2, K, N, lev)
                best2 = max(best2, r2)
        print(f"{n:3d}  {k:10s} {best[0]:12.4f} {best2:20.4f} {best[2]:16.3f} {best[3]:8.2f} {lost:5d}  nan={nan}")
        sys.stdout.flush()
    if time.time() - t0 > 400: break
print("time", round(time.time() - t0))
