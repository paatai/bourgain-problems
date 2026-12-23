# AI-generated (second audit of P027). Own tests of the ingredients; nothing is taken from the first audit.
#  (a) Lemma 2: for random unit rows a_s, sup_h of the sum of the N largest |<h,a_s>|^2, against 48(1+log n)
#  (b) Lemma 6: coefficients and L1 norm of rho, computed from the integrals (quadrature + FFT), not from the formula
#  (c) for which d does the bound exceed 1
import numpy as np
from math import log, sqrt, ceil, pi
rng = np.random.default_rng(20261222)

def top_sum(a, N, restarts=30, it=60):
    # alternating maximisation over (S,h): a lower bound for the supremum
    best = 0
    for r in range(restarts):
        h = rng.normal(size=N) + 1j * rng.normal(size=N)
        if r % 3 == 0: h = a[rng.integers(len(a))].conj().copy()      # start at a row
        h /= np.linalg.norm(h); old = -1
        for _ in range(it):
            v = np.abs(a @ h) ** 2
            S = np.argpartition(v, -N)[-N:]
            w, U = np.linalg.eigh(a[S].conj().T @ a[S])
            h = U[:, -1]
            if w[-1] - old < 1e-10: break
            old = w[-1]
        best = max(best, old)
    return best

print("(a) N, n, found sup of sum of N largest, 48(1+log n), ratio")
for N in (16, 32, 64):
    for n in (1, 2, 4, 8, 16, 32):
        a = rng.normal(size=(n * N, N)) + 1j * rng.normal(size=(n * N, N))
        a /= np.linalg.norm(a, axis=1, keepdims=True)
        t = top_sum(a, N, restarts=12)
        print(f"  {N:3d} {n:3d}  {t:7.3f}  {48*(1+log(n)):8.2f}  {t/(48*(1+log(n))):.3f}")

print("(b) n, nu, 1/(2nu), max|coef(-4^j)-1/(2nu)|, max other |coef|, n^-1/2, ||rho||_1, coef(0), degree < N/3")
for n in range(1, 7):
    nu = 1
    while 2.0 ** (-nu) > n ** -0.5 + 1e-15: nu += 1
    N = 4 ** (n + 1); G = 2 * N                      # degree < N/3, so |frequencies| < G/2
    x = 2 * pi * np.arange(G) / G
    My, Mz = 4 * (n + nu) + 8, 2 * n + 4              # exact for the trigonometric polynomials in y and zeta
    ys = 2 * pi * np.arange(My) / My
    F = sum((1 - abs(k) / nu) * np.exp(1j * k * ys) for k in range(-nu + 1, nu)).real
    wy = np.sin(nu * ys) * F / My
    rho = np.zeros(G, complex)
    C = [np.exp(1j * 4 ** j * x) for j in range(1, n + 1)]
    for m in range(Mz):
        z = np.exp(2j * pi * m / Mz)
        re = [(z * c).real for c in C]
        for y, w in zip(ys, wy):
            if w == 0: continue
            R = np.ones(G)
            for r in re: R = R * (1 + np.sin(y) * r)
            rho += 2 * z * R * w / Mz
    c = np.fft.fft(rho) / G
    idx = [(-4 ** j) % G for j in range(1, n + 1)]
    oth = np.delete(np.abs(c), idx)
    fr = np.fft.fftfreq(G, 1 / G); deg = np.max(np.abs(fr[np.abs(c) > 1e-12]))
    print(f"  {n} {nu} {1/(2*nu):.4f} {np.max(np.abs(c[idx]-1/(2*nu))):.1e} {oth.max():.5f} {n**-.5:.5f} {np.mean(np.abs(rho)):.5f} {abs(c[0]):.1e} {deg < N/3}")

print("(c) smallest n for which the bound for ||U|| exceeds 1, and log d = log(n 4^(n+1))")
def first(f):
    lo, hi = 1, 10 ** 12
    while lo < hi:
        m = (lo + hi) // 2
        if f(m) > 1: hi = m
        else: lo = m + 1
    return lo
L = lambda n: 1 + log(n)
f42 = lambda n: (sqrt(n) / (2 * L(n)) - 4) / (42 * sqrt(L(n)))
nuf = lambda n: max(1, ceil(0.5 * log(n) / log(2) - 1e-12))
fnu = lambda n: (sqrt(n) / (2 * nuf(n)) - 4) / (3 * 2 * sqrt(48 + 8 * log(n)))
f168 = lambda n: sqrt(n) / (168 * L(n) ** 1.5)
for name, f in (("(4.2) as printed", f42), ("with exact nu and 4 tau", fnu), ("n^1/2/168(1+log n)^3/2", f168)):
    n = first(f); print(f"  {name:28s} n = {n:.4g}   log d = {log(n)+(n+1)*log(4):.4g}")
from math import exp
g = lambda x: sqrt(x / 2) / (168 * (1 + log(x)) ** 1.5)
lo, hi = 1e3, 1e12
for _ in range(200):
    m = sqrt(lo * hi)
    if g(m) > 1: hi = m
    else: lo = m
print(f"  final formula, (1/2 log d)^1/2 / 168(1+loglog d)^3/2 > 1:  log d > {hi:.4g}")
n0 = first(lambda n: 2.0 if sqrt(n) >= 16 * L(n) else 0.0); print("  n_0 (n^1/2 >= 16(1+log n)) =", n0)
