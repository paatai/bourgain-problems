#!/usr/bin/env python3
"""Audit 2: section 4 of the claim with its own constants (reduced system only, not the differential equation).

For given sigma and A: N, R, J, eta exactly as in section 4.  M_j, alpha_r, beta_r, g_r are taken at the base
point of Lemma 5 (g_r = 0, xi_r = 1 + R M_{r-1}); the rational point of the proof is as close to it as one likes.
Part 1: full nonlinear system (2.3) up to t_* = J/80, integrated with DOP853.
Part 2: the closed form for the frozen background (free_hopping.py), for larger J.
Printed: (4.1), sum j |z_j|^2 / eta^2 against (2.4), and the ratio of the homogeneous norms
    G^2 = sum_l |f_l|^(2 sigma) |a_l(t_*)|^2 / sum_l |f_l|^(2 sigma) |a_l(0)|^2 ,
which is the square of the growth factor of the H^sigma norm for k -> infinity.
"""
import math, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import jv

def constants(sigma, A):
    N = 1
    while (1 + N) ** sigma < 2 ** (sigma + 2) * A * A: N += 1
    R = 1
    while 4800 * (400.0 * N) ** 3 * 4.0 ** sigma * float(R) ** (6 - 2 * sigma) > 1: R += 1
    J = 400 * N * R * R
    return N, R, J, 1 / (40 * J)

def base_point(J, R):
    M = np.empty(J + 1); M[0] = 1.0; al = np.full(J, 1.0 / R); be = np.empty(J)
    for r in range(1, J + 1):
        m = M[r - 1]; be[r - 1] = -m / (1 + R * m); M[r] = m + al[r - 1] + be[r - 1]
    return M, al, be

def full(J, eta, nu, tend):
    p1 = nu * (3 * J + eta ** 2)
    n = 4 * J + 1
    # z = eta * zeta; the low modes rotate with the constant frequency varpi(1), which is removed (it drops out of (2.3))
    def f(t, y):
        c = y[:n] + 1j * y[n:]
        z, B, C, D = c[:J + 1], c[J + 1:2 * J + 1], c[2 * J + 1:3 * J + 1], c[3 * J + 1:]
        D2 = D * D; Gam = B * C * np.conj(D2)
        Iz = eta ** 2 * np.abs(z) ** 2
        Rz = (4 * Iz ** 2 - 6 * p1 * Iz) * z
        Rz[1:] += 6 * Gam * z[:-1]; Rz[:-1] += 6 * np.conj(Gam) * z[1:]
        com = eta ** 2 * z[1:] * np.conj(z[:-1])
        def det(w):
            I = np.abs(w) ** 2
            return (I - 1) * (4 * (I + 1) - 6 * p1)
        RB = det(B) * B + 6 * com * D2 * np.conj(C)
        RC = det(C) * C + 6 * com * D2 * np.conj(B)
        RD = det(D) * D + 12 * np.conj(com) * B * C * np.conj(D)
        d = -1j * np.concatenate([Rz, RB, RC, RD])
        return np.concatenate([d.real, d.imag])
    c0 = np.concatenate([[1.0], np.zeros(J), np.ones(3 * J)]).astype(complex)
    s = solve_ivp(f, (0, tend), np.concatenate([c0.real, c0.imag]), method='DOP853', rtol=1e-9, atol=1e-13, t_eval=[tend])
    c = s.y[:n, -1] + 1j * s.y[n:, -1]
    return np.abs(c[:J + 1]) ** 2, np.abs(c[J + 1:2 * J + 1]) ** 2, np.abs(c[2 * J + 1:3 * J + 1]) ** 2, np.abs(c[3 * J + 1:]) ** 2, s.nfev

def frozen(J, t):
    x = 12 * t; m = min(J, int(x + 60 * x ** (1 / 3) + 60)); j = np.arange(m + 1)
    w = np.zeros(J + 1); w[:m + 1] = (2 * (j + 1) * jv(j + 1, x) / x) ** 2
    return w

def logsum(M, w, sigma):
    q = w > 0
    e = 2 * sigma * np.log(M[q]) + np.log(w[q]); m = e.max()
    return m + math.log(np.exp(e - m).sum())

def report(sigma, A, N, R, J, eta, w, M, al, be, lowend, tag):
    low0 = ((np.abs(al) ** (2 * sigma)).sum() + (np.abs(be) ** (2 * sigma)).sum()) / eta ** 2
    mean = (np.arange(J + 1) * w).sum()
    lg = logsum(M, w, sigma)
    start = math.log(1 + low0)
    G = 0.5 * (lg - start)
    print('  %s: mass-1 = %.1e; sum j|z_j|^2/eta^2 = %.2f = %.2f x (J/200); low modes at t=0 (units eta^2) %.2e, bound (4.1) %.3f' % (
        tag, w.sum() - 1, mean, mean / (J / 200), low0, 3 * J * (2.0 / R) ** (2 * sigma) / eta ** 2))
    print('     M_j at the front j = %d: %.3f;  sum M_j^(2 sigma)|z_j|^2/eta^2 = 10^%.2f, lower bound (4.2) (1+N)^sigma = 10^%.2f' % (
        int(12 * J / 80), M[min(J, int(12 * J / 80))], lg / math.log(10), sigma * math.log10(1 + N)))
    print('     growth factor G of the norm = 10^%.2f, required A = %g %s' % (G / math.log(10), A, lowend), flush=True)

if __name__ == '__main__':
    for sigma, A in ((44, 2), (30, 2), (30, 1000)):
        N, R, J, eta = constants(sigma, A); t0 = time.time()
        print('sigma=%g A=%g: N=%d R=%d J=%d eta=%.2e t_*=%g' % (sigma, A, N, R, J, eta, J / 80), flush=True)
        M, al, be = base_point(J, R)
        assert (M ** 2 >= 1 + np.arange(J + 1) / (2 * R * R)).all() and max(np.abs(al).max(), np.abs(be).max()) <= 2 / R
        w, IB, IC, ID, nfev = full(J, eta, 1, J / 80)
        T = np.cumsum(w[::-1])[::-1][1:] * eta ** 2
        cons = max(np.abs(IB - 1 + T).max(), np.abs(IC - 1 + T).max(), np.abs(ID - 1 - 2 * T).max())
        report(sigma, A, N, R, J, eta, w, M, al, be, '(conservation laws (2.5) up to %.1e, %d evaluations, %.0f s)' % (cons, nfev, time.time() - t0), 'full system (2.3)')
        wf = frozen(J, J / 80)
        report(sigma, A, N, R, J, eta, wf, M, al, be, '', 'frozen background, closed form')
        print('     largest difference of |z_j|^2/eta^2 between the two: %.1e' % np.abs(w - wf).max(), flush=True)
    for sigma, A in ((10, 2), (8, 2), (7, 2)):
        N, R, J, eta = constants(sigma, A)
        print('sigma=%g A=%g: N=%d R=%d J=%d eta=%.2e t_*=%g' % (sigma, A, N, R, J, eta, J / 80), flush=True)
        if J > 6e7: print('  too long for this script'); continue
        M, al, be = base_point(J, R)
        report(sigma, A, N, R, J, eta, frozen(J, J / 80), M, al, be, '', 'frozen background, closed form')
