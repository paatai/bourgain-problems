"""End-to-end check of section 4 with the parameters that the proof itself prescribes (sigma large, so that J is small enough).

For given sigma, A:  N = least integer with (1+N)^sigma >= 2^(sigma+2) A^2,  J = 400 N R^2,  eta = 1/(40 J),
R = least integer with (4.1): 3J(2/R)^(2 sigma) <= eta^2.   Then:
 - the resonant system (2.3), mu = 1, with the initial data of Proposition 6 is integrated up to t_* = J/80,
 - the M_j, alpha_r, beta_r, g_r are those of the base point of Lemma 5 (g_r = 0, xi_r = 1 + R M_{r-1}), moved by a random
   perturbation of relative size 1e-6 (floating point; the exact statements on relations are tested in a2, a3),
 - (1.9), (4.1), (2.4), (4.2) and the quotient of the H^sigma norms (without the PDE error C rho^3) are evaluated.
Only the sites j <= Jc are integrated (Jc > 12 t_* + margin); beyond the wave front z_j is 0 up to 1e-100 and B = C = D = 1.
p_1 = nu(3J + eta^2) uses the full J.
usage: a7_endtoend.py sigma A nu dt      (nu = 1 general data, nu = 2 even or odd data; the sign of mu is irrelevant, section 2.3)
"""
import sys
import time
import numpy as np

sigma, A, nu, dt = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
assert nu in (1, 2)
N = 1
while (1 + N) ** sigma < 2 ** (sigma + 2) * A ** 2:
    N += 1
R = 1
while True:
    J = 400 * N * R * R
    eta = 1 / (40 * J)
    if np.log(3 * J) + 2 * sigma * np.log(2 / R) <= 2 * np.log(eta):
        break
    R += 1
ts = J / 80
print(f"sigma={sigma:g} A={A:g} nu={nu}: N={N} R={R} J={J} eta={eta:.3e} t_*={ts:g}", flush=True)

rnd = np.random.default_rng(1)
M = np.empty(J + 1)
low = np.empty((J, 3))
M[0] = 1.0
for r in range(1, J + 1):
    g = 1e-6 / R * rnd.uniform(-1, 1)
    xi = 1 + R * M[r - 1] * (1 + 1e-6 * rnd.uniform(-1, 1))
    P = M[r - 1] - g
    a, b = P / (xi - 1), -P / xi
    low[r - 1] = g + a, g + b, g
    M[r] = M[r - 1] + a + b
j = np.arange(J + 1)
print("(1.9):", bool((np.abs(low) <= 2 / R).all() and (M ** 2 >= 1 + j / (2 * R * R) - 1e-12).all()),
      f" M_J={M[-1]:.3f}  sqrt(1+J/(2R^2))={np.sqrt(1 + J / (2 * R * R)):.3f}", flush=True)
lowsum = (np.abs(low) ** (2 * sigma)).sum()
print(f"(4.1): 3J(2/R)^(2s)/eta^2 = {3 * J * (2 / R) ** (2 * sigma) / eta ** 2:.3e} <= 1;  true sum of the low modes / eta^2 = {lowsum / eta ** 2:.3e}")

Jc = min(J, int(14 * ts) + 300)
p1 = nu * (3 * J + eta ** 2)
n = int(np.ceil(ts / dt))
dt = ts / n


def rhs(B, C, D, z):
    """i a' = R(a), a common phase removed: omega(y) -> -6 p1 (|y|^2 - 1) + 4 (|y|^4 - 1).  z is scaled by eta."""
    def w(y):
        I = y.real ** 2 + y.imag ** 2
        return (I - 1) * (4 * (I + 1) - 6 * p1)
    Iz = eta ** 2 * (z.real ** 2 + z.imag ** 2)
    wz = (Iz - 1) * (4 * (Iz + 1) - 6 * p1)
    wz0 = 6 * p1 - 4                                     # constant shift on the z_j: only a phase common to all z_j ...
    y = eta ** 2 * z[1:] * np.conj(z[:-1])               # ... it changes no modulus and is removed together with Gamma's phase below
    D2 = D * D
    BC = B * C
    G = BC * np.conj(D2)
    dB = w(B) * B + 6 * y * D2 * np.conj(C)
    dC = w(C) * C + 6 * y * D2 * np.conj(B)
    dD = w(D) * D + 12 * np.conj(y) * BC * np.conj(D)
    dz = (wz - wz0) * z
    dz[1:] += 6 * G * z[:-1]
    dz[:-1] += 6 * np.conj(G) * z[1:]
    return -1j * dB, -1j * dC, -1j * dD, -1j * dz


B = np.ones(Jc, complex)
C = B.copy()
D = B.copy()
z = np.zeros(Jc + 1, complex)
z[0] = 1.0
t0 = time.time()
S = [B, C, D, z]
jj = np.arange(Jc + 1)
worst = np.inf
for s in range(n):
    k1 = rhs(*S)
    k2 = rhs(*[x + dt / 2 * k for x, k in zip(S, k1)])
    k3 = rhs(*[x + dt / 2 * k for x, k in zip(S, k2)])
    k4 = rhs(*[x + dt * k for x, k in zip(S, k3)])
    S = [x + dt / 6 * (a + 2 * b + 2 * c + d) for x, a, b, c, d in zip(S, k1, k2, k3, k4)]
    if (s + 1) % (n // 20) == 0:
        I = np.abs(S[3]) ** 2
        t = (s + 1) * dt
        worst = min(worst, (jj ** 2 * I).sum() / (32 * t * t))
I = np.abs(S[3]) ** 2
T = np.cumsum(I[::-1])[::-1][1:] * eta ** 2
cons = max(np.abs(np.abs(S[0]) ** 2 + T - 1).max(), np.abs(np.abs(S[2]) ** 2 - 2 * T - 1).max(), abs(I.sum() - 1))
print(f"integrated {Jc} sites, {n} steps, {time.time() - t0:.0f}s; error in the conservation laws {cons:.1e}; |z_Jc|/eta = {abs(S[3][-1]):.1e}")
print(f"min_t X(t)/(32 eta^2 t^2) = {worst:.4f} (proved >= 1);  (2.4): sum j|z_j|^2/(J eta^2/200) = {(jj * I).sum() / (J / 200):.3f} (proved >= 1);  mean j = {(jj * I).sum():.1f}")
W = np.exp(2 * sigma * np.log(M[:Jc + 1]))
top = (W * I).sum()
print(f"(4.2): sum M_j^(2s)|z_j|^2/eta^2 = {top:.3e} >= (1+N)^s = {(1 + N) ** sigma:.3e}: {top >= (1 + N) ** sigma}")
start = lowsum / eta ** 2 + 1
print(f"quotient of the (homogeneous) H^sigma norms at t_* and 0, chain modes only: {np.sqrt(top / start):.4g}  (required: at least 2^((s+1)/2) sqrt2 A = {2 ** ((sigma + 2) / 2) * A:.4g})")
