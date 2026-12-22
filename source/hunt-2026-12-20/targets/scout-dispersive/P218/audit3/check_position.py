# Auditor's attack on uniformity (illustration, floating point, one core): how do the constants of Theorem C depend on the POSITION of the data?
# Chain, hopping 1, V_x i.i.d. uniform in [-2.5,2.5], p = 1, lam = 1. For every site x a window [x-25,x+25]; eigenfunctions with centre within 3 of x.
# Part A: kappa(x) = max |P_{n,m}|/|E_{n1}+E_{n2}-E_{m1}-E_{m2}| over {n} != {m} from these eigenfunctions (this is the size of the first generating function F_1 near x).
#         A bound that is uniform in x would need sup_x kappa(x) < infinity. (P4) allows growth like a power of |x|.
# Part B: the equation with data delta*(four modes of a near resonance) at the worst site, and with the same kind of data at a typical site:
#         D = max_{t <= 40 delta^-2} sum_n | |q_n(t)|-|q_n(0)| |. Theorem C (i) with a weight centred AT THE DATA and uniform constants would give D <= C delta^3.
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
rng = np.random.default_rng(2026)
L = 25; Rmax = 20000
V = rng.uniform(-2.5, 2.5, Rmax + 2 * L + 1)
hop = np.diag(np.ones(2 * L), 1) + np.diag(np.ones(2 * L), -1)


def modes(x):
    E, U = np.linalg.eigh(np.diag(V[x:x + 2 * L + 1]) + hop)
    c = np.argmax(np.abs(U), axis=0)
    return E, U, np.where(np.abs(c - L) <= 3)[0]


def kappa(x):
    E, U, I = modes(x)
    e = E[I]; u = U[:, I]; k = len(I)
    a, b = np.triu_indices(k)
    prod = u[:, a] * u[:, b]
    P = 0.5 * np.abs(prod.T @ prod); s = e[a] + e[b]
    Om = np.abs(s[:, None] - s[None, :]); np.fill_diagonal(Om, np.inf)
    K = P / Om; j = np.unravel_index(np.argmax(K), K.shape)
    return K[j], Om[j], P[j], [I[a[j[0]]], I[b[j[0]]], I[a[j[1]]], I[b[j[1]]]]


vals = [kappa(x) for x in range(Rmax)]
K = np.array([v[0] for v in vals])
print('Part A. median of kappa(x): %.2f' % np.median(K))
for R in (10, 100, 1000, 5000, 20000):
    print('   max of kappa(x) for 0 <= x < %5d : %10.1f      number of x with kappa > R/10: %d' % (R, K[:R].max(), (K[:R] > R / 10).sum()))


def evolve(x, idx, de):
    E, U, I = modes(x); q = np.zeros(2 * L + 1, complex)
    amp = {}
    for pos, i in enumerate(idx):
        amp[i] = de * (1.0 if pos < 2 else 0.6)
    for i, v in amp.items():
        q[i] = v
    dt = 0.05; T = 40 / de ** 2; n = int(T / dt)
    half = (U * np.exp(-1j * E * dt / 2)) @ U.T; full = half @ half
    q0 = np.abs(q); u = half @ (U @ q); mx = 0
    for s in range(1, n + 1):
        u = u * np.exp(-1j * np.abs(u) ** 2 * dt)
        if s % 40 == 0:
            mx = max(mx, np.sum(np.abs(np.abs(U.T @ (half @ u)) - q0)))
        u = full @ u
    return mx


# worst site with a coupling that is not tiny, and a typical site
good = [x for x in range(Rmax) if vals[x][2] > 0.02]
worst = max(good, key=lambda x: vals[x][0]); med = sorted(good, key=lambda x: vals[x][0])[len(good) // 10]
for name, x in (('worst site', worst), ('typical site', med)):
    k, om, P, idx = vals[x]
    print('Part B. %s x = %d: kappa = %.1f, |Omega| = %.2e, |P| = %.3f, modes %s' % (name, x, k, om, P, [int(i) for i in idx]))
    for de in (0.2, 0.1, 0.05):
        D = evolve(x, idx, de)
        print('   delta %.3f : D/delta = %.4f   D/delta^3 = %.2f' % (de, D / de, D / de ** 3))
