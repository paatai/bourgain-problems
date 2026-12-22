"""What does ONE resonance of four modes give?   {3,-3,-3} <-> {-5,1,1}  (sum -3, squares 27).
(1) Family of Grebert-Thomann: |a_{-3}|^2 = 2|a_3|^2 = 2K/3, |a_1|^2 = 2|a_{-5}|^2 = 2(1-K)/3. Range of K on orbits through K=1/2.
(2) Unequal data: |a_{-3}| = |a_1| = 1, a_3 = eta, a_{-5} = 0. Share of eta^2 that arrives at the mode -5.
Exact: with x = K(1-K) the reduced Hamiltonian of family (1) is 7/9 + 2x + (8/9) x^(3/2) cos(theta) (theta = phase of the relation),
because H = (6 p1^3 - 9 p1 p2 + 4 p3)/3 + 6 |a_-3|^2 |a_3| |a_1|^2 |a_-5| cos(theta). Lowest level through x = 1/4: 1/2 - 1/9.
Resonant system i a' = R(a) from all relations (exact integers), as in a6_compare.py.
"""
import numpy as np
from scipy.integrate import solve_ivp
from a6_compare import resonant_system

modes = [3, -3, -5, 1]
rhs, nrel = resonant_system(modes, 1)
print("relations among the four modes:", nrel)


def flow(a0, T, m=1500):
    s = solve_ivp(rhs, (0, T), np.concatenate([a0.real, a0.imag]), method='DOP853', rtol=1e-9, atol=1e-11, t_eval=np.linspace(0, T, m))
    return np.abs(s.y[:4] + 1j * s.y[4:]) ** 2


lo, hi = 1, 0
for ph in np.linspace(0, 2 * np.pi, 49):
    K = 0.5
    a0 = np.sqrt(np.array([K / 3, 2 * K / 3, (1 - K) / 3, 2 * (1 - K) / 3])).astype(complex)
    a0[2] *= np.exp(1j * ph)
    I = flow(a0, 10.0)
    k = 3 * I[0]
    lo, hi = min(lo, k.min()), max(hi, k.max())
print(f"(1) smallest and largest K on orbits through K=1/2: {lo:.4f}, {hi:.4f};  so |a_-5|^2 grows at most by the factor {(1 - lo) / (1 - hi):.2f}, whatever sigma is")
for K in (0.01, 0.05, 0.1, 0.2):
    r = [1, 0]
    for ph in np.linspace(0, 2 * np.pi, 25):
        a0 = np.sqrt(np.array([K / 3, 2 * K / 3, (1 - K) / 3, 2 * (1 - K) / 3])).astype(complex)
        a0[2] *= np.exp(1j * ph)
        k = 3 * flow(a0, 10.0)[0]
        r = [min(r[0], k.min()), max(r[1], k.max())]
    print(f"    start K={K}: K stays in [{r[0]:.4f}, {r[1]:.4f}]")
for eta in (0.3, 0.1, 0.03):
    I = flow(np.array([eta, 1, 0, 1], complex), 0.6)
    print(f"(2) eta={eta}: max |a_-5|^2/eta^2 = {(I[2] / eta ** 2).max():.4f}")
from scipy.optimize import brentq
x = brentq(lambda x: 2 * x + 8 / 9 * x ** 1.5 - (1 / 2 - 1 / 9), 0, 0.25)
K = (1 - np.sqrt(1 - 4 * x)) / 2
print(f"exact range in (1): {K:.4f} < K < {1 - K:.4f}, factor {(1 - K) / K:.3f}")
# test of the reduced Hamiltonian along a numerical orbit
k0 = 0.3
a0 = np.sqrt(np.array([k0 / 3, 2 * k0 / 3, (1 - k0) / 3, 2 * (1 - k0) / 3])).astype(complex)
a0[2] *= np.exp(1.1j)
s = solve_ivp(rhs, (0, 5), np.concatenate([a0.real, a0.imag]), method='DOP853', rtol=1e-11, atol=1e-13, t_eval=np.linspace(0, 5, 400))
a = s.y[:4] + 1j * s.y[4:]
k = 3 * np.abs(a[0]) ** 2
xx = k * (1 - k)
cosw = np.cos(np.angle(a[1] ** 2 * a[0] * np.conj(a[3] ** 2 * a[2])))
h = 2 * xx + 8 / 9 * xx ** 1.5 * cosw
print(f"reduced Hamiltonian along an orbit: K from {k.min():.4f} to {k.max():.4f}, variation of H {h.max() - h.min():.1e}; family (1) invariant up to {np.abs(np.abs(a[1]) ** 2 - 2 * np.abs(a[0]) ** 2).max():.1e}")
