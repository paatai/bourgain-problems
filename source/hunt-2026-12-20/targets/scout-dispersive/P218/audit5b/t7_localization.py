"""Audit 5B, test 7: Lemmas 1 and 2 by Monte Carlo (V uniform on [-1,1], D_0 = 1/2, |I| = 4, d = 1 and d = 2).

 Lemma 1:  E |G(x,y;E)|^{1/2} <= A_0 q^{|x-y|},  A_0 = 1+4 D_0, q = 2 d A_0 |eps|^{1/2}
 Lemma 2:  E sum_n |psi_n(x)|^{3/2} |psi_n(y)|^{1/2} <= D_0 |I| q^{|x-y|}   (x != y)
           and  E S(x,y) <= the same,  S(x,y) = sum_n |psi_n(x)||psi_n(y)|
 The identity behind Lemma 2: sum_n |psi_n(x)|^{3/2}|psi_n(y)|^{1/2} = sum_E F'(E)^{-1} |eps((K-E)^{-1}chi)(y)|^{1/2}.
Also the probability that a site is good, P(V_j in v_j(G*)), for a few eps (Lemma 3(c)): the set G* is scanned on a grid.
"""
import itertools

import numpy as np

rng = np.random.default_rng(11)
D0, I = 0.5, 4.0
A0 = 1 + 4 * D0


def box(d, l):
    pts = [p for p in itertools.product(range(-l, l + 1), repeat=d) if sum(map(abs, p)) <= l]
    pts.sort(key=lambda p: (sum(map(abs, p)), p))
    pts = np.array(pts)
    D = np.abs(pts[:, None] - pts[None]).sum(-1)
    return pts, D


import mpmath as mp


def identity_error(V, T, x, y, eps, dps=80):
    """both sides of the identity behind Lemma 2 in high precision (double precision is useless here: the eigenvector
    components are as small as eps^distance)"""
    mp.mp.dps = dps
    n = len(V)
    H = mp.matrix(n, n)
    for a in range(n):
        for b in range(n):
            H[a, b] = mp.mpf(float(T[a, b]))
        H[a, a] = mp.mpf(float(V[a]))
    E, Q = mp.eigsy(H)
    lhs = mp.fsum(abs(Q[x, k]) ** 1.5 * abs(Q[y, k]) ** .5 for k in range(n))
    idx = [a for a in range(n) if a != x]
    rhs = mp.mpf(0)
    for k in range(n):
        A = mp.matrix(n - 1, n - 1)
        chi = mp.matrix(n - 1, 1)
        for i, a in enumerate(idx):
            for j, b in enumerate(idx):
                A[i, j] = H[a, b] - (E[k] if a == b else 0)
            chi[i] = 1 if T[x, a] != 0 else 0
        g = mp.lu_solve(A, chi)
        nor = mp.fsum(gg ** 2 for gg in g)
        rhs += abs(eps * g[idx.index(y)]) ** .5 / (1 + eps ** 2 * nor)
    return float(abs(lhs - rhs) / lhs)


for d, l, eps, ns in ((1, 6, 1e-3, 20000), (1, 6, 1e-2, 20000), (2, 2, 1e-3, 20000)):
    pts, D = box(d, l)
    n = len(pts)
    T = (D == 1) * eps
    q = 2 * d * A0 * eps ** .5
    s1 = np.zeros((n, n)); s2 = np.zeros((n, n)); s3 = np.zeros((n, n))
    idmax = max(identity_error(rng.uniform(-1, 1, n), T, 0, y, eps) for y in (1, n // 2, n - 1))
    for k in range(ns):
        V = rng.uniform(-1, 1, n)
        H = T + np.diag(V)
        G = np.linalg.inv(H - 0.2 * np.eye(n))
        s1 += np.abs(G) ** .5
        E, psi = np.linalg.eigh(H)
        a = np.abs(psi)
        s2 += a ** 1.5 @ (a ** .5).T
        s3 += a @ a.T
    s1, s2, s3 = s1 / ns, s2 / ns, s3 / ns
    ok = (D > 0) & (D0 * I * q ** D > 3e-6)          # below this the rounding error of eigh dominates
    r1 = (s1 / (A0 * q ** D)).max()
    r2 = (s2 / (D0 * I * q ** D))[ok].max()
    r3 = (s3 / (D0 * I * q ** D))[ok].max()
    print(f"d={d} |Lam|={n} eps={eps:.0e} q={q:.3f} (distances 1..{D[ok].max()}): max ratio measured/bound: Lemma 1 {r1:.3f}, "
          f"Lemma 2 (3/2,1/2) {r2:.3f}, S {r3:.3f}; relative error of the identity (80 digits) {idmax:.1e}")

print("P(site is good) for l=8, d=1, V uniform:")
for eps in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
    pts, D = box(1, 8)
    n = len(pts)
    dist = np.abs(pts).sum(1)
    chi = (D[0, 1:] == 1).astype(float)
    bd = eps ** -.25 * (1 + dist[1:, None] + dist[None, 1:]) ** 8.0 * np.exp(-8.0 * D[1:, 1:])
    good = 0
    ns = 2000
    for k in range(ns):
        V = rng.uniform(-1, 1, n)
        HB = eps * (D[1:, 1:] == 1) + np.diag(V[1:])
        # solve v(E) = V_j near V_j by iteration, then test whether E is in G*
        E = V[0]
        ok = True
        for _ in range(100):
            try:
                E2 = V[0] - eps ** 2 * chi @ np.linalg.solve(HB - E * np.eye(n - 1), chi)
            except np.linalg.LinAlgError:
                ok = False
                break
            if abs(E2 - E) < 1e-15:
                break
            E = E2
        G = np.linalg.inv(HB - E * np.eye(n - 1))
        res = abs(V[0] - eps ** 2 * chi @ G @ chi - E)
        good += ok and res < 1e-12 and np.all(np.abs(G) <= bd)
    print(f"  eps={eps:.0e}: P(good) >= {good/ns:.3f}")
