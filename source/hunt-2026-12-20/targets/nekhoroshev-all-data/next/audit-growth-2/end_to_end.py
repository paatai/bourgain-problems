#!/usr/bin/env python3
"""Audit 2: end-to-end check of sections 1 and 2 of the claim.

rational point near the base point of Lemma 5  ->  integer modes d f_l (big integers, exact)
->  (C1), (C2) by brute force  ->  list of ALL resonant 5-tuples from the definition (2.1)
->  numerical solution of i a' = R(a) with this list (formula (2.3) is not used)
->  comparison with the conclusion (2.4), with the conservation laws and with the reduced system.
usage: end_to_end.py J R den seed
"""
import numpy as np, random, sys, time
from fractions import Fraction as F
from math import lcm
from scipy.integrate import solve_ivp
from rational_points import chain_fine, check
from prop6_check import run

def modes(J, M, al, be, g):
    d = 1
    for x in M + al[1:] + be[1:] + g[1:]: d = lcm(d, x.denominator)
    L = [int(x * d) for x in M] + [int(x * d) for x in al[1:]] + [int(x * d) for x in be[1:]] + [int(x * d) for x in g[1:]]
    return d, L

def resonant_list(L):
    ix = {n: i for i, n in enumerate(L)}
    by = {}
    for a in L:
        for b in L:
            for c in L: by.setdefault((a + b + c, a * a + b * b + c * c), []).append((ix[a], ix[b], ix[c]))
    T = [(x, y, z, u, v, w) for lst in by.values() for (x, y, z) in lst for (u, v, w) in lst]
    return np.array(T)

if __name__ == '__main__':
    J, R, den, seed = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    M, al, be, g = chain_fine(J, R, rng, den)
    for sym in (False, True):
        t0 = time.time()
        nu = 2 if sym else 1
        ok19, d, res = check(J, R, M, al, be, g, sym)
        d, L0 = modes(J, M, al, be, g)
        print('J=%d R=%d nu=%d: (1.9) %s, (C1)+(C2) %s, d has %d digits; M_j = %s (%.0f s)' % (J, R, nu, ok19, res, len(str(d)), ' '.join('%.4f' % float(x) for x in M), time.time() - t0), flush=True)
        if res != 'ok': continue
        for eps in ((1, -1) if sym else (0,)):
            L = L0 + ([-m for m in L0] if sym else [])
            n = len(L); n0 = len(L0)
            T = resonant_list(L)
            eta = 1 / (40 * J); ts = J / 80
            a0 = np.zeros(n, complex); a0[0] = eta; a0[J + 1:n0] = 1
            if sym: a0[n0:] = eps * a0[:n0]
            p1 = nu * (3 * J + eta ** 2)
            def f(t, y):
                a = y[:n] + 1j * y[n:]
                w = a[T[:, 0]] * a[T[:, 1]] * a[T[:, 2]] * np.conj(a[T[:, 3]] * a[T[:, 4]])
                r = np.bincount(T[:, 5], w.real, n) + 1j * np.bincount(T[:, 5], w.imag, n)
                r -= (6 * p1 ** 2 - 3 * np.sum(np.abs(a) ** 4)) * a      # common phase removed (gauge), does not change |a_n|
                r *= -1j
                return np.concatenate([r.real, r.imag])
            sol = solve_ivp(f, (0, ts), np.concatenate([a0.real, a0.imag]), method='DOP853', rtol=1e-10, atol=1e-13)
            a = sol.y[:n, -1] + 1j * sol.y[n:, -1]
            z2 = np.abs(a[:J + 1]) ** 2
            _, dg, _ = run(J, nu, eta, ts, npts=4)
            sym_err = np.abs(a[n0:] - eps * a[:n0]).max() if sym else 0.0
            cons = max(np.abs(np.abs(a[J + 1:2 * J + 1]) ** 2 - (1 - np.array([z2[r:].sum() for r in range(1, J + 1)]))).max(),
                       np.abs(np.abs(a[3 * J + 1:4 * J + 1]) ** 2 - (1 + 2 * np.array([z2[r:].sum() for r in range(1, J + 1)]))).max())
            mean = (np.arange(J + 1) * z2).sum()
            print('   eps=%2d: %d modes, %d resonant 5-tuples, %d evaluations; sum j|z_j|^2/eta^2 = %.6f, bound J/200 = %.4f, reduced system (2.3) gives %.6f; mass/eta^2-1 = %.1e; laws (2.5) %.1e; symmetry %.1e'
                  % (eps, n, len(T), sol.nfev, mean / eta ** 2, J / 200, dg[-1]['mean'] / eta ** 2, z2.sum() / eta ** 2 - 1, cons, sym_err))
            for s in (4, 8):
                w = np.array([abs(float(F(m, d))) ** (2 * s) for m in L])
                hi = np.zeros(n, bool); hi[:J + 1] = True
                if sym: hi[n0:n0 + J + 1] = True
                print('      sigma=%d: sum over the chain of |m/d|^(2 sigma)|a|^2/(nu eta^2): t=0: %.4f, t=t_*: %.4f; low modes at t=0 (same units): %.2e; (4.2) lower bound %.4f'
                      % (s, (w * np.abs(a0) ** 2)[hi].sum() / nu / eta ** 2, (w * np.abs(a) ** 2)[hi].sum() / nu / eta ** 2, (w * np.abs(a0) ** 2)[~hi].sum() / nu / eta ** 2, (1 + J / (400 * R * R)) ** s))
            print('      time %.0f s' % (time.time() - t0), flush=True)
