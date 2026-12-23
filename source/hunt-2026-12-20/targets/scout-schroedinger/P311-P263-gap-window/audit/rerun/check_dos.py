"""Sanity check (floating point, not part of the proof) for CONSTRUCTOR-2-density-of-states.md.

For the lazy operator T of the conjugated matrices we compute
 (a) (3/2) * mean of (Pi T)^j Phi_E and its oscillation: they give the Lyapunov exponent,
 (b) the H^2 norm of (Pi T)^j Phi_E - mean for several j (Proposition E4: no growth),
 (c) the Lyapunov exponent by a direct simulation,
 (d) max of U^j 1 (Proposition E5: decay).
Functions are pi-periodic: basis exp(2 i n theta), |n| <= M.
"""
import numpy as np

rng = np.random.default_rng(1)


def matrices(E, lam):
    k = np.arccos(E / 2)
    rot = np.array([[np.cos(k), -np.sin(k)], [np.sin(k), np.cos(k)]])
    p = np.array([[1, np.cos(k) / np.sin(k)], [0, 0]])
    return rot + lam * p, rot - lam * p


def operator(g, M, half):
    """matrix of F -> (tau')^(half) F o tau in the basis exp(2 i n theta)"""
    G = 16 * M
    th = np.pi * np.arange(G) / G
    x = g @ np.array([np.cos(th), np.sin(th)])
    tau = np.arctan2(x[1], x[0])
    w = (x[0] ** 2 + x[1] ** 2) ** (-half)
    n = np.arange(-M, M + 1)
    A = np.empty((2 * M + 1, 2 * M + 1), complex)
    for i, m in enumerate(n):
        c = np.fft.fft(w * np.exp(2j * m * tau)) / G
        A[:, i] = c[n]
    return A


def simulate(E, lam, steps=20000, walkers=2000):
    a = np.ones(walkers)
    b = np.zeros(walkers)
    s = 0.0
    for i in range(steps):
        v = lam * rng.choice([-1.0, 1.0], walkers)
        a, b = (E - v) * a - b, a
        if i % 20 == 19:
            r = np.hypot(a, b)
            s += np.log(r).sum()
            a /= r
            b /= r
    return s / steps / walkers


M = 200
for E, lam in [(1.0, 0.4), (1.0, 0.2), (0.0, 0.3), (0.5, 0.3)]:
    gp, gm = matrices(E, lam)
    I = np.eye(2 * M + 1)
    T = (I + operator(gp, M, 0) + operator(gm, M, 0)) / 3
    U = (I + operator(gp, M, 0.5) + operator(gm, M, 0.5)) / 3
    G = 16 * M
    th = np.pi * np.arange(G) / G
    phi = sum(np.log(np.linalg.norm(g @ np.array([np.cos(th), np.sin(th)]), axis=0)) for g in (gp, gm)) / 3
    n = np.arange(-M, M + 1)
    c = (np.fft.fft(phi) / G)[n]
    one = np.zeros(2 * M + 1, complex)
    one[M] = 1
    ev = lambda c: (np.exp(2j * np.outer(th[::8], n)) @ c).real
    print(f"E={E} lambda={lam}  simulation L={simulate(E, lam):.5f}  lambda^2/(2(4-E^2))={lam**2/(2*(4-E*E)):.5f}")
    u = one.copy()
    for j in range(0, 1601):
        if j in (0, 50, 200, 800, 1600):
            f = ev(c)
            d = c.copy()
            d[M] = 0
            h2 = np.sqrt((np.abs(d) ** 2 * (1 + 4 * n ** 2) ** 2).sum())
            print(f"  j={j:5d} 1.5*(Pi T)^j Phi in [{1.5*f.min():.6f},{1.5*f.max():.6f}]  H2 norm {h2:.2e}  max U^j1 {ev(u).max():.2e}")
        c = T @ c
        u = U @ u
