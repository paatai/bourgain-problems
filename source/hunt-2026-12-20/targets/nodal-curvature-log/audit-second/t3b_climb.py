#!/usr/bin/env python3
"""Test 3b: random hill climbing for K (total curvature of {u=0} in D_1) over the positions of n critical points (kept in D_1.5) and the level.
Question: can K/(n log(2+n)) be made to grow with n by a clever configuration?"""
import numpy as np, time, sys
from localK import Loc, totalK
rng = np.random.default_rng(7)
def val(p, final=False):
    L = Loc(p[:-1], p[-1])
    K, ln, nc, lo = totalK(L, eta=0.12 if final else 0.3, minsize=1e-8, maxcells=600_000)
    return (K if np.isfinite(K) else 0), lo, L
for n in [2, 4, 8, 16, 32]:
    t0 = time.time(); best = (0, None); budget = 45 if n < 16 else 100
    runs = 0
    while time.time() - t0 < budget:
        runs += 1
        sc = 10 ** rng.uniform(-3, 0, n)
        p = np.concatenate([sc * np.exp(2j * np.pi * rng.random(n)), [0.8 * rng.random() * np.exp(2j * np.pi * rng.random())]])
        v = val(p)[0]; fail = 0; step = 0.3
        t1 = time.time()
        while fail < 120 and time.time() - t1 < budget / 4:
            q = p.copy()
            m = rng.random(n + 1) < max(1 / (n + 1), 0.2)
            base = np.abs(q - p[rng.integers(n)]) + 1e-4
            q[m] += (step * base * (rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)))[m]
            q = q * np.minimum(1, 1.5 / np.maximum(np.abs(q), 1e-9)); q[-1] *= min(1, 0.98 / abs(q[-1]))
            w = val(q)[0]
            if w > v: p, v, fail = q, w, 0; step = min(step * 1.3, 1)
            else: fail += 1; step = max(step * 0.95, 0.01)
        if v > best[0]: best = (v, p)
    K, lo, L = val(best[1], True); N = L.N()
    print(f"n={n:3d} runs={runs:3d} best K={K:9.3f} lost={lo}  K/n={K/n:7.3f}  K/(n log(2+n))={K/(n*np.log(2+n)):7.4f}  N={N:7.2f}  K/((1+N)log(2+N))={K/((1+N)*np.log(2+N)):7.4f}")
    sys.stdout.flush()
