#!/usr/bin/env python3
"""Lemma 5, (Z2) and (Z4) for the REAL second term Z_2 of the normal form (p = 1, i = 2, r = 3).
   Z_2 = resonant part of (1/2){P+Z_1, F_1}  (Birkhoff step 2).  With I_l = h e^{-4a|x_l|} the text claims
       (Z4)  sum_n |d_n d_m Z_2(I)| <= C (1+|x_m|)^A h e^{-4a|x_m|}     for every mode m,
   that is: the twist of a FAR tangential mode is not disturbed by the large amplitudes near 0 (this is what makes (2.9)
   uniform in the mode).  Also the relative size against the twist lam T_mm of Z_1, for h = 2 delta^2.
   And the comparison of Z_2 with second order perturbation theory for the one-mode term (sign and normalization)."""
import itertools
import math
import numpy as np


def sym(T, r):
    out = np.zeros_like(T)
    for p1 in itertools.permutations(range(r)):
        for p2 in itertools.permutations(range(r)):
            out += T.transpose(*p1, *[r + j for j in p2])
    return out / math.factorial(r) ** 2


def z2(NS, hop, seed):
    rng = np.random.default_rng(seed)
    V = rng.uniform(-2, 2, NS)
    H = np.diag(V) + hop * (np.eye(NS, k=1) + np.eye(NS, k=-1))
    E, U = np.linalg.eigh(H)
    cen = np.abs(U).argmax(0)
    if sorted(cen) != list(range(NS)):
        return None
    o = np.argsort(cen)
    E, psi = E[o], U[:, o].T
    P2 = np.einsum('ax,bx,cx,dx->abcd', psi, psi, psi, psi) / 2
    n = np.arange(NS)
    a, b, c, d = np.ix_(n, n, n, n)
    res = ((a == c) & (b == d)) | ((a == d) & (b == c))
    dE = E[a] + E[b] - E[c] - E[d]
    Z1 = np.where(res, P2, 0)
    F1i = np.where(res, 0, P2 / np.where(res, 1, dE))                # F_1 = i * F1i
    G = (Z1 + P2) / 2
    A = np.tensordot(G, F1i, axes=([0], [2])).transpose(0, 3, 4, 1, 2, 5)
    B = np.tensordot(G, F1i, axes=([2], [0])).transpose(0, 1, 3, 2, 4, 5)
    P3 = sym(4 * (A - B), 3)                                         # {G, i F1i} = -i*i*4*(A-B)
    # zeta_{nml}: coefficient of I_n I_m I_l as a symmetric tensor, Z_2 = sum zeta_{nml} I_n I_m I_l
    zeta = np.zeros((NS,) * 3)
    for pm in itertools.permutations(range(3)):
        idx = [None] * 6
        nn = np.ix_(n, n, n)
        idx[0], idx[1], idx[2] = nn
        for j in range(3):
            idx[3 + j] = nn[pm[j]]
        zeta += P3[tuple(idx)]
    # each multiset of equal lower and upper indices is counted (number of coincidences) times: correct by multiplicity
    mult = np.zeros((NS,) * 3)
    nn = np.ix_(n, n, n)
    for pm in itertools.permutations(range(3)):
        mult += (nn[pm[0]] == nn[0]) & (nn[pm[1]] == nn[1]) & (nn[pm[2]] == nn[2])
    zeta = zeta / mult
    T = np.einsum('ax,bx->ab', psi ** 2, psi ** 2)
    return E, psi, zeta, T, H


# normalization test: one-mode value.  The nonlinear standing wave u = e^{-i w t} phi with sum phi^2 = N has
# w = dH/dN with H(N) = E N + T_mm N^2/2 + zeta_mmm N^3 + O(N^4) along the branch, if all other actions vanish.
E, psi, zeta, T, H = z2(6, 0.05, 4)
m = 2
vals = []
for N in (0.004, 0.002, 0.001):
    phi, w = np.sqrt(N) * psi[m].copy(), E[m]
    for _ in range(60):                                              # Newton for (H + phi^2 - w) phi = 0, |phi|^2 = N
        r = np.concatenate([(H @ phi) + phi ** 3 - w * phi, [phi @ phi - N]])
        Jm = np.block([[H + np.diag(3 * phi ** 2) - w * np.eye(6), -phi[:, None]], [2 * phi[None, :], np.zeros((1, 1))]])
        s = np.linalg.solve(Jm, -r)
        phi, w = phi + s[:6], w + s[6]
    vals.append((w - E[m] - T[m, m] * N) / (3 * N ** 2))
extr = (8 * vals[2] - 6 * vals[1] + vals[0]) / 3                     # Richardson, two terms
print("one-mode coefficient of Z_2: from the nonlinear eigenvalue (N = .004,.002,.001):", ["%.8f" % v for v in vals], " extrapolated %.8f" % extr, " zeta_mmm = %.8f" % zeta[m, m, m])
ok = abs(extr - zeta[m, m, m]) < 1e-3 * abs(zeta[m, m, m])

NS, hop, a = 13, 0.02, 0.15
x = np.arange(NS)
h = 1.0
rows4, rows2, rel = [], [], []
for seed in range(1, 41):
    r = z2(NS, hop, seed)
    if r is None:
        continue
    E, psi, zeta, T, H = r
    I = h * np.exp(-4 * a * x)
    # second derivatives d_n d_m of sum zeta I I I = 6 sum_l zeta_nml I_l
    dd = 6 * np.einsum('nml,l->nm', zeta, I)
    s = np.abs(dd).sum(0)
    rows2.append(np.log10(s))
    rows4.append(np.log10(s / (h * np.exp(-4 * a * x))))
    rel.append(np.log10(s / np.diag(T)))
rows4, rows2 = np.array(rows4), np.array(rows2)
print(f"{len(rows4)} chains of {NS} sites, hopping {hop}, a = {a}, I_l = e^(-4a|x_l|) (h = 1)")
print("mean log10 sum_n|d_n d_m Z_2|                  over m = 0..12:", " ".join(f"{v:5.2f}" for v in rows2.mean(0)))
print("mean log10 sum_n|d_n d_m Z_2| e^{4a|x_m|}/h   over m = 0..12:", " ".join(f"{v:5.2f}" for v in rows4.mean(0)))
print("max  log10 of the same                        over m = 0..12:", " ".join(f"{v:5.2f}" for v in rows4.max(0)))
sl = np.polyfit(x, rows4.mean(0), 1)[0]
print(f"slope per site of the mean = {sl:.3f} (claim: no exponential growth; slope of sum itself {np.polyfit(x, rows2.mean(0), 1)[0]:.3f}, e^(-4a|x|) has {-4*a/np.log(10):.3f})")
ok = ok and sl < 0.03
print("ALL OK" if ok else "PROBLEM")
