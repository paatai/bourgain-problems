#!/usr/bin/env python3
"""AUDIT8-KAM, script f.  Where does the number max|C_{n n0}-lam(p+1-p delta)T_{n n0}| = 1.93e-4 in run C1 (line "Prop. 38(e)" of stage 2) come from?
The normal form of stage 1 has removed the monomials alpha != beta of (lam/(p+1)) sum_x |v_x|^{2p+2}, v_x = sum_{a in out_1} psi_a(x) z_a  (the term A_2 in (c3)).
After the rotation z_a = sum_c eta_{ac} q_c these monomials contain also monomials with alpha' = beta', if eta has more than one entry per row.
Prop. 38(e) says that they contribute O(R^C e^{-ell_m}).  Here: exact computation of this contribution for the data of run C1."""
import numpy as np
from itertools import product
from math import factorial
np.set_printoptions(linewidth=160)
p, lam, eps = 2, 1.0, 0.02
V = np.array([0.62, 0.624, -0.35, 0.153, 0.150, -0.352, 0.91, -0.6]); nout = 2
hop = np.eye(4, k=1) + np.eye(4, k=-1)
def ring(v):
    w, Q = np.linalg.eigh(np.diag(v) + eps * hop); o = np.abs(Q).argmax(0).argsort(); return w[o], Q[:, o]
E1, P1 = ring(V[:4]); E2, P2 = ring(V[4:])
out, inn = [2, 3], [0, 1]                                 # the last two modes of ring 1, the first two of ring 2
B = np.diag(np.concatenate([E1[out], E2[inn]])); C = eps * np.outer(P1[3, out], P2[0, inn]); B[:2, 2:] = C; B[2:, :2] = C.T
mu, eta = np.linalg.eigh(B); o = np.abs(eta).argmax(0)
print("mu =", mu.round(6)); print("eta^2 =\n", (eta ** 2).round(4).T)
psi = P1[:, out]                                          # psi_a(x), x in ring 1
def poly_mul(a, b):
    r = {}
    for k, v in a.items():
        for l, w in b.items():
            q = tuple(i + j for i, j in zip(k, l)); r[q] = r.get(q, 0.) + v * w
    return r
def power(lin, e):
    r = {tuple([0] * len(lin)): 1.}
    one = {tuple(int(i == j) for i in range(len(lin))): lin[j] for j in range(len(lin))}
    for _ in range(e): r = poly_mul(r, one)
    return r
nb = 4; full = {}; res = {}
exps = [a for a in product(range(p + 2), repeat=nout) if sum(a) == p + 1]
def zpow(al):                                             # prod_a z_a^{al_a} as a polynomial in q
    r = {tuple([0] * nb): 1.}
    for a in range(nout): r = poly_mul(r, power(eta[a], al[a]))
    return r
Zp = {a: zpow(a) for a in exps}
mult = lambda a: factorial(p + 1) / np.prod([factorial(i) for i in a])
def diag_coef(only_res):                                  # coefficients of the monomials |q^gam|^2
    d = {}
    for a in exps:
        for b in exps:
            if only_res and a != b: continue
            c = lam / (p + 1) * mult(a) * mult(b) * sum(np.prod(psi[x] ** np.array(a)) * np.prod(psi[x] ** np.array(b)) for x in range(4))
            for g, v in Zp[a].items():
                w = Zp[b].get(g)
                if w is not None: d[g] = d.get(g, 0.) + c * v * w
    return d
F, G = diag_coef(False), diag_coef(True)
D = np.zeros((nb, nb))
for n in range(nb):
    for m in range(nb):
        g = [0] * nb; g[m] += p; g[n] += 1; D[n, m] = (F[tuple(g)] - G[tuple(g)]) * (p + 1 if n == m else 1)
psiD = psi @ eta[:nout]                                    # psi^D_n on ring 1
T = (psiD ** 2).T @ (psiD ** (2 * p)); FT = np.array([[lam * (p + 1 - p * (n == m)) * T[n, m] for m in range(nb)] for n in range(nb)])
f = np.array([[F[tuple(int(i == m) * p + int(i == n) for i in range(nb))] * (p + 1 if n == m else 1) for m in range(nb)] for n in range(nb)])
print("full polynomial against lam(p+1-p delta)T on ring 1: %.1e" % np.abs(f - FT).max())
print("contribution of the removed monomials A_2 to C_{n n0} (rows n, columns n0):\n", D)
print("largest entry: %.3e   (run C1: 1.93e-04; run C1n without the normal form of stage 1: 1.8e-07)" % np.abs(D).max())
small = np.sort(np.abs(eta[:nout]), axis=1); print("|eta_{ac}| for a in out_1, sorted:\n", small)
