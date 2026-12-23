"""Auditor: check of the new sentence F1 (combined version 81486978...): zeros of I(w) = sum_j p_j (z_j-w)/(1-conj(w) z_j) for probability
measures on the unit circle. (1) all atoms < 1/2: exactly one zero with |w|<1; (2) the reflected point 1/conj(w) is a zero, too;
(3) equivariance under Moebius maps of the disc; (4) an atom >= 1/2 (not two atoms of mass 1/2): no zero in the disc."""
import numpy as np
from scipy.optimize import fsolve
rng = np.random.default_rng(5)
I = lambda w, z, p: np.sum(p * (z - w) / (1 - np.conj(w) * z))
def zeros(z, p, starts=60):
    out = []
    for _ in range(starts):
        w0 = np.sqrt(rng.random()) * 0.98 * np.exp(2j * np.pi * rng.random())
        s, info, ok, _ = fsolve(lambda u: [I(u[0] + 1j * u[1], z, p).real, I(u[0] + 1j * u[1], z, p).imag], [w0.real, w0.imag], full_output=True, xtol=1e-13)
        w = s[0] + 1j * s[1]
        if ok == 1 and abs(w) < 1 - 1e-7 and abs(I(w, z, p)) < 1e-10 and all(abs(w - v) > 1e-6 for v in out): out.append(w)
    return out
cnt = {}; refl = eq = 0.0
for t in range(300):
    n = rng.integers(3, 8); z = np.exp(2j * np.pi * rng.random(n)); p = rng.dirichlet(np.ones(n))
    if p.max() > 0.47: continue
    Z = zeros(z, p); cnt[len(Z)] = cnt.get(len(Z), 0) + 1
    if len(Z) == 1:
        w = Z[0]; refl = max(refl, abs(I(1 / np.conj(w), z, p)) if abs(w) > 1e-3 else 0)
        c = 0.6 * rng.random() * np.exp(2j * np.pi * rng.random()); g = lambda u: (u - c) / (1 - np.conj(c) * u)
        eq = max(eq, abs(I(g(w), g(z), p)))
print("atoms < 0.47: number of zeros in the disc -> number of measures:", cnt)
print("largest |I| at the reflected point 1/conj(b): %.1e ; largest |I_{g_*nu}(g(b))|: %.1e" % (refl, eq))
c2 = {}
for t in range(100):
    n = rng.integers(3, 8); z = np.exp(2j * np.pi * rng.random(n)); q = rng.dirichlet(np.ones(n - 1)); a = 0.55 + 0.4 * rng.random()
    p = np.concatenate([[a], (1 - a) * q]); k = len(zeros(z, p)); c2[k] = c2.get(k, 0) + 1
print("one atom >= 0.55: number of zeros in the disc -> number of measures:", c2)
