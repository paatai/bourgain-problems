"""Torus R^2/(2 pi Z)^2: K_phi, length of the nodal set and the growth N(x) for random eigenfunctions and some special ones. Evidence only."""
import sys, time
import numpy as np
from contour_tv import zero_set_tv

rng = np.random.default_rng(20261222)


def lattice(E):
    R = int(np.sqrt(E)) + 1
    return np.array([(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1) if a * a + b * b == E and (a > 0 or (a == 0 and b > 0))], float)


class Phi:
    """phi = sum_j a_j cos(k_j.x) + b_j sin(k_j.x)"""
    def __init__(self, k, a, b):
        self.k = k; self.a = a; self.b = b

    def __call__(self, x, y):
        s = np.zeros_like(x)
        for (k1, k2), a, b in zip(self.k, self.a, self.b):
            t = k1 * x + k2 * y
            s += a * np.cos(t) + b * np.sin(t)
        return s

    def normal(self, x, y):
        gx = np.zeros_like(x); gy = np.zeros_like(x)
        for (k1, k2), a, b in zip(self.k, self.a, self.b):
            t = k1 * x + k2 * y
            d = -a * np.sin(t) + b * np.cos(t)
            gx += k1 * d; gy += k2 * d
        n = np.hypot(gx, gy)
        return np.stack([gx / n, gy / n], 1)


def growth(phi, E, eps, npts, rng):
    """N(x) at random points x: sup over the disc of radius r = eps/sqrt(E) and over the disc of radius r/8 (rings of sample points)."""
    r = eps / np.sqrt(E)
    x = rng.uniform(0, 2 * np.pi, npts); y = rng.uniform(0, 2 * np.pi, npts)
    th = 2 * np.pi * np.arange(48) / 48
    def sup(rad):
        m = np.abs(phi(x, y))
        for f in (1.0, 0.7, 0.35):
            for t in th:
                m = np.maximum(m, np.abs(phi(x + f * rad * np.cos(t), y + f * rad * np.sin(t))))
        return m
    return 1 + np.log(sup(r) / sup(r / 8))


def run(name, phi, E, eps=1.0, npts=40000, per=40):
    t0 = time.time()
    n = int(per * np.sqrt(E)) ; n = max(n, 600)
    o = 2 * np.pi * 0.12345 / n
    K1, L1, l1 = zero_set_tv(phi, phi.normal, o, o + 2 * np.pi, o, o + 2 * np.pi, n, n)
    K2, L2, l2 = zero_set_tv(phi, phi.normal, o, o + 2 * np.pi, o, o + 2 * np.pi, 2 * n, 2 * n)
    N = growth(phi, E, eps, npts, rng)
    A = 4 * np.pi ** 2
    I1 = A * N.mean(); I2 = A * (N ** 2).mean()
    print(f"{name:26s} E={E:6.0f} K={K1:10.2f} {K2:10.2f}  K/E={K2/E:7.3f}  len/sqrtE={L2/np.sqrt(E):7.3f}  intN={I1:7.2f} intN2={I2:8.2f} maxN={N.max():6.2f}  K/(E intN2)={K2/(E*I2):8.5f}  amb={l2} t={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    print("torus (2 pi)^2, r = 1/sqrt(E); K on two meshes (second = finer)")
    for E in (5, 25, 65, 85, 325, 1105):
        k = lattice(E)
        for rep in range(2):
            run("random", Phi(k, rng.normal(size=len(k)), rng.normal(size=len(k))), E)
    # sin(nx)+delta sin(ny): straight lines for delta=0; almost singular grid for delta near 1
    for n in (5, 10, 20):
        for d in (0.0, 0.5, 0.99, 0.9999):
            k = np.array([(n, 0), (0, n)], float)
            run(f"sin nx + {d} sin ny", Phi(k, np.zeros(2), np.array([1, d])), n * n)
