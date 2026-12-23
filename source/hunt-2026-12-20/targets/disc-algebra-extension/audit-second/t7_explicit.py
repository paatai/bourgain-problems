"""Explicit test function for large n (second audit of P027; own test, not from the paper).

Model: the group T^n with the order in which a character is positive if its last non-zero
exponent is positive ("analytic" = only non-negative characters).  This is the limit case of
very sparse frequencies q_1 << q_2 << ... on the circle.

  X_1 = n^(-1/2) conj(z_1),
  X_j = X_{j-1} + n^(-1/2) (conj(z_j) + g_j z_j),   g_j = - X_{j-1} / conj(X_{j-1}).

g_j depends only on z_1..z_{j-1}, |g_j| = 1, so F := X_n - n^(-1/2) sum conj(z_j) is analytic.
The increment is orthogonal to X_{j-1} in the plane, so |X_j|^2 = |X_{j-1}|^2 + (4/n) sin^2(.)
and |X_n| <= 2 everywhere.

rho = 2 * average over zeta of zeta * prod_j (1 + a Re(zeta z_j)), as in Remark 7(2) of the paper:
  ||rho||_1 <= 2, coefficient a at conj(z_j), analytic coefficients at most a^3/4.
For every extension V (norm K) of f -> rho*f, with values in max(sup, sqrt(n) L2):
  |(rho*F)(1)| = |2 E_1[X_n] - sqrt(n) a| <= K (sup|X_n| + 1) <= 3 K,
where E_1 is the expectation for the density prod_j (1 + a Re z_j).
"""
import numpy as np

rng = np.random.default_rng(20261222)


def sample(n, a, paths):
    X = np.zeros(paths, complex)
    for j in range(n):
        z = np.exp(2j * np.pi * rng.random(paths))
        if a > 0:
            flip = rng.random(paths) < (1 - a * z.real) / 2
            z = np.where(flip, -z, z)          # density 1 + a Re z
        if j == 0:
            X = np.conj(z) / np.sqrt(n)
        else:
            X = X + (np.conj(z) - X / np.conj(X) * z) / np.sqrt(n)
    return X


print("     n      a    max|X_n|  mean|X_n|   E_1[X_n]   (rho*F)(1)=2E_1-sqrt(n)a   ||w||<=   K>=   K/||w||>=   natural ext.")
for n in (16, 64, 256, 1000, 4000, 10000):
    a = min(1.0, 2 * n ** (-1 / 6))
    p = 20000 if n <= 1000 else 4000
    U = sample(n, 0.0, p)
    B = sample(n, a, p)
    e1 = B.mean()
    val = 2 * e1 - np.sqrt(n) * a
    wnorm = max(2.0, np.sqrt(n) * a ** 3 / 4)
    K = abs(val) / 3
    print(f"{n:6d} {a:6.3f}  {max(abs(U).max(), abs(B).max()):8.4f}  {abs(U).mean():8.4f}  "
          f"{e1.real:7.4f}{e1.imag:+7.4f}i  {val.real:10.4f}{val.imag:+8.4f}i        {wnorm:6.3f}  {K:6.3f}  {K / wnorm:7.3f}   {max(2.0, np.sqrt(n) * a):8.3f}")
print("rigorous form of the last bound: K >= (sqrt(n) a - 4)/3:",
      [round((np.sqrt(n) * min(1.0, 2 * n ** (-1 / 6)) - 4) / 3, 3) for n in (16, 64, 256, 1000, 4000, 10000)])

# analyticity and the bound |X_n| <= 2, checked on a full grid for n = 3
m = 48
t = np.exp(2j * np.pi * (np.arange(m) + 0.5) / m)
z1, z2, z3 = np.meshgrid(t, t, t, indexing="ij")
n = 3
X = np.conj(z1) / np.sqrt(n)
for z in (z2, z3):
    X = X + (np.conj(z) - X / np.conj(X) * z) / np.sqrt(n)
F = X - (np.conj(z1) + np.conj(z2) + np.conj(z3)) / np.sqrt(n)
C = np.fft.fftn(F) / m ** 3
k = np.fft.fftfreq(m, 1 / m).round().astype(int)
K1, K2, K3 = np.meshgrid(k, k, k, indexing="ij")
neg = (K3 < 0) | ((K3 == 0) & (K2 < 0)) | ((K3 == 0) & (K2 == 0) & (K1 < 0))
print("grid test n=3: max|X_n| =", abs(X).max().round(4), "  largest coefficient at a negative character:", abs(C[neg]).max())
