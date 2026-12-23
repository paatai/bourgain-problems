#!/usr/bin/env python3
"""Lemma 6 of CONSTRUCTOR4-frozen-1350.md.
(A) exact check of (2.6): the resonant part of P = (lam/(p+1)) sum_x |u|^{2p+2}, for p = 1,2,3, three modes, rational psi.
(B) the constant p(p+1)! in the bound of the mixed derivatives, by brute force over the multinomials.
(C) floating point: Anderson eigenfunctions on a chain / a square, small hopping; modes that are theta_p-good;
    the two inequalities of Lemma 6 (part i = 1) and (2.9), cases (F) and (I), worst ratio over all j, n, m, k.
"""
import itertools
import math
import random
from collections import Counter
import numpy as np
import sympy as sp

random.seed(1)


def multinom(al):
    r = math.factorial(sum(al))
    for a in al:
        r //= math.factorial(a)
    return r


# (A)
for p in (1, 2, 3):
    nm, nx = 3, 2
    psi = [[sp.Rational(random.randint(-7, 7), 5) for _ in range(nx)] for _ in range(nm)]
    I = sp.symbols('I1:4')
    # brute force: P_{n,m} = sum_x prod psi; keep {n} = {m}
    Z = 0
    for n in itertools.product(range(nm), repeat=p + 1):
        cn = Counter(n)
        for m in itertools.product(range(nm), repeat=p + 1):
            if Counter(m) != cn:
                continue
            c = sum(sp.prod([psi[a][x] for a in n]) * sp.prod([psi[a][x] for a in m]) for x in range(nx))
            Z += c * sp.prod([I[a] for a in n])
    Z = sp.expand(Z)
    F = 0
    for x in range(nx):
        for al in itertools.product(range(p + 2), repeat=nm):
            if sum(al) == p + 1:
                F += multinom(al) ** 2 * sp.prod([(I[a] * psi[a][x] ** 2) ** al[a] for a in range(nm)])
    print(f"(A) p = {p}: (2.6) exact:", sp.expand(Z - F) == 0)
    assert sp.expand(Z - F) == 0

# (B) d_n d_j of (1/(p+1)) sum binom^2 prod t^al  <=  p (p+1)! g^{p-1}, t >= 0, g = sum t (at psi^2 factors split off)
for p in (1, 2, 3, 4):
    worst = 0
    for _ in range(300):
        t = [random.random() ** 3 for _ in range(4)]
        g = sum(t)
        val = 0.0
        for al in itertools.product(range(p + 2), repeat=4):
            if sum(al) != p + 1 or al[0] < 1 or al[1] < 1:
                continue
            term = multinom(al) ** 2 * al[0] * al[1]
            for a in range(4):
                e = al[a] - (1 if a in (0, 1) else 0)
                term *= t[a] ** e
            val += term
        worst = max(worst, val / (p + 1) / (p * math.factorial(p + 1) * g ** (p - 1)))
    print(f"(B) p = {p}: max of |d_n d_j| / (p(p+1)! g^(p-1)) = {worst:.4f} (must be <= 1)")
    assert worst <= 1 + 1e-12


# (C)
def Z1_hess(p, psi2, y):
    """Hessian of Z_1/lam at I = y (vector over all modes), psi2[n,x] = psi_n(x)^2.  Uses the generating function:
    sum_{|al|=q} binom(q,al)^2 prod t^al = (q!)^2 [s^q] prod_n B(s t_n),  B(u) = sum u^a/(a!)^2."""
    nmod, nx = psi2.shape
    H = np.zeros((nmod, nmod))
    q = p + 1
    fac = [math.factorial(a) for a in range(q + 1)]
    b0 = np.array([1 / fac[a] ** 2 for a in range(q + 1)])
    for x in range(nx):
        t = y * psi2[:, x]
        act = np.nonzero(t)[0]
        # polynomials in s truncated at degree q: product over active modes, and the products without one / two modes
        def mul(A, B):
            return np.convolve(A, B)[:q + 1]
        polys = {n: b0 * t[n] ** np.arange(q + 1) for n in act}
        # derivative polynomials with respect to I_n : d/dI (I psi2)^a = a psi2^a I^{a-1}
        def d1(n):
            a = np.arange(q + 1)
            v = np.zeros(q + 1)
            v[1:] = b0[1:] * a[1:] * psi2[n, x] ** a[1:] * (y[n] ** (a[1:] - 1.0) if y[n] > 0 else (a[1:] == 1))
            return v
        def d2(n):
            a = np.arange(q + 1)
            v = np.zeros(q + 1)
            v[2:] = b0[2:] * a[2:] * (a[2:] - 1) * psi2[n, x] ** a[2:] * (y[n] ** (a[2:] - 2.0) if y[n] > 0 else (a[2:] == 2))
            return v
        for j in act:
            for n in range(nmod):
                rest = np.zeros(q + 1); rest[0] = 1
                for m in act:
                    if m not in (n, j):
                        rest = mul(rest, polys[m])
                if n == j:
                    c = mul(rest, d2(j))[q]
                else:
                    c = mul(mul(rest, d1(j)), d1(n))[q]
                H[n, j] += fac[q] ** 2 * c / (p + 1)
    return H


rng = np.random.default_rng(218)
for (label, nx, hop, build) in (("chain", 240, 0.01, 1), ("square 14x14", 196, 0.004, 2)):
    if build == 1:
        sites = np.arange(nx) - nx // 2
        Hm = np.diag(rng.uniform(-2, 2, nx)) + hop * (np.eye(nx, k=1) + np.eye(nx, k=-1))
        dist0 = np.abs(sites)
    else:
        L = 14
        co = np.array([(i, j) for i in range(L) for j in range(L)]) - L // 2
        D = np.abs(co[:, None, :] - co[None, :, :]).sum(-1)
        Hm = np.diag(rng.uniform(-2, 2, nx)) + hop * (D == 1)
        dist0 = np.abs(co).max(1)
    E, U = np.linalg.eigh(Hm)
    psi2 = (U.T) ** 2
    cen = psi2.argmax(1)
    mx = psi2.max(1)
    for p in (1, 2, 3):
        th = 1 / (200 * 3 ** p * math.factorial(p + 1))
        good = np.nonzero(mx >= 1 - th)[0]
        order = good[np.argsort(dist0[cen[good]])]
        cases = {"F (all good modes within distance 12)": [n for n in order if dist0[cen[n]] <= 12][:12]}
        I_set, last = [], 0
        for n in order:
            r = dist0[cen[n]]
            if r >= 3 and (last == 0 or r >= 2 * last):
                I_set.append(n); last = r
        cases["I (doubling distances from 3)"] = I_set
        for nm, S in cases.items():
            if not S:
                continue
            a = 1e-3
            eta = np.ones(len(S)) if nm.startswith("F") else np.exp(-4 * a * dist0[cen[S]])
            w1 = w2 = 0
            w3 = np.inf
            for trial in range(3):
                y = np.zeros(nx)
                y[S] = eta * rng.uniform(1, 2, len(S))
                Hs = Z1_hess(p, psi2, y)
                for i, j in enumerate(S):
                    ref = p * eta[i] ** (p - 1)
                    dj = Hs[j, j] / ref
                    off = (Hs[:, j].sum() - Hs[j, j]) / ref
                    mxoff = np.delete(Hs[:, j], S).max() / ref
                    # worst case of (2.9): k_j = 1, all other k_s = -1, s1 = s2 = -1 with the worst normal mode twice
                    worst = dj - sum(Hs[s, j] for s in S if s != j) / ref - 2 * mxoff
                    w1 = max(w1, 1 / dj); w2 = max(w2, off); w3 = min(w3, worst)
            print(f"(C) {label}, hopping {hop}, p = {p}, theta_p = {th:.2e}, {len(good)}/{nx} good, S {nm}, |S| = {len(S)}: "
                  f"min d_j^2/(p eta^(p-1)) = {1/w1:.4f} (>= .5), max sum off = {w2:.5f} (<= 1/32 = .03125), (2.9) worst = {w3:.4f} (>= .25)")
            assert 1 / w1 >= 0.5 and w2 <= 1 / 32 and w3 >= 0.25
print("ALL OK")
