#!/usr/bin/env python3
"""AUDIT5E-KAM, script d: the rings of Section 11.
(1) L_0-regularity of B_m and Bh_m (every site lies in a box inside the set with all sides >= L) by brute force, d = 1, 2, 3.
(2) (G1): max over |x-y| <= 6 of sum_n|psi_n(x)||psi_n(y)|e^{4|x-y|} against R^{2d+2} on rings (larger distances are below double precision).
(3) (P5)/(G2): Monte Carlo of min |k.E| over sum k = 0, 0 < |k|_1 <= 4, on rings, power law in eta.
(4) Lemma 20(b) and the density of S.
(5) Remark 1: eigenfunctions of H on a large box against the ring eigenfunctions psi_n, n in S: distance and injectivity.
(6) Lemma 23(a): spectrum of H_{Bh_m} against the block matrix plus the remaining E_n."""
import itertools
import numpy as np

rng = np.random.default_rng(11)


def regular(d, Rin, Rout, side):
    """every x with Rin < |x|_inf <= Rout lies in a box of side >= `side` points inside {Rin < |x|_inf <= Rout} (Rin = -1: cube)"""
    X = np.array(list(itertools.product(range(-Rout, Rout + 1), repeat=d))); inside = np.abs(X).max(1) > Rin
    A = inside.reshape((2 * Rout + 1,) * d); cov = np.zeros_like(A)
    c = np.zeros(tuple(s + 1 for s in A.shape), int); c[(slice(1, None),) * d] = A
    for ax in range(d):
        c = c.cumsum(ax)
    n = 2 * Rout + 1
    for p in itertools.product(range(n - side + 1), repeat=d):
        tot = sum((-1) ** (d - sum(e)) * c[tuple(p[i] + side * e[i] for i in range(d))] for e in itertools.product((0, 1), repeat=d))
        if tot == side ** d:
            cov[tuple(slice(p[i], p[i] + side) for i in range(d))] = True
    return bool((cov == A).all())


for d, L in ((1, 8), (2, 8), (3, 4)):
    print(f"(1) d={d}, L={L}: B_2 regular with side R_1=2L: {regular(d, 2*L, 4*L, 2*L)};  Bh_3 = Lam_3 minus Lam_1, side 2L: {regular(d, 2*L, 8*L, 2*L) if d < 3 else 'as B_2'}")


def ring_sites(d, Rin, Rout):
    X = np.array(list(itertools.product(range(-Rout, Rout + 1), repeat=d)))
    return X[np.abs(X).max(1) > Rin]


def ham(X, eps, V):
    D = np.abs(X[:, None, :] - X[None, :, :]).sum(2)
    return np.diag(V) + eps * (D == 1), D


for d, Rin, Rout, eps in ((1, 32, 64, 0.004), (1, 32, 64, 0.01), (2, 8, 16, 0.002), (2, 8, 16, 0.005)):
    X = ring_sites(d, Rin, Rout); m = 0.0
    for t in range(20 if d == 1 else 4):
        H, D = ham(X, eps, rng.uniform(-1, 1, len(X))); E, P = np.linalg.eigh(H); G = np.abs(P) @ np.abs(P).T
        m = max(m, (G * np.exp(4.0 * D))[D <= 6].max())
    print(f"(2) d={d}, ring {Rin} < |x| <= {Rout}, eps={eps}: max over |x-y| <= 6 of sum_n|psi_n(x)||psi_n(y)|e^(4|x-y|) = {m:.1e}, R^(2d+2) = {float(Rout)**(2*d+2):.1e}")


def min_forms(E, gapmin=False):
    """min |k.E|, sum k = 0, |k|_1 <= 4: gaps and |E_a+E_b-E_c-E_d|, {a,b} != {c,d}"""
    n = len(E); i, j = np.triu_indices(n); s = E[i] + E[j]; o = np.argsort(s); s = s[o]; g = np.diff(s)
    return min(g.min(), np.diff(np.sort(E)).min())


for d, Rin, Rout, eps, N in ((1, 8, 16, 0.3, 40000), (1, 8, 16, 1.0, 40000), (2, 2, 4, 0.2, 6000)):
    X = ring_sites(d, Rin, Rout); v = np.empty(N)
    H0, _ = ham(X, eps, np.zeros(len(X)))
    for t in range(N):
        v[t] = min_forms(np.linalg.eigvalsh(H0 + np.diag(rng.uniform(-1, 1, len(X)))))
    v.sort(); et = np.quantile(v, [0.003, 0.03, 0.3]); s1 = np.log(10) / np.log(et[1] / et[0]); s2 = np.log(10) / np.log(et[2] / et[1])
    print(f"(3) d={d}, ring with {len(X)} sites, eps={eps}: quantiles of min|k.E| (|k|_1<=4) at 0.3%, 3%, 30%: {et[0]:.1e} {et[1]:.1e} {et[2]:.1e}; local exponents s = {s1:.2f}, {s2:.2f}")

# (4) count of the sites closer than ell_m to the complement of their ring (exact formula for cubes, l^1 distance to the inner cube bounded by sup distance)
for d, beta in ((1, 0.5), (2, 0.5), (3, 0.25)):
    out = []
    for top in (10, 20, 40, 60):
        L = 2.0 ** 8; miss = tot = 0.0; box = lambda r: (2 * np.floor(r) + 1) ** d
        for m in range(1, top + 1):
            r = 2.0 ** m * L; ri = 2.0 ** (m - 1) * L if m > 1 else None; ell = r ** ((1 + beta) / 2)
            miss += box(r) - box(r - ell) + ((box(ri + ell) - box(ri)) if m > 1 else 0); tot = box(r)
        out.append((miss / tot, miss / tot * r ** ((1 - beta) / 2)))
    print(f"(4) d={d}, beta={beta}, L=2^8, R = 2^18, 2^28, 2^48, 2^68: missing fraction", [f"{a:.1e}" for a, _ in out], "; times R^((1-beta)/2):", [round(float(c), 2) for _, c in out])
# (4), (5), (6): d = 1, rings R_m = 2^m L, one large box
beta, L, M = 0.5, 32, 4
R = [0] + [2 ** m * L for m in range(1, M + 1)]
for trial, eps in enumerate((0.01, 0.01, 0.3, 0.3, 1.0)):
    X = np.arange(-R[M] - 200, R[M] + 201); V = rng.uniform(-1, 1, len(X)); H = np.diag(V) + eps * (np.eye(len(X), k=1) + np.eye(len(X), k=-1))
    w, P = np.linalg.eigh(H); used = {}; worst = 0; nS = ntot = 0; rows = []
    psis = {}
    for m in range(1, M + 1):
        I = np.where((np.abs(X) > (R[m - 1] if m > 1 else -1)) & (np.abs(X) <= R[m]))[0]; e, Q = np.linalg.eigh(H[np.ix_(I, I)]); ell = R[m] ** ((1 + beta) / 2)
        F = np.zeros((len(X), len(I))); F[I] = Q; psis[m] = (I, e, F)
        for i in range(len(I)):
            x = X[np.abs(F[:, i]).argmax()]; dp = R[m] + 1 - abs(x); dm = abs(x) - R[m - 1] if m > 1 else 10 ** 9; ntot += 1
            if min(dp, dm) > ell:
                nS += 1; ov = np.abs(P.T @ F[:, i]); j = int(ov.argmax()); used[j] = used.get(j, 0) + 1
                res = np.linalg.norm(H @ F[:, i] - e[i] * F[:, i]); dist = np.linalg.norm(P[:, j] * np.sign(P[:, j] @ F[:, i]) - F[:, i]); worst = max(worst, dist); rows.append(res)
    print(f"(5) trial {trial}, eps={eps}: modes {ntot}, opened {nS};"
          f" max residual |(H-E_n)psi_n| = {max(rows):.1e}, max distance to an eigenfunction of H = {worst:.1e}, injective: {max(used.values()) == 1}")
    # (6)
    m = 3; I1, e1, F1 = psis[m - 1]; I2, e2, F2 = psis[m]; J = np.concatenate([I1, I2]); spec = np.linalg.eigvalsh(H[np.ix_(J, J)])
    c1 = np.abs(X[np.abs(F1).argmax(0)]); c2 = np.abs(X[np.abs(F2).argmax(0)]); o1 = R[m - 1] + 1 - c1 <= R[m - 1] ** .75; i2 = c2 - R[m - 1] <= R[m] ** .75
    Y = np.concatenate([F1[:, o1], F2[:, i2]], 1); hopp = H - np.diag(V); q = np.concatenate([np.zeros(o1.sum()), np.ones(i2.sum())])
    BB = np.diag(np.concatenate([e1[o1], e2[i2]])) + Y.T @ hopp @ Y * (q[:, None] != q[None, :]); mu = np.linalg.eigvalsh(BB)
    print(f"(6)      block out_2 u in_3 of size {len(mu)}: max |spec(H_Bh) - spec(block + diag)| = {np.abs(np.sort(np.concatenate([mu, e1[~o1], e2[~i2]])) - spec).max():.1e}")
