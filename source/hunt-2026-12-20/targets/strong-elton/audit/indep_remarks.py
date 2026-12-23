"""Numerical checks for remarks made in AUDIT.md (the auditor's own side remarks S1, S2 and the example of Section 8 of
CONSTRUCTOR.md). Floating point; illustrations, not proofs.
"""
import itertools
import math

import numpy as np

rng = np.random.default_rng(7)


def cube(n):
    return np.array(list(itertools.product((-1, 1), repeat=n)))


# S1: in X = l_1^a(l_4^b):  (E||sum eps_i g_i||)^2 <= sqrt(3) ||max|g_i|| * sum ||g_i||
def norm14(f):                                      # f[..., a, b]
    return ((np.abs(f) ** 4).sum(-1) ** 0.25).sum(-1)


worst = 0.0
for _ in range(4000):
    n, a, b = rng.integers(2, 9), rng.integers(1, 5), rng.integers(1, 7)
    g = rng.normal(size=(n, a, b)) * (rng.random((n, a, b)) < rng.choice((0.2, 0.5, 1.0)))
    if rng.random() < 0.3:
        g = np.sign(g)
    nr = norm14(g)
    if nr.sum() == 0:
        continue
    E = cube(n)
    avg = norm14(np.einsum("si,iab->sab", E, g)).mean()
    worst = max(worst, avg ** 2 / (math.sqrt(3) * norm14(np.abs(g).max(0)) * nr.sum()))
print(f"[S1] l_1(l_4): max of (E||sum eps g||)^2 / (sqrt3 ||max|g_i||| sum||g_i||) over 4000 random systems: {worst:.4f} (<= 1)")

# S2: tensor squares. (a) Phi_sigma(x_i (x) x_i) = E T_i(eps) T_i(eps eta) for random odd T: lower bound rho(a_ii^2 - sum a_ij^2 - rho^2)
bad, slack = 0, 9.0
for _ in range(300):
    n = int(rng.integers(2, 7))
    E = cube(n)
    N = len(E)
    T = 0.6 * E + rng.normal(size=E.shape) * rng.choice((0.1, 0.5, 2.0))
    T = (T - T[::-1]) / 2                           # cube(n)[::-1] = -cube(n)
    T /= np.abs(T).max()
    ind = {tuple(e): k for k, e in enumerate(E)}
    a = E.T @ T / N                                 # a[j, i] = hat T_i({j})
    for _ in range(5):
        A = np.flatnonzero(rng.random(n) < 0.7)
        if len(A) == 0:
            continue
        sig = rng.choice((-1, 1), size=len(A))
        rho = rng.random()
        m = np.zeros(n)
        m[A] = rho * sig
        p = np.prod((1 + E * m) / 2, axis=1)        # law of eta
        Phi = np.zeros(n)
        for k, eta in enumerate(E):
            perm = [ind[tuple(e * eta)] for e in E]
            Phi += p[k] * (T * T[perm]).mean(0)
        for i, s in zip(A, sig):
            low = rho * (a[i, i] ** 2 - sum(a[j, i] ** 2 for j in A if j != i) - rho ** 2)
            slack = min(slack, s * Phi[i] - low)
            bad += s * Phi[i] < low - 1e-12
print(f"[S2a] lower bound for the tensor functional, random odd T: violations {bad}, smallest slack {slack:.2e}")


# (b) signed-pair system (n vectors, coordinates = pairs, sum x_i = 0): ||sum l_i x_i (x) x_i|| over |l|_1 in l_1 (x)_eps l_1
def pairs(n):
    P = list(itertools.combinations(range(n), 2))
    X = np.zeros((n, len(P)))
    for c, (i, j) in enumerate(P):
        X[i, c], X[j, c] = 1 / (n - 1), -1 / (n - 1)
    return X


for n in (4, 5, 6):
    X = pairs(n)
    Fs = cube(X.shape[1])
    FX = Fs @ X.T                                   # f(x_i)
    tens = lambda l: np.abs((FX * l) @ X).sum(1).max()
    best = 9.0
    for start in range(40):
        l = rng.normal(size=n)
        l /= np.abs(l).sum()
        v, step = tens(l), 0.5
        while step > 1e-3:
            c = l + step * rng.normal(size=n) / n
            c /= np.abs(c).sum()
            w = tens(c)
            if w < v:
                l, v = c, w
            elif rng.random() < 0.05:
                step /= 1.5
        best = min(best, v)
    g = 0.5
    off = 1 / (4 * (n - 1))
    r = math.sqrt((g * g - off) / 3)
    print(f"[S2b] signed pairs n={n}: ||sum x_i|| = {np.abs(X.sum(0)).sum():.1f}, but the tensor squares are good on all of [n]: "
          f"smallest value found {best:.4f}, guaranteed {r * (g * g - off - r * r):.4f}")

# Section 8 of CONSTRUCTOR.md: midpoint example, RS_{1/3} and factor-3 equivalence with an l_1 norm
for D in (1, 2, 3):
    n = 2 * D + 1
    E = cube(n)
    low = 9.0
    for _ in range(20000 // n):
        l = rng.dirichlet(np.full(n, rng.choice((0.2, 1.0))))
        s = np.abs(E @ l)
        a = np.abs(E[:, 1:1 + D] * l[1:1 + D] - E[:, 1 + D:] * l[1 + D:]).sum(1)
        low = min(low, np.maximum(s, s / 3 + 2 * a / 3).mean())
    print(f"[8] midpoint example, D={D}: smallest E||sum l_i eps_i x_i||/|l|_1 found {low:.4f} (claim: >= 1/3)")
