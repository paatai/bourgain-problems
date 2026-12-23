"""Small checks (P185, Theorem D). Referee B, floating point, not a proof.
1. (2.3), (2.6) and |beta_j| for all q<=40 and all p.  2. Lemma 3: min_Gamma |f_1(Gamma+i tau)| for the best tau in [1/4,1/2].
3. Lemma 4 on exact cell matrices: consecutive cells at that height, cone ratio |l_+ . T v|/||T v|| and growth against |a|^2 |f_1|."""
import numpy as np
from math import gcd, pi
from fractions import Fraction as Fr
from own_cell import Case, product, M64, lz
from scipy.special import loggamma
bad = 0; cnt = 0
for q in range(1, 41):
    for p in range(q if q > 1 else 1):
        if gcd(p, q) > 1 and q > 1: continue
        if q == 1: p = 0
        b = np.fft.fft(np.exp(2j * pi * np.array([float(Fr(p * n * (n - q), 2 * q) % 1) for n in range(q)]))) / q
        assert np.allclose(abs(b), q ** -0.5)
        for r in range(q):
            h = p * r % q
            for j in range(q):
                v = b[(j + h) % q] * b[(j - h) % q] / b[j] ** 2 * np.exp(2j * pi * r * h / q); cnt += 1
                bad = max(bad, abs(v - 1))
print(f"1. (2.3) for q<=40, all p, r, j: {cnt} cases, largest error {bad:.1e}")

def f1fun(s, r, q, q2e, chi):
    nu = s * s / (8 * pi); a = np.exp(pi * nu)
    lb = np.log(s / (2 * pi)) + pi * nu / 2 + np.log(np.sinh(pi * nu)) + loggamma(1j * nu)
    b = -np.exp(lb) * np.exp(-1j * pi / 4) * np.exp(1j * nu * np.log(pi * q2e / (2 * np.sin(2 * pi * r) ** 2)))
    k1 = -(np.conj(b) / a) ** 2 * np.exp(1j * chi)
    return (lambda z: np.exp(1j * s * np.cos(z + pi / 4)) + k1 * np.exp(2j * z - 1j * s * np.cos(z + pi / 4))), a, b
print("2. best height in [1/4,1/2]:  s, tau, min|f_1|, -log(min)/(s log s), zeros of f_1 in 1/4<Im z<1/2")
g = 2 * pi * np.arange(40000) / 40000
for s in (2.0, 4.0, 8.0, 16.0, 32.0):
    f, a, b = f1fun(s, 0.3, 1, 1e-5, 1.0)
    best = max((np.abs(f(g + 1j * t)).min(), t) for t in np.linspace(0.25, 0.5, 126))
    w = [np.unwrap(np.angle(f(2 * pi * np.arange(400001) / 400000 + 1j * t)))[[0, -1]] for t in (0.25, 0.5)]
    n = round((w[0][1] - w[0][0] - w[1][1] + w[1][0]) / (2 * pi))
    print(f"   s={s:5.1f} tau={best[1]:.3f} min|f_1|={best[0]:.3e}  {-np.log(best[0]) / (s * np.log(s)):.3f}   zeros {n}")

print("3. exact cells (q=3, p=1), 60 consecutive cells at the best height, start (1,0):")
for A in (6.0, 9.0, 12.0):
    kap = 1.32 * pi / 3; q, p = 3, 1; q2e = 1e-6
    c = Case(p, q, q2e / q ** 2, A, kap=kap).random(np.random.default_rng(4), 0.25)
    s, r = c.s, c.rho
    chi = -2 * pi * r * r * c.ell / q + np.angle(np.exp(1j * (c.b[(-c.h) % q] + c.b[c.h % q] - 2 * c.b[0])))
    f, a, b = f1fun(s, r, q, q2e, chi)
    tau = max((np.abs(f(g + 1j * t)).min(), t) for t in np.linspace(0.25, 0.5, 126))[1]
    e_ex = Fr(c.a, M64) - Fr(p, q); xi = q * Fr(c.X, M64) + Fr((q - 1) * p, 2); K0 = -round(xi)
    v = np.array([1 + 0j, 0j]); ratios = []; gr = []
    for i in range(60):
        K = K0 - i; cK = Fr(1, 2) - (xi + K) / (q * e_ex)
        lo = int(np.floor(cK - Fr(1, 2) / (q * e_ex))) + 1; hi = int(np.floor(cK + Fr(1, 2) / (q * e_ex)))
        m = product(lo, hi, np.uint64(c.a), np.uint64(c.X), np.uint64(c.Y), c.lam, kap, tau)
        T = np.array([[m[0], m[1]], [m[2], m[3]]])
        gam = 2 * pi * float((Fr(c.Y, M64) - e_ex / 2 * cK * cK) % 1) + c.b[K % q]
        w = T @ v
        cK1 = Fr(1, 2) - (xi + K - 1) / (q * e_ex)
        gam1 = 2 * pi * float((Fr(c.Y, M64) - e_ex / 2 * cK1 * cK1) % 1) + c.b[(K - 1) % q]
        zp1 = gam1 + 1j * tau + c.b[(K - 1 - c.h) % q] - c.b[(K - 1) % q] + 2 * pi * float((Fr(r) / q * cK1) % 1) - 2 * pi * r * r * c.ell / (2 * q)
        zp = gam + 1j * tau + c.b[(K - c.h) % q] - c.b[K % q] + 2 * pi * float((Fr(r) / q * cK) % 1) - 2 * pi * r * r * c.ell / (2 * q)
        ratios.append(abs(w[0] + b / a * np.exp(-1j * zp1) * w[1]) / np.linalg.norm(w))
        G = abs(v[0] + b / a * np.exp(-1j * zp) * v[1])
        gr.append(np.linalg.norm(w) / (a * a * G * abs(f(gam + 1j * tau))))
        v = w / np.linalg.norm(w)
    print(f"   A={A} s={s:.3f} tau={tau:.3f}: smallest cone ratio {min(ratios):.3f} (needed 0.1), ||T v||/(|a|^2 |l_+ v| |f_1|) between {min(gr):.4f} and {max(gr):.4f} (theory: ||e|| between 1 and 2, up to small errors)")
