"""P301 audit: numerical illustration of property (P) for the free flow on T^4 (no proof, one core).

For W = W(x) and u_0 = sum u_k e^{ikx}, orthogonality in time gives
    int_0^{2pi} || W e^{it Delta} u_0 ||^2 dt = 2 pi sum_m || W Pi_m u_0 ||^2,   Pi_m = projection on |k|^2 = m,
so sup_{||u_0||=1} (1/2pi) int_0^{2pi} ||W e^{it Delta}u_0||^2 dt = sup_m || Pi_m |W|^2 Pi_m ||
(this is the trace constant of Burq-Germain-Sorella-Zhu for the density |W|^2).
Here W = V - V*rho_n, V = indicator of a union of balls in T^4, rho_n = periodised Gaussian of width 1/n.
The block norms are computed for all m <= 100.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import itertools
import time

import numpy as np

d, L, mmax = 4, 48, 100
rng = np.random.default_rng(301)
x = 2 * np.pi * np.arange(L) / L
grid = np.meshgrid(*([x] * d), indexing="ij", sparse=True)
V = np.zeros((L,) * d)
for _ in range(6):
    c = rng.uniform(0, 2 * np.pi, d)
    r = rng.uniform(0.6, 1.5)
    dist2 = sum((np.mod(g - ci + np.pi, 2 * np.pi) - np.pi) ** 2 for g, ci in zip(grid, c))
    V[dist2 < r * r] = 1.0
print("volume fraction of the set: %.3f" % V.mean())
Vh = np.fft.fftn(V)
fr = np.fft.fftfreq(L, 1.0 / L)
K2 = sum(np.reshape(fr ** 2, [-1 if i == j else 1 for i in range(d)]) for j in range(d))

R = int(np.sqrt(mmax))
spheres = {}
for k in itertools.product(range(-R, R + 1), repeat=d):
    m = sum(t * t for t in k)
    if 0 < m <= mmax:
        spheres.setdefault(m, []).append(k)


def block_norm(gh, pts, iters=60):
    P = np.array(pts)
    diff = (P[:, None, :] - P[None, :, :]) % L
    A = gh[tuple(diff[..., j] for j in range(d))]
    v = np.ones(len(P), complex) + 0.1 * rng.normal(size=len(P))
    lam = 0.0
    for _ in range(iters):  # A is positive semidefinite up to aliasing errors
        w = A @ v
        lam = np.linalg.norm(w) / np.linalg.norm(v)
        v = w / np.linalg.norm(w)
    return lam


t0 = time.time()
for n in (1, 2, 4, 8, 16):
    W = V - np.fft.ifftn(Vh * np.exp(-K2 / (2.0 * n * n))).real
    g = W * W
    gh = np.fft.fftn(g) / g.size
    norms = {m: block_norm(gh, pts) for m, pts in spheres.items()}
    top = max(norms, key=norms.get)
    by_range = [max(v for m, v in norms.items() if a < m <= b) for a, b in ((0, 25), (25, 50), (50, 75), (75, 100))]
    print("n=%2d: ||W||_{L^2}^2=%.4f, sup_{m<=%d} block norm=%.4f (at m=%d); max over m-ranges of length 25: %s"
          % (n, g.mean(), mmax, norms[top], top, " ".join("%.4f" % b for b in by_range)), flush=True)
print("seconds: %.0f" % (time.time() - t0))
