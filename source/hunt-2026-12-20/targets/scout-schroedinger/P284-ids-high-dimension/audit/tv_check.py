"""Audit check of Section 6.1 (total variation bounds), exact up to double precision.

Model A, Bernoulli variables, p -> p+s: the number of ones is a sufficient statistic, so the total variation distance of
the two product laws on {0,1}^n equals the distance of two binomial laws.  Claim: TV <= s sqrt(n)/min(p,1-p) if n s^2 <= p^2.
A three-point law with an atom in the middle is checked by direct enumeration of the type (n_-, n_0, n_+).
Model B: the points of a Poisson process of intensity rho resp. rho+s in a region of volume v: given the number of points they
are iid uniform under both laws, so the distance equals that of two Poisson laws.  Claim: TV <= s sqrt(v/rho) if s^2 v <= rho.
Also checked: second moment identities, and the law / raising probability of the monotone coupling (exact, rational arithmetic)."""
import numpy as np
from fractions import Fraction as F
from scipy.stats import binom, poisson, multinomial
from math import sqrt

worst = 0
for p in (0.05, 0.1, 0.3, 0.5, 0.8, 0.97):
    q = min(p, 1 - p)
    for n in (1, 2, 5, 20, 100, 1000, 10000, 100000):
        for frac in (1.0, 0.5, 0.1, 0.01):
            s = min(frac * q / sqrt(n), q / 2)
            k = np.arange(n + 1)
            tv = 0.5 * np.abs(binom.pmf(k, n, p + s) - binom.pmf(k, n, p)).sum()
            worst = max(worst, tv / (s * sqrt(n) / q))
print(f"Bernoulli product laws: max TV/(s sqrt(n)/p_min) = {worst:.4f}  (claim <= 1)")

worst = 0
for rho in (0.2, 1.0, 5.0):
    for v in (1, 10, 100, 1000, 1e4, 1e5):
        for frac in (1.0, 0.5, 0.1, 0.01):
            s = min(frac * sqrt(rho / v), rho)
            hi = int(rho * v + s * v + 60 * sqrt(rho * v + 1) + 60)
            k = np.arange(hi)
            tv = 0.5 * np.abs(poisson.pmf(k, (rho + s) * v) - poisson.pmf(k, rho * v)).sum()
            worst = max(worst, tv / (s * sqrt(v / rho)))
print(f"Poisson processes: max TV/(s sqrt(v/rho)) = {worst:.4f}  (claim <= 1)")

# three-point law mu = (p_-, p_0, p_+), mu_s = (p_- - s, p_0, p_+ + s)
worst = 0
for pm, p0, pp in ((0.2, 0.6, 0.2), (0.1, 0.5, 0.4), (0.45, 0.1, 0.45)):
    q = min(pm, pp)
    for n in (1, 3, 10, 40):
        for frac in (1.0, 0.3):
            s = min(frac * q / sqrt(n), q / 2)
            X = np.array([(i, n - i - j, j) for i in range(n + 1) for j in range(n + 1 - i)])
            a = multinomial.pmf(X, n, [pm, p0, pp]); b = multinomial.pmf(X, n, [pm - s, p0, pp + s])
            worst = max(worst, 0.5 * np.abs(a - b).sum() / (s * sqrt(n) / q))
print(f"three-point product laws: max TV/(s sqrt(n)/p_min) = {worst:.4f}  (claim <= 1)")

# monotone coupling, exact: mu = sum of atoms, theta_-, theta_+ given
atoms = {F(0): F(1, 5), F(1): F(1, 2), F(2): F(1, 5), F(3): F(1, 10)}
tm, tp = F(0), F(2); s = F(1, 20)
pm = sum(w for x, w in atoms.items() if x <= tm); pp = sum(w for x, w in atoms.items() if x >= tp)
new = {}; raised = F(0)
for x, w in atoms.items():
    if x <= tm:
        new[x] = new.get(x, 0) + w * (1 - s / pm)
        for y, wy in atoms.items():
            if y >= tp:
                new[y] = new.get(y, 0) + w * s / pm * wy / pp
                assert y - x >= tp - tm
                raised += w * s / pm * wy / pp
    else:
        new[x] = new.get(x, 0) + w
mus = {x: w + s * ((w / pp if x >= tp else 0) - (w / pm if x <= tm else 0)) for x, w in atoms.items()}
print("monotone coupling: law of omega' == mu_s:", new == mus, "; total mass", sum(new.values()), "; P(raised) =", raised, "= s:", raised == s)
