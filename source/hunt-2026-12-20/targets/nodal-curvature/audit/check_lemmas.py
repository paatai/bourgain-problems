"""Audit (AI-generated): numerical tests of single constants and of Lemmas 11, 12 / formula (25) of CONSTRUCTOR.md."""
import numpy as np
from scipy.integrate import dblquad, quad

rng = np.random.default_rng(1)

print("4.1: int int (1-max(s,s'))^{-1/2} =", quad(lambda m: 2 * m / np.sqrt(1 - m), 0, 1)[0], " (8/3 =", 8 / 3, ")")
print("4.1: 12 sqrt(32) =", 12 * np.sqrt(32), "< 68;  log 68 =", np.log(68), "<= 5")
print("4.7(c): (4/3)(e/2) =", 4 / 3 * np.e / 2, ">= 1")
print("3.3: e^.01/(0.7*8) =", np.exp(.01) / 5.6, "< 1/4;  e^.01/(0.7*4) =", np.exp(.01) / 2.8, "< 1/2")
print("4.6: 3/4 + sqrt(1/64+1/256) =", .75 + np.sqrt(1 / 64 + 1 / 256), "< 15/16 =", 15 / 16)
for eta in (1 / 64, 1 / 128):
    print(f"Lemma 3, Claim 1: c_2 = 3^(-12/eta-1) log 2 with eta = {eta}: log10 c_2 = {(-12/eta-1)*np.log10(3)+np.log10(np.log(2)):.1f}")

# Lemma 11
th = 2 * np.pi * (np.arange(4096) + 0.5) / 4096; T = np.exp(1j * th)
worst = -np.inf; cnt = 0
for trial in range(4000):
    n = rng.integers(1, 14)
    kind = rng.integers(3)
    if kind == 0:
        z0 = np.sqrt(rng.uniform(size=n)) * np.exp(2j * np.pi * rng.uniform(size=n)) * rng.uniform(0.2, 1.5)
        c = np.poly(z0) * np.exp(2j * np.pi * rng.uniform())
    elif kind == 1:
        c = (rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)) * rng.uniform(0.3, 3) ** np.arange(n + 1)
    else:
        c = np.zeros(n + 1, complex); c[0] = 1; c[-1] = rng.uniform(0, 1.5) * np.exp(2j * np.pi * rng.uniform())
    v = np.polyval(c, T).real; s = np.sign(v); ch = int(np.sum(s != np.roll(s, 1)))
    p = ch / 2
    a, b = np.sort(rng.uniform(0.02, 0.95, size=2))
    lhs = np.abs(np.polyval(c, b * T)).max(); rhs = np.abs(np.polyval(c, a * T)).max()
    lb = np.log(2 / (1 - b) + 2 * p) + p * np.log(4 / a) - 2 * p * np.log(1 - b)
    worst = max(worst, np.log(lhs / rhs) - lb); cnt += 1
print(f"Lemma 11: {cnt} random cases, max of log(lhs) - log(rhs) = {worst:.3f} (must be <= 0)")

# Lemma 12 / (25): harmonic f and f with q != 0 (Bessel series), log(max_{1/2}/max_rho) against (1+n) log(1/rho)
from scipy.special import jv
r = {}
for q in (0.0, 0.01):
    worst = 0
    for trial in range(3000):
        n = rng.integers(1, 12); co = (rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)) * rng.uniform(0.2, 6) ** np.arange(n + 1) * (rng.uniform(size=n + 1) < 0.6)
        co[-1] = 1
        def f(rad):
            k = np.arange(n + 1)
            R = rad ** k if q == 0 else np.array([jv(kk, np.sqrt(q) * rad) / jv(kk, np.sqrt(q)) for kk in k])
            return np.real((co * R)[None, :] @ np.exp(1j * np.outer(k, th)))[0]
        s = np.sign(f(1.0)); zeros = int(np.sum(s != np.roll(s, 1)))
        rho = rng.uniform(0.01, 0.25)
        m1 = max(np.abs(f(0.5)).max(), abs(f(1e-9)).max()); m2 = max(np.abs(f(rho)).max(), abs(f(1e-9)).max())
        worst = max(worst, np.log(m1 / m2) / ((1 + zeros) * np.log(1 / rho)))
    print(f"Lemma 12, q = {q}: largest quotient log(max_(1/2)/max_rho)/((1+n) log(1/rho)) in 3000 random cases = {worst:.3f} (the lemma says: bounded)")

# the chord formula behind (25): int #(Z' cap circle of radius tau about x) dx = 4 tau H^1(Z')
tau = 0.3; m = 400000; x = rng.uniform(-1.5, 1.5, size=(m, 2))
d1 = np.hypot(x[:, 0] + 0.5, x[:, 1]); d2 = np.hypot(x[:, 0] - 0.5, x[:, 1])   # segment from (-1/2,0) to (1/2,0)
disc = tau ** 2 - x[:, 1] ** 2; ok = disc > 0; s = np.sqrt(np.maximum(disc, 0))
num = (ok & (np.abs(x[:, 0] + s) < 0.5)).astype(int) + (ok & (np.abs(x[:, 0] - s) < 0.5)).astype(int)
print("circle formula: Monte Carlo", 9 * num.mean(), " exact 4 tau =", 4 * tau)
# Lemma 8: identity for the Blaschke factors
R1 = 7 / 8; b = 0.8 * np.exp(1j); z = 0.3 - 0.35j
B = R1 * (z - b) / (R1 ** 2 - np.conj(b) * z)
print("Lemma 8: 1-|B|^2 =", 1 - abs(B) ** 2, " formula:", (R1 ** 2 - abs(z) ** 2) * (R1 ** 2 - abs(b) ** 2) / abs(R1 ** 2 - np.conj(b) * z) ** 2,
      "; bracket", 1 / (z - b) + np.conj(b) / (R1 ** 2 - np.conj(b) * z), " formula:", (R1 ** 2 - abs(b) ** 2) / ((z - b) * (R1 ** 2 - np.conj(b) * z)))
# (20) on the Poincare disc: g = 4|dz|^2/(1-|z|^2)^2, circle |z| = r has geodesic curvature (1+r^2)/(2r) (= coth of the hyperbolic radius)
for r0 in (0.2, 0.7):
    sig = lambda x: np.log(2 / (1 - x * x)); dn = -(2 * r0 / (1 - r0 ** 2))      # inner normal derivative of sigma; k_0 = 1/r for the inner normal
    print(f"(20) on the Poincare disc, r = {r0}: e^(-sigma)(k_0 - d_nu sigma) = {np.exp(-sig(r0)) * (1 / r0 - dn):.6f}, exact {(1 + r0 ** 2) / (2 * r0):.6f}")
