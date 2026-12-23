"""Fix F1: item (2) of the abstract is false for densities that are not bounded.
Law: density c/(|v| log^2(1/|v|)) for |v| < 1/e, that is P(|V| <= b) = 1/log(1/b) for b <= 1/e (absolutely continuous, bounded support).
If |V_x| <= b for all x in Lam, then every eigenvalue of H_Lam = eps*Delta + V is within b of the corresponding one of eps*Delta.
So for B = the product of m intervals of length 2b around m distinct eigenvalues of eps*Delta_Lam (b small):
     P(some m-tuple of distinct eigenvalues lies in B) >= (1/log(1/b))^n,   |B| = (2b)^m,   n = |Lam|.
No bound C n^(4m+1) |B|^s with fixed s > 0 is possible: (1/log(1/b))^n / (2b)^(m s) -> infinity as b -> 0.
1. log of the quotient for several n, m, s: it becomes arbitrarily large.
2. The perturbation claim and the distribution function are tested by simulation in d = 1.
"""
import math

import numpy as np

rng = np.random.default_rng(1)
print("1. log10 of lower bound / (n^(4m+1) |B|^s)")
for n, m, s in ((100, 1, 0.3), (1000, 2, 0.14), (10 ** 6, 3, 0.07)):
    row = []
    for e in (10 ** 4, 10 ** 6, 10 ** 8, 10 ** 10):                       # b = 10^(-e)
        lb = -n * math.log10(e * math.log(10))
        row.append(lb - (4 * m + 1) * math.log10(n) - m * s * (math.log10(2) - e))
    print(f"   n={n} m={m} s={s}: b=10^-(1e4,1e6,1e8,1e10):", " ".join(f"{x:.3g}" for x in row))

print("2. simulation")
n, eps = 12, 1.0
D = np.diag(np.full(n - 1, eps), 1)
D = D + D.T
e0 = np.linalg.eigvalsh(D)
gap = np.diff(e0).min()


def sample(k):
    u = rng.uniform(size=k)                                               # P(|V| <= b) = 1/log(1/b)  =>  |V| = exp(-1/u)
    return np.exp(-1 / u) * rng.choice([-1, 1], size=k)


x = np.abs(sample(400000))
for b in (0.1, 0.01, 1e-4):
    print(f"   P(|V|<={b}): empirical {np.mean(x <= b):.4f}, exact {1 / math.log(1 / b):.4f}")
bad = 0
for _ in range(3000):
    b = 10 ** rng.uniform(-8, -2)
    V = rng.uniform(-b, b, n)
    bad += np.abs(np.linalg.eigvalsh(D + np.diag(V)) - e0).max() > b * (1 + 1e-6) + 1e-13
print(f"   minimal gap of eps*Delta on {n} sites: {gap:.3f}; violations of |E_i(V)-E_i(0)| <= b: {bad} of 3000")
