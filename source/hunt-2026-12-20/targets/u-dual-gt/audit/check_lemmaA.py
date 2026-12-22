#!/usr/bin/env python3
"""Auditor's sanity check of Lemma A (NOT a proof, only a test for a gross error or for growth in N).

Discretization: T -> Z_M, analytic = frequencies 0..M/2-1. The construction of the claim is carried out literally:
  h = u + v with Vh = 0,  Vh = sum_n R_n h_n,  R_n f = z^n P_+(z^{-n} f),
  A = ||u||_{L^1(l^1)}, B = ||v||_{L^p(l^1)}, lambda = A (B/A)^{p'},
  Calderon-Zygmund decomposition (dyadic arcs, height lambda) of g_n = z^{-n} u_n,
  v' = Pi(u^g + v), u' = h - v', Pi k = k - e_0 (x) Vk.
Printed: ||u'||/A, ||v'||/B, the residuals |Vu'|, |Vv'| and the number of selected arcs, for growing N.
Also printed: the weak type constant sup_t t m{|Vu| > t} / ||u||_{L^1(l^1)} (Vinogradov's inequality).
"""
import sys
import numpy as np

rng = np.random.default_rng(12345)
M = 2 ** 13
TH = 2 * np.pi * np.arange(M) / M
Z = np.exp(1j * TH)
FREQ = np.fft.fftfreq(M, 1.0 / M).astype(int)
POS = (FREQ >= 0)


def V(h):
    """h: (N+1, M) array. Returns sum_n R_n h_n on the grid."""
    N1 = h.shape[0]
    H = np.fft.fft(h, axis=1) / M
    n = np.arange(N1)[:, None]
    mask = POS[None, :] & (FREQ[None, :] >= n)
    return np.fft.ifft((H * mask).sum(0)) * M


def nrm(k, p):
    s = np.abs(k).sum(0)
    return (np.mean(s ** p)) ** (1 / p)


def czd(g, lam):
    """dyadic CZ decomposition of g: Z_M -> l^1 at height lam; returns good part and list of arcs."""
    F = np.abs(g).sum(0)
    good = g.copy()
    arcs = []
    stack = [(0, M)]
    assert F.mean() <= lam * (1 + 1e-12)
    while stack:
        a, L = stack.pop()
        if L == 1:
            continue
        for c in (a, a + L // 2):
            l2 = L // 2
            if F[c:c + l2].mean() > lam:
                arcs.append((c, l2))
                good[:, c:c + l2] = g[:, c:c + l2].mean(1, keepdims=True)
            else:
                stack.append((c, l2))
    return good, arcs


def run(N, p, kind):
    pp = p / (p - 1)
    n = np.arange(N + 1)[:, None]
    mod = Z[None, :] ** n
    g = np.zeros((N + 1, M), complex)
    # spikes: atoms with mean zero after the modulation, at random places and scales
    for _ in range(40):
        L = 2 ** rng.integers(1, 7)
        a = rng.integers(0, M // L) * L
        row = rng.integers(0, N + 1, size=min(N + 1, 6))
        val = rng.normal(size=(len(row), L)) + 1j * rng.normal(size=(len(row), L))
        val -= val.mean(1, keepdims=True)
        g[np.ix_(row, np.arange(a, a + L))] += val * (M / L)
    if kind == "mixed":
        # spikes without mean zero, moderate height
        for _ in range(10):
            L = 2 ** rng.integers(6, 9)
            a = rng.integers(0, M // L) * L
            row = rng.integers(0, N + 1, size=min(N + 1, 6))
            val = rng.normal(size=(len(row), 1)) + 1j * rng.normal(size=(len(row), 1))
            g[np.ix_(row, np.arange(a, a + L))] += val * (M / L)
    u = g * mod
    A0 = nrm(u, 1)
    u /= A0
    # atoms: move the integrable function V(atoms) into the 0-th coordinate of u, the rest is compensated in v
    v = np.zeros_like(u)
    for _ in range(30):
        row = rng.integers(0, N + 1)
        k = rng.integers(-60, N + 60)
        v[row] += (rng.normal() + 1j * rng.normal()) * Z ** int(k)
    v *= 1.5 / max(nrm(v, p), 1e-300)
    Vu = V(u)
    w = V(u + v)
    # split the compensating function w at a height: large part into u, small part into v
    t = 6.0
    big = np.abs(w) > t
    u[0] -= w * big
    v[0] -= w * (~big)
    h = u + v
    assert np.abs(V(h)).max() < 1e-7 * (1 + np.abs(h).max())
    A, B = nrm(u, 1), nrm(v, p)
    weak = 0.0
    s = np.sort(np.abs(Vu))[::-1]
    weak = np.max(s * np.arange(1, M + 1) / M)
    if B <= A:
        return None
    lam = A * (B / A) ** pp
    gd, arcs = czd(u * mod.conj(), lam)
    ug = gd * mod
    k = ug + v
    v1 = k.copy()
    v1[0] -= V(k)
    u1 = h - v1
    r = dict(A=A, B=B, lam=lam, arcs=len(arcs), ru=nrm(u1, 1) / A, rv=nrm(v1, p) / B,
             res=max(np.abs(V(u1)).max(), np.abs(V(v1)).max()), weak=weak)
    return r


print("M =", M)
print("  p     N  kind    trials  arcs(mean)  max||u'||/A  max||v'||/B  max residual  max weak-type const")
for p in (1.25, 2.0, 4.0):
    for kind in ("atoms", "mixed"):
        for N in (2, 8, 32, 128, 384):
            rs = [run(N, p, kind) for _ in range(6 if N > 100 else 15)]
            rs = [r for r in rs if r]
            if not rs:
                print(p, N, kind, "no trial with B > A")
                continue
            print("%5.2f %5d  %-6s %5d  %9.1f  %11.3f  %11.3f  %12.2e  %10.3f" % (
                p, N, kind, len(rs), np.mean([r['arcs'] for r in rs]), max(r['ru'] for r in rs),
                max(r['rv'] for r in rs), max(r['res'] for r in rs), max(r['weak'] for r in rs)))
            sys.stdout.flush()
