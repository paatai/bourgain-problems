"""Audit 5C, test c4: exact majorant norm |Y|_{1,r,w} for Y = sum_{x in B} |u_x|^4/2 (p = 1, lam = 1) when TWO modes are opened at once.

u_x = sum_i Phi_{xi} zeta_i + sum_y U_{xy} z_y, zeta_i = (rho_i+y_i)^{1/2} e^{-i theta_i}, rho_i = tau_i del, r = del^{3/4}.
All four parts of | | are computed exactly from the coefficients (series in y_i up to order 14).
Text: d/dy: del^p, r^{-2} d/dtheta: del^{p-1/2}, r^{-1} w d_z: del^{p-1/4}, w w' d_z d_z': del^p  -> slopes 1, 1/2, 3/4, 1 for p = 1.
"""
from collections import defaultdict
from math import exp

import mpmath as mp
import numpy as np
from scipy.special import binom

from c1_lemma12 import ball, lemma12
import random

NY = 14


def mul(p, q):
    r = defaultdict(float)
    for a, c in p.items():
        for b, d in q.items():
            r[tuple(i + j for i, j in zip(a, b))] += c * d
    return r


def norms(Phi, U, tau, dl, w):
    """Phi: (nB,2), U: (nB,nz), w: weights of the nz sites; exponents key = (a1,a2,b1,b2,alpha..,beta..)"""
    nB, nz = U.shape
    r = dl ** 0.75
    rho = np.array(tau) * dl
    K = 4 + 2 * nz
    e = lambda i: tuple(1 if j == i else 0 for j in range(K))
    Y = defaultdict(float)
    for x in range(nB):
        u = {e(i): Phi[x, i] for i in range(2)} | {e(4 + y): U[x, y] for y in range(nz)}
        ub = {e(2 + i): Phi[x, i] for i in range(2)} | {e(4 + nz + y): U[x, y] for y in range(nz)}
        u2, ub2 = mul(u, u), mul(ub, ub)
        for k, c in mul(u2, ub2).items():
            Y[k] += 0.5 * c
    # collect by (k1,k2,alpha,beta): y-series
    co = defaultdict(lambda: np.zeros((NY, NY)))
    for k, c in Y.items():
        a1, a2, b1, b2 = k[:4]
        ser = [np.array([binom(m / 2, l) * rho[i] ** (m / 2) * (r * r / rho[i]) ** l for l in range(NY)]) for i, m in enumerate((a1 + b1, a2 + b2))]
        co[(b1 - a1, b2 - a2) + k[4:]] += c * np.outer(*ser)
    rp = np.ones(NY)                                         # the series is written in eta = y/r^2
    dy = np.zeros(2); dth = np.zeros(2); dz = np.zeros(2 * nz); dzz = np.zeros((2 * nz, 2 * nz))
    ww = np.concatenate((w, w))
    ls = np.arange(NY)
    for k, A in co.items():
        A = np.abs(A)
        zz = np.array(k[2:])
        base = exp(abs(k[0]) + abs(k[1])) * np.prod((r / ww) ** zz)
        full = base * (rp @ A @ rp)
        dy[0] += base * ((ls * rp / r ** 2) @ A @ rp)
        dy[1] += base * (rp @ A @ (ls * rp / r ** 2))
        dth += np.abs(np.array(k[:2])) * full
        g = zz * ww / r
        dz += g * full
        H = np.outer(g, g) - np.diag(zz * (ww / r) ** 2)
        dzz += H * full
    return dy.max(), dth.max() / r ** 2, (ww * dz).max() / r, (np.outer(ww, ww) * dzz).max()


if __name__ == "__main__":
    for S, tau in (([(0,), (1,)], (1.0, 1.0)), ([(0,), (1,)], (1.0, 0.05)), ([(0,), (2,)], (0.3, 1.0))):
        random.seed(7)
        big = ball(1, 10)
        V = {p: mp.mpf(random.uniform(-1, 1)) for p in big}
        V[S[0]], V[S[1]] = mp.mpf("-0.7"), mp.mpf("0.6")
        R = lemma12(V, mp.mpf("0.001"), big, S, 3)
        B = S + R["Bp"]
        Phi = np.array([[float(R["A1"][k, i]) for i in range(2)] for k in range(2)] + [[float(R["F1"][k, i]) for i in range(2)] for k in range(len(R["Bp"]))])
        U = np.array([[float(R["U_S"][k, y]) for y in range(len(R["Bp"]))] for k in range(2)]
                     + [[float(R["U_B"][k, y]) for y in range(len(R["Bp"]))] for k in range(len(R["Bp"]))])
        d = np.array([min(abs(p[0] - j[0]) for j in S) for p in R["Bp"]])
        for name, w in (("w=1", np.ones(len(d))), ("w=w_1", np.exp(0.75 * d))):
            dls = 10.0 ** -np.arange(6, 15, 2)
            T = np.array([norms(Phi, U, tau, dl, w) for dl in dls])
            sl = [np.polyfit(np.log(dls), np.log(T[:, i]), 1)[0] for i in range(4)]
            print(f"S={[j[0] for j in S]} tau={tau} {name}: slopes d_y {sl[0]:.3f} d_theta {sl[1]:.3f} d_z {sl[2]:.3f} d_zz {sl[3]:.3f};"
                  f"  max |Y|/del^(1/2) = {(T.max(1) / dls ** 0.5).max():.1e}", flush=True)
