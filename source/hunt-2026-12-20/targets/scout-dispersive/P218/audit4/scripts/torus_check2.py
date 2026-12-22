#!/usr/bin/env python3
"""Sanity check of Theorem D on a small lattice (d = 1, L sites, fixed nonzero hopping, b = 3 excited theta_p-good modes).
A quasi-periodic solution u(th) = sum_k uh(k) e^{ik.th}, sum k_s = -1, is computed by harmonic balance (Picard iteration in
the eigenbasis of H; the amplitudes a_s = <uh(-e_s),psi_s> are prescribed, omega is an unknown).  Checked:
  1. omega_s - E_s = d_sZ_1(I) + O(delta^{4p}) with Z_1 from (2.6), I_s = a_s^2          (frequency map and twist)
  2. the components in the modes n not in S are O(delta^{2p+1})
  3. the harmonic-balance solution agrees with a direct integration of (NLS)
  4. Lemma 6 for Z_1: the two inequalities, with exact second derivatives, for all modes n
The potential is chosen (random search) so that the small divisors of the first step are not too small: delta_0 depends on V."""
import itertools
import sys
from math import factorial
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(11)
L, lam = 8, 1.0


def multinom(al):
    c = factorial(sum(al))
    for a in al:
        c //= factorial(a)
    return c


def divisor(E, S, p):
    """min |E_{s_1}+..+E_{s_{p+1}}-E_{t_1}-..-E_{t_p}-E_n| over non-resonant choices, s_i, t_i in S, n any mode"""
    best = 9.
    for s in itertools.combinations_with_replacement(S, p + 1):
        for t in itertools.combinations_with_replacement(S, p):
            for n in range(L):
                if sorted(s) != sorted(t + (n,)):
                    best = min(best, abs(sum(E[i] for i in s) - sum(E[i] for i in t) - E[n]))
    return best


def setup(p, eps, tries):
    thp = 1 / (200 * 3**p * factorial(p + 1))
    best = None
    for _ in range(tries):
        V = rng.uniform(-1, 1, L)
        E, U = np.linalg.eigh(np.diag(V) + eps * (np.eye(L, k=1) + np.eye(L, k=-1)))
        good = [n for n in range(L) if (U[:, n]**2).max() >= 1 - thp]
        if len(good) < 3:
            continue
        S = [int(i) for i in rng.choice(good, 3, replace=False)]
        g = divisor(E, S, p)
        if best is None or g > best[0]:
            best = (g, V, E, U.T, S, len(good))
    return (thp,) + best


def grad_hess(psi, modes, I, p, j):
    """d_jZ_1 and d_j d_n Z_1 for n in modes, at the actions I (list parallel to modes); exact sums from (2.6)"""
    w = psi[modes]**2
    I = np.array(I, float)
    g, h = 0., np.zeros(len(modes))
    for al in itertools.product(range(p + 2), repeat=len(modes)):
        if sum(al) != p + 1 or al[j] == 0:
            continue
        c = lam / (p + 1) * multinom(al)**2 * np.prod(w**np.array(al)[:, None], axis=0).sum()
        be = list(al)
        be[j] -= 1
        g += c * al[j] * np.prod(I**np.array(be))
        for n in range(len(modes)):
            if be[n]:
                b2 = list(be)
                b2[n] -= 1
                h[n] += c * al[j] * be[n] * np.prod(I**np.array(b2))
    return g, h


def torus(H, E, psi, S, a, p, M=16, it=3000):
    """index (m2,m3) of the M x M grid means k = (-1-m2-m3, m2, m3)"""
    fr = np.fft.fftfreq(M, 1 / M).astype(int)
    m2, m3 = np.meshgrid(fr, fr, indexing='ij')
    k1 = -1 - m2 - m3
    res = [(0, 0), (-1 % M, 0), (0, -1 % M)]
    keep = (np.abs(m2) <= M // 2 - 1) & (np.abs(m3) <= M // 2 - 1)
    c = np.zeros((L, M, M), complex)
    for i, s in enumerate(S):
        c[s][res[i]] = a[i]
    om = E[S].copy()

    def nonlin(c):
        ux = np.tensordot(psi.T, c, axes=(1, 0))
        w = np.fft.ifft2(ux, axes=(1, 2)) * M * M
        return ux, np.fft.fft2(lam * np.abs(w)**(2 * p) * w, axes=(1, 2)) / M / M

    for _ in range(it):
        Nn = np.tensordot(psi, nonlin(c)[1], axes=(1, 0))
        omn = np.array([E[s] + (Nn[s][res[i]] / a[i]).real for i, s in enumerate(S)])
        kom = k1 * omn[0] + m2 * omn[1] + m3 * omn[2]
        cn = np.zeros_like(c)
        for n in range(L):
            div = -kom - E[n]
            if n in S:
                div[res[S.index(n)]] = 1
            cn[n] = np.where(keep, Nn[n] / div, 0)
        for i, s in enumerate(S):
            cn[s][res[i]] = a[i]
        d = np.abs(cn - c).max() + np.abs(omn - om).max()
        c, om = cn, omn
        if d < 1e-16 or not d < 10:
            break
    ux, Nh = nonlin(c)
    kom = k1 * om[0] + m2 * om[1] + m3 * om[2]
    r = np.abs(-kom * ux - np.tensordot(H, ux, axes=(1, 0)) - Nh).max()
    return om, c, r, (lambda t: (np.exp(1j * kom * t)[None] * ux).sum(axis=(1, 2)))


for p, eps, tries, deltas, T in ((1, 0.012, 3000, (0.1, 0.05, 0.025), 2000.), (2, 0.004, 1500, (0.3, 0.2, 0.14), 2000.)):
    thp, gap, V, E, psi, S, ng = setup(p, eps, tries)
    H = np.diag(V) + eps * (np.eye(L, k=1) + np.eye(L, k=-1))
    print(f'p={p}: theta_p={thp:.2e}, hopping {eps}, {L} sites, {ng} good modes; S centred at {[int(np.argmax(psi[s]**2)) for s in S]}, first divisors >= {gap:.3f}')
    for de in deltas:
        a = de * np.sqrt(np.array([1.0, 1.7, 1.3]))
        om, c, r, ev = torus(H, E, psi, S, a, p)
        pred = np.array([grad_hess(psi, S, a**2, p, j)[0] for j in range(3)])
        err = np.abs(om - E[S] - pred).max()
        off = max(np.abs(c[n]).max() for n in range(L) if n not in S)
        print(f'   delta={de}: omega-E = {om - E[S]}, dZ_1 = {pred}, difference {err:.2e} = {err / de**(4 * p):.2e} delta^{4 * p};'
              f' modes outside S {off:.1e} = {off / de**(2 * p + 1):.3f} delta^{2 * p + 1}; residual {r:.1e}')
        sys.stdout.flush()
        if de == deltas[0]:
            f = lambda t, u: -1j * (H @ u + lam * np.abs(u)**(2 * p) * u)
            sol = solve_ivp(f, (0, T), ev(0.).astype(complex), method='DOP853', rtol=1e-12, atol=1e-14, t_eval=[T / 2, T])
            print('      direct integration (NLS): max difference at t =', sol.t, 'is', [f'{np.abs(sol.y[:, i] - ev(t)).max():.1e}' for i, t in enumerate(sol.t)])
    md, mo = 9., 0.
    for _ in range(40):
        y = list(rng.uniform(1, 2, 3))                 # eta_s = 1
        for j in range(3):
            tot = 0.
            for n in range(L):
                modes = list(S) if n in S else list(S) + [n]
                h = grad_hess(psi, modes, y + ([] if n in S else [0.]), p, j)[1][modes.index(n)] / (p * lam)
                if n == S[j]:
                    md = min(md, h)
                else:
                    tot += abs(h)
            mo = max(mo, tot)
    print(f'   Lemma 6 for Z_1, eta = 1: min d_j^2Z_1/(p lam) = {md:.4f} (claimed >= 0.99); max sum_(n != j)|d_nd_jZ_1|/(p lam) = {mo:.6f} (claimed <= {1 / 200})')
    sys.stdout.flush()
