#!/usr/bin/env python3
"""Audit 2: the quintic equation on the circle (pde_split.c) against the resonant system (2.2).

The resonant system is built here by brute force from the definition (2.1) for the given integer
modes; formula (2.3) and Proposition 6 are not used.
usage: pde_compare.py case   (cases below)
compile first: gcc -O3 -march=native -o /tmp/pde_split pde_split.c /usr/lib/x86_64-linux-gnu/libfftw3.so.3 -lm
"""
import numpy as np, subprocess, sys, time
from scipy.integrate import solve_ivp

def resonant_terms(L):
    S = set(L); T = []
    for n1 in L:
        for n2 in L:
            for n3 in L:
                for m1 in L:
                    for m2 in L:
                        n = n1 + n2 + n3 - m1 - m2
                        if n * n == n1 * n1 + n2 * n2 + n3 * n3 - m1 * m1 - m2 * m2:
                            assert n in S, 'mode set not closed'
                            T.append((n1, n2, n3, m1, m2, n))
    return T

def resonant_solution(L, a0, s, taus):
    ix = {n: i for i, n in enumerate(L)}
    T = np.array([[ix[x] for x in t] for t in resonant_terms(L)])
    n = len(L)
    def f(t, y):
        a = y[:n] + 1j * y[n:]
        w = a[T[:, 0]] * a[T[:, 1]] * a[T[:, 2]] * np.conj(a[T[:, 3]] * a[T[:, 4]])
        d = -1j * s * (np.bincount(T[:, 5], w.real, n) + 1j * np.bincount(T[:, 5], w.imag, n))
        return np.concatenate([d.real, d.imag])
    y0 = np.array([a0[m] for m in L], complex)
    sol = solve_ivp(f, (0, taus[-1]), np.concatenate([y0.real, y0.imag]), method='DOP853', t_eval=taus, rtol=1e-11, atol=1e-13)
    return np.abs(sol.y[:n] + 1j * sol.y[n:]) ** 2, len(T)

def pde(L, a0, s, rho, tau_end, nout, N, dt, order=2):
    args = ['/tmp/pde_split', str(N), repr(dt), str(order), str(s), repr(rho), repr(tau_end), str(nout), str(len(L))]
    for m in L: args += [str(m), repr(float(np.real(a0[m]))), repr(float(np.imag(a0[m])))]
    t0 = time.time()
    r = subprocess.run(args, capture_output=True, text=True, check=True)
    tab = np.array([[float(x) for x in l.split()] for l in r.stdout.strip().splitlines()])
    return tab, r.stderr.strip() + ' (%.0f s)' % (time.time() - t0)

def make(rels, eta, eps=0, shift=0):
    M = [rels[0][0]] + [r[1] for r in rels]
    a = {}
    for j, m in enumerate(M): a[m + shift] = eta if j == 0 else 0.0
    for r in rels:
        for x in r[2:]: a[x + shift] = 1.0
    chain = [m + shift for m in M]
    if eps:
        for k in list(a): a[-k] = eps * a[k]
    return a, chain

CASES = {
    # name: (relations (M_{r-1}, M_r, alpha, beta, g), eta, eps, sign, shift, N, tau_end, [(rho, dt, order)...])
    'J1': ([(6, 7, 3, -2, 0)], 0.1, 0, 1, 0, 64, 0.5, [(0.2, 1e-3, 2), (0.15, 1e-3, 2), (0.1, 1e-3, 2), (0.1, 5e-4, 2), (0.07, 1e-3, 2)]),
    'J1neg': ([(6, 7, 3, -2, 0)], 0.1, 0, -1, 0, 64, 0.5, [(0.15, 1e-3, 2), (0.1, 1e-3, 2), (0.07, 1e-3, 2)]),
    'J1odd': ([(20, 21, 17, 12, 14)], 0.1, -1, 1, 0, 256, 0.5, [(0.12, 3e-4, 2), (0.09, 3e-4, 2), (0.07, 3e-4, 2)]),
    'J1even': ([(20, 21, 17, 12, 14)], 0.1, 1, 1, 0, 256, 0.5, [(0.12, 3e-4, 2), (0.09, 3e-4, 2), (0.07, 3e-4, 2)]),
    'J2': ([(20, 25, 5, -20, -10), (25, 27, 19, 9, 13)], 0.1, 0, 1, 0, 256, 0.6, [(0.12, 3e-4, 2), (0.09, 3e-4, 2), (0.09, 1.5e-4, 2), (0.07, 3e-4, 2)]),
    'J3': ([(0, 4, -12, -32, -24), (4, -1, 44, 19, 34), (-1, 5, -19, -49, -37)], 0.1, 0, 1, 2, 512, 0.6, [(0.10, 0.9e-4, 2), (0.08, 0.9e-4, 2)]),
    # dilation test for Proposition 7: the modes of J1 multiplied by k = 1, 2, 3, 5; the error must not grow with k
    'J1k1': ([(6, 7, 3, -2, 0)], 0.1, 0, 1, 0, 64, 0.5, [(0.15, 1e-3, 2), (0.1, 1e-3, 2)]),
    'J1k2': ([(12, 14, 6, -4, 0)], 0.1, 0, 1, 0, 128, 0.5, [(0.15, 2.5e-4, 2), (0.1, 2.5e-4, 2)]),
    'J1k3': ([(18, 21, 9, -6, 0)], 0.1, 0, 1, 0, 192, 0.5, [(0.15, 1.1e-4, 2), (0.1, 1.1e-4, 2)]),
    'J1k5': ([(30, 35, 15, -10, 0)], 0.1, 0, 1, 0, 320, 0.5, [(0.15, 4e-5, 2)]),
}

if __name__ == '__main__':
    for name in sys.argv[1:]:
        rels, eta, eps, s, shift, N, tend, runs = CASES[name]
        a0, chain = make(rels, eta, eps, shift)
        L = list(a0); nout = 24
        taus = np.linspace(0, tend, nout + 1)
        res, nt = resonant_solution(L, a0, s, taus)
        ic = [L.index(m) for m in chain]
        print('== %s: chain %s, eta=%g, eps=%d, sign=%d, modes %s, %d resonant terms' % (name, chain, eta, eps, s, sorted(L), nt))
        tabs = []
        for rho, dt, order in runs:
            tab, msg = pde(L, a0, s, rho, tend, nout, N, dt, order)
            tabs.append(tab)
            P = tab[:, 1:1 + len(L)].T
            err = np.abs(P - res)
            print('   rho=%.3f: max error of |z_j|^2/eta^2: %.4f  (divided by rho^4: %.0f), max error of the background |a|^2: %.2e, outside %.1e, mass err %.0e | %s' % (
                rho, err[ic].max() / eta ** 2, err[ic].max() / eta ** 2 / rho ** 4, np.delete(err, ic, 0).max(), tab[:, -3].max(), np.abs(tab[:, -2]).max(), msg), flush=True)
        print('   tau     resonant system |z_j|^2/eta^2          PDE, last run')
        P = tabs[-1][:, 1:1 + len(L)].T
        for i in range(0, nout + 1, 3):
            print('   %.3f  ' % taus[i] + ' '.join('%.4f' % (res[k, i] / eta ** 2) for k in ic) + '      ' + ' '.join('%.4f' % (P[k, i] / eta ** 2) for k in ic))
