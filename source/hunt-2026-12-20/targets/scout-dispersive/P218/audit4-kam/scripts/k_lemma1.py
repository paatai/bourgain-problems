#!/usr/bin/env python3
"""Lemma 1 (good modes exist). (A) The identity psi_n(0)^{-2} = 1 + F(E_n), F(E) = hop^2 ||(H'-E)^{-1} chi||^2, H' = H without
the site 0, chi = sum of delta_e over the neighbours of 0; d = 1 (201 sites) and d = 2 (15 x 15), random V.
(B) Spectral averaging: integral over V_0 of mu_0(B) = |B| (finite matrix, quadrature in V_0, tail treated by the substitution V_0 = tan).
(C) Fractional moments: sup_beta int rho_0(v)|v-beta|^{-1/2}dv <= 1+4 rho.
(D) Monte Carlo of the left side of Lemma 1, theta = 1/1200, compared with |hop|^{1/2} (upper bound: the quotient must stay bounded)."""
import numpy as np

rng = np.random.default_rng(5)
ok = True


def lattice(d, n):
    if d == 1:
        T = np.eye(n, k=1) + np.eye(n, k=-1)
        return T, n // 2
    I, A = np.eye(n), np.eye(n, k=1) + np.eye(n, k=-1)
    return np.kron(A, I) + np.kron(I, A), (n // 2) * n + n // 2


print("(A) psi_n(0)^-2 = 1+F(E_n)")
for d, n in ((1, 201), (2, 15)):
    for hop in (0.02, 0.2, 1.0):
        T, o = lattice(d, n)
        V = rng.uniform(-1, 1, len(T))
        H = hop * T + np.diag(V)
        E, U = np.linalg.eigh(H)
        keep = [i for i in range(len(T)) if i != o]
        e, W = np.linalg.eigh(H[np.ix_(keep, keep)])
        mup = (W.T @ T[keep, o]) ** 2                    # spectral measure of chi for H'
        worst, cnt = 0, 0
        for j in range(len(E)):
            p2 = U[o, j] ** 2
            if p2 < 1e-10:
                continue
            F = hop ** 2 * np.sum(mup / (e - E[j]) ** 2)
            worst = max(worst, abs(p2 * (1 + F) - 1))
            cnt += 1
        ok = ok and worst < 1e-3
        print(f"   d={d} hop={hop}: {cnt} eigenvalues with psi(0)^2 > 1e-10, max |psi(0)^2 (1+F) - 1| = {worst:.1e}")

print("(B) spectral averaging, int mu_0(B) dV_0 / |B|")
T, o = lattice(1, 41)
V = rng.uniform(-1, 1, 41)
H0 = 0.3 * T + np.diag(V)
s = (np.arange(4000) + .5) / 4000 * np.pi - np.pi / 2
B = (-0.35, 0.6)
tot = 0
for t in s:
    H = H0.copy()
    H[o, o] = np.tan(t)
    E, U = np.linalg.eigh(H)
    m = (U[o] ** 2)[(E > B[0]) & (E < B[1])].sum()
    tot += m / np.cos(t) ** 2 * np.pi / 4000
print(f"   ratio {tot/(B[1]-B[0]):.4f}")
ok = ok and abs(tot / (B[1] - B[0]) - 1) < 0.02

print("(C) sup over beta (real, worst case) of int rho_0(v)|v-beta|^(-1/2) dv for the uniform density on [-W,W], bound 1+4rho")
for Wd in (0.1, 1.0, 5.0):
    rho = 1 / (2 * Wd)
    best = max(rho * 2 * (np.sqrt(Wd - b_) + np.sqrt(Wd + b_)) for b_ in np.linspace(-Wd, Wd, 201))
    ok = ok and best <= 1 + 4 * rho
    print(f"   W={Wd}: {best:.3f} <= {1+4*rho:.3f}")

print("(D) E sum{psi_n(0)^2 : psi_n(0)^2 < 1/(1+theta)}, theta = 1/1200, V uniform on [-1,1]")
theta = 1 / 1200
for d, n, N in ((1, 41, 4000), (2, 9, 1500)):
    T, o = lattice(d, n)
    q = []
    for hop in (1e-4, 1e-3, 1e-2):
        acc = 0
        for _ in range(N):
            H = hop * T + np.diag(rng.uniform(-1, 1, len(T)))
            p2 = np.linalg.eigh(H)[1][o] ** 2
            acc += p2[p2 < 1 / (1 + theta)].sum()
        q.append(acc / N / (theta ** -.25 * hop ** .5))
        print(f"   d={d} hop={hop:g}: left side {acc/N:.4f}, divided by theta^(-1/4) hop^(1/2): {q[-1]:.3f}")
    ok = ok and max(q) < 5
print("ALL OK" if ok else "CHECK")
