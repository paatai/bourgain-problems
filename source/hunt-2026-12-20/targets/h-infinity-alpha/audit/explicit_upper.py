"""Explicit admissible pairs for f_m = n 1_{I_m}: log n is the right order for this family
(audit of P022; not part of the claim, a consistency check from the other side).

I_m = arc of measure 1/n centred at zeta_m = e^{2 pi i m/n}, r = 1 - 1/n, 0 < c <= 1,

    k_m(z) = (1-r)/(1 - r conj(zeta_m) z),   psi_m = 1 - c k_m,   phi_m = (c/2) k_m^2.

k_m maps the disc into the disc with diameter [(1-r)/(1+r), 1], so Re k_m >= |k_m|^2 and
    |psi_m|^2 = 1 - 2c Re k_m + c^2|k_m|^2 <= 1 - (2c - c^2)|k_m|^2,
    |psi_m| <= 1 - (c - c^2/2)|k_m|^2 <= 1 - (c/2)|k_m|^2 = 1 - |phi_m|.
Hence |phi_m| + |psi_m| <= 1.  With d/dtheta of  theta + i log(1-w) - i/(1-w)  equal to
1/(1-w)^2 for w = r e^{i theta}, the pairing <f_m, phi_m> is computed in closed form.

If the lower bound of the claim were too strong, one of these pairs would violate it.

The last column has Re(1-psi_m) instead of |1-psi_m|.  It stays bounded:
Re k_m = (1-r)(1+P_r)/2, so sum_m Re k_m = (1 + P_{r^n}(n theta))/2 <= 1/(1-1/e) = 1.582.
The logarithm sits in the imaginary parts, i.e. the modulus in (iii) is essential.
"""
import numpy as np

C0 = np.pi / 2 + np.log(2)
c = 1.0
lim = c / (2 * (1 + np.pi ** 2))
print(f"limit of <f_m,phi_m> as n -> infinity: c/(2(1+pi^2)) = {lim:.6f}")
print(f"{'n':>7} {'max(|phi|+|psi|)':>17} {'<f,phi>=d1':>11} {'claim':>9} {'int sum|1-psi|':>15} {'sup sum|1-psi|':>15} {'sup/d1':>8} {'(sup/d1)/log n':>15} {'sup sum Re(1-psi)':>18}")
for n in [2, 3, 4, 6, 8, 16, 32, 64, 256, 1024, 4096, 16384, 65536]:
    r = 1 - 1 / n
    # the constraint, on a grid graded at scale 1/n
    th = np.concatenate([[0.0], np.geomspace(1e-5 / n, np.pi, 200001)])
    k = (1 - r) / (1 / n + 2 * r * np.sin(th / 2) ** 2 - 1j * r * np.sin(th))
    con = (np.abs(c / 2 * k ** 2) + np.abs(1 - c * k)).max()
    # the pairing
    prim = lambda t: t + 1j * np.log(1 - r * np.exp(1j * t)) - 1j / (1 - r * np.exp(1j * t))
    d1 = (n * c / 2 * (1 - r) ** 2 * (prim(np.pi / n) - prim(-np.pi / n)) / (2 * np.pi)).real
    # the sum: periodic with period 2 pi/n
    x, w = np.polynomial.legendre.leggauss(24)
    t = np.concatenate([np.pi / n * x, [0.0, np.pi / n]])
    j = np.arange(n) - n // 2
    d = t[:, None] - 2 * np.pi * j[None, :] / n
    re, im = 1 / n + 2 * r * np.sin(d / 2) ** 2, -r * np.sin(d)
    tot = c * (1 - r) * (1 / np.hypot(re, im)).sum(axis=1)
    tot_re = c * (1 - r) * (re / (re ** 2 + im ** 2)).sum(axis=1).max()
    mean, sup = np.dot(w, tot[:24]) / 2, tot.max()
    claim = d1 * (np.log(n) - np.log(1 + np.pi)) / C0
    assert con <= 1 + 1e-12 and claim <= mean <= sup * (1 + 1e-12) and tot_re <= 1 / (1 - np.exp(-1))
    print(f"{n:>7} {con:>17.12f} {d1:>11.6f} {claim:>9.5f} {mean:>15.5f} {sup:>15.5f} {sup/d1:>8.2f} {sup/d1/np.log(n):>15.3f} {tot_re:>18.5f}")
print("all pairs admissible, all consistent with the claimed lower bound")

print("\nOnly every K-th arc, K = ceil(log n): the same pairs give a bounded sum, so the claim does not")
print("exclude a constant for a set of n/log n indices (Theorem 3 is about all n of them).")
for n in (100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
    r, K = 1 - 1 / n, int(np.ceil(np.log(n)))
    centres = 2 * np.pi * K / n * np.arange(n // K)
    sup = 0
    for t in np.linspace(0, np.pi * K / n, 41):
        d = t - centres
        sup = max(sup, c * (1 - r) * (1 / np.hypot(1 / n + 2 * r * np.sin(d / 2) ** 2, r * np.sin(d))).sum())
    print(f"   n = {n:>7}, K = {K:>2}: sup sum|1-psi| = {sup:.3f}")
