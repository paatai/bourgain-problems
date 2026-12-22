"""Local inequality int_Gamma |k_0| ds <= C N^2 (Theorem 2 with q = 0, f = Re P harmonic). Evidence only.

Gamma = {Re P = 0} in |z| < 1/2, N = 1 + log( max_{|z|<=1} |Re P| / max_{|z|<=1/4} |Re P| ).
Families: random polynomials with different profiles, z^n + A, kappa + exp(Lz), products with clustered or lattice zeros of P', near-singular level sets.
Printed: N, K, K/N, K/(N log(eN)), K/N^2, length/N.
"""
import sys, time
import numpy as np
from contour_tv import zero_set_tv

rng = np.random.default_rng(20261224)


def horner(c, z):
    s = np.full(z.shape, c[-1], complex)
    for a in c[-2::-1]:
        s = s * z + a
    return s


class PolyC:
    """P(z) = sum c_k (z/R)^k with coefficients c_k (scaled)"""
    def __init__(self, c, R=1.0):
        self.c = np.asarray(c, complex); self.R = R
        self.d = self.c[1:] * np.arange(1, len(self.c)) / R

    def P(self, z): return horner(self.c, z / self.R)
    def dP(self, z): return horner(self.d, z / self.R)


class Func:
    def __init__(self, P, dP): self.P = P; self.dP = dP


def measure(name, f, n=2000):
    t0 = time.time()
    F = lambda x, y: f.P(x + 1j * y).real
    def normal(x, y):
        d = np.conj(f.dP(x + 1j * y)); d /= np.abs(d)
        return np.stack([d.real, d.imag], 1)
    th = 2 * np.pi * np.arange(20000) / 20000
    M1 = np.abs(f.P(np.exp(1j * th)).real).max(); M4 = np.abs(f.P(0.25 * np.exp(1j * th)).real).max()
    N = 1 + np.log(M1 / M4)
    mask = lambda x, y: x * x + y * y < 0.25
    K = [zero_set_tv(F, normal, -0.5003, 0.5001, -0.5002, 0.5004, m, m, mask=mask, maxdepth=6) for m in (n, 2 * n)]
    K1, K2, L = K[0][0], K[1][0], K[1][1]
    print(f"{name:40s} N={N:8.2f} K={K1:9.2f} {K2:9.2f} K/N={K2/N:7.3f} K/(N log eN)={K2/(N*np.log(np.e*N)):7.3f} K/N^2={K2/N**2:8.4f} len/N={L/N:6.3f} amb={K[1][2]} t={time.time()-t0:.0f}s", flush=True)
    return N, K2


def cg(n): return (rng.normal(size=n) + 1j * rng.normal(size=n)) / np.sqrt(2)


if __name__ == "__main__":
    from math import lgamma
    print("random, coefficients g_k rho^k, k <= n")
    for n, rho in ((10, 2), (20, 2), (40, 2), (80, 2), (160, 2), (40, 4), (80, 4), (160, 4)):
        k = np.arange(n + 1)
        c = cg(n + 1) * np.exp(k * np.log(rho) - k.max() * np.log(rho))
        measure(f"random geometric n={n} rho={rho}", PolyC(c))
    print("Weyl: coefficients g_k L^k/sqrt(k!)")
    for L in (3, 5, 7, 10, 14):
        n = int(3 * L * L + 40); k = np.arange(n + 1)
        lg = np.array([lgamma(i + 1) for i in k])
        c = cg(n + 1) * np.exp(k * np.log(L) - 0.5 * lg - 0.5 * L * L)
        measure(f"Weyl L={L}", PolyC(c), n=2000 if L < 10 else 3000)
    print("z^n + A")
    for n in (5, 10, 20, 40, 80):
        c = np.zeros(n + 1); c[0] = 0.45 ** n; c[n] = 1
        measure(f"z^{n} + 0.45^{n}", PolyC(c))
    print("1 + exp(L z)")
    for L in (10, 20, 40, 80, 160):
        measure(f"1+exp({L}z)", Func(lambda z, L=L: 1 + np.exp(L * z), lambda z, L=L: L * np.exp(L * z)))
    print("P' with zeros at random points of |z|<0.5 (iid), P(z)=int_0^z P' + i*const (generic) ")
    for n in (10, 20, 40, 80, 120):
        b = 0.5 * np.sqrt(rng.uniform(size=n)) * np.exp(2j * np.pi * rng.uniform(size=n))
        d = np.poly(b)[::-1]
        c = np.concatenate([[0], d / np.arange(1, n + 2)])
        measure(f"iid critical points n={n}", PolyC(c))
