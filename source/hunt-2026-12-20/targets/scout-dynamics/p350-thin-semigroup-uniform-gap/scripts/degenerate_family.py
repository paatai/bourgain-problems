"""Numerical sanity check for Theorem B (P350): congruence transfer operators of the
continued-fraction semigroup Gamma_A (two-step system of Magee-Oh-Winter) modulo a prime p.

Two-step branches: z -> g_a g_b (z) = (b+z)/(a(b+z)+1), weight (a(b+z)+1)^(-2s), cocycle g_a g_b mod p,
g_a = [[0,1],[1,a]].  Functions on [0,1] are discretised by Chebyshev collocation (n nodes).
Old part: q = 1.  New part: functions on [0,1] x SL_2(F_p) orthogonal to constants in the group variable.

Output: delta_A (old eigenvalue 1), the largest new eigenvalue at s = delta_A, and the largest real s
with a new eigenvalue 1 (a new resonance), for the alphabets A = E + {b}, E = {1, 1+p}, b = 2 mod p.
Usage: python3 degenerate_family.py p n b1 b2 ...
"""
import sys, itertools
import numpy as np
from scipy.optimize import brentq

p = int(sys.argv[1]); n = int(sys.argv[2]); bs = [int(x) for x in sys.argv[3:]]

# Chebyshev nodes on [0,1] and barycentric interpolation
k = np.arange(n)
x = 0.5 * (1 - np.cos((2 * k + 1) * np.pi / (2 * n)))
wbar = (-1) ** k * np.sin((2 * k + 1) * np.pi / (2 * n))
def interp_matrix(y):
    d = y[:, None] - x[None, :]
    exact = np.isclose(d, 0)
    d[exact] = 1
    m = wbar[None, :] / d
    m /= m.sum(1, keepdims=True)
    rows = exact.any(1)
    m[rows] = exact[rows].astype(float)
    return m

# SL_2(F_p)
G = [g for g in itertools.product(range(p), repeat=4) if (g[0] * g[3] - g[1] * g[2]) % p == 1]
idx = {g: i for i, g in enumerate(G)}
def mul(g, h):
    a, b, c, d = g; e, f, gg, hh = h
    return ((a * e + b * gg) % p, (a * f + b * hh) % p, (c * e + d * gg) % p, (c * f + d * hh) % p)
def gmat(a):
    return (0, 1, 1, a % p)
NG = len(G)
Q, _ = np.linalg.qr(np.eye(NG) - 1.0 / NG)  # columns span C^G (+) projector; take first NG-1
Q = np.linalg.qr(np.eye(NG) - np.ones((NG, NG)) / NG)[0][:, : NG - 1]
# orthonormal basis of l^2_0: use the eigen-decomposition instead (robust)
w_, V_ = np.linalg.eigh(np.eye(NG) - np.ones((NG, NG)) / NG)
Q = V_[:, w_ > 0.5]

def branches(A):
    out = []
    for a in A:
        for b in A:
            y = (b + x) / (a * (b + x) + 1)
            perm = np.array([idx[mul(g, mul(gmat(a), gmat(b)))] for g in G])  # (R(gamma)F)(g) = F(g gamma)
            out.append((a, b, interp_matrix(y), perm))
    return out

def old_op(A, s, br):
    M = np.zeros((n, n))
    for a, b, I, perm in br:
        M += ((a * (b + x) + 1) ** (-2 * s))[:, None] * I
    return M

def new_op(A, s, br):
    # matrix on C^n (x) l^2_0(G)
    P = [np.eye(NG)[perm] for _, _, _, perm in br]  # (P F)(g) = F(perm[g])
    M = np.zeros((n * Q.shape[1], n * Q.shape[1]))
    for (a, b, I, perm), Pm in zip(br, P):
        Rq = Q.T @ Pm @ Q
        M += np.kron(((a * (b + x) + 1) ** (-2 * s))[:, None] * I, Rq)
    return M

def lead_real(M):
    ev = np.linalg.eigvals(M)
    i = np.argmax(np.abs(ev))
    return ev[i], ev

for bval in bs:
    A = [1, 1 + p, bval]
    br = branches(A)
    f_old = lambda s: max(np.linalg.eigvals(old_op(A, s, br)).real) - 1
    delta = brentq(f_old, 0.05, 1.5, xtol=1e-12)
    lam, ev = lead_real(new_op(A, delta, br))
    def f_new(s):
        e = np.linalg.eigvals(new_op(A, s, br))
        er = e[np.abs(e.imag) < 1e-9].real
        return (er.max() if er.size else -1) - 1
    try:
        s_new = brentq(f_new, 0.05, delta, xtol=1e-10)
    except ValueError:
        s_new = float('nan')
    print(f"p={p} n={n} A={A}: delta_A={delta:.10f}  largest |new eigenvalue| at delta_A = {abs(lam):.8f} "
          f"(value {lam:.6f})  largest real new resonance s={s_new:.10f}  delta_A - s = {delta - s_new:.3e}")
E = [1, 1 + p]
br = branches(E)
deltaE = brentq(lambda s: max(np.linalg.eigvals(old_op(E, s, br)).real) - 1, 0.05, 1.5, xtol=1e-12)
print(f"limit alphabet E={E}: delta_E={deltaE:.10f}")
