#!/usr/bin/env python3
"""Audit script a6: direct test of the PDE against the resonant prediction.
For a closed integer chain (from a5_chains) and amplitudes a_n(0) (low modes 1, z_0=eta, other z_j=0):
  PDE:         i u_t + u_xx = s|u|^4 u,  u(0) = rho * sum a_n(0) e^{inx},  t in [0, T], T = tau/rho^4
  prediction:  resonant system i a' = s R(a) assembled from ALL relations among the modes (exact integers), tau = rho^4 t.
Prints max over time and over the modes of | |u_n(t)|/rho - |a_n(rho^4 t)| |, the final amplitudes, the l1 norm of all other
modes, and the ratio of H^sigma norms ||u(T)||/||u(0)||.
usage: a6_compare.py case rho [scheme h N [k]]
"""
import subprocess
import sys
import time
import numpy as np
from collections import defaultdict
from scipy.integrate import solve_ivp

CASES = {
    # name: (list of steps (M_{r-1}, g, alpha, beta, M_r), eta, tau, shift, N, h, sign)
    'J1': ([(5, -1, -3, 2, 6)], 0.3, 0.30, 0, 64, 1e-3, 1),
    'J1m': ([(5, -1, -3, 2, 6)], 0.3, 0.30, 0, 64, 1e-3, -1),
    'J1b': ([(6, 0, -2, 3, 7)], 0.1, 0.27, 0, 64, 1e-3, 1),
    'J2': ([(27, -13, -21, -3, 29), (29, -1, -11, 14, 34)], 0.1, 0.40, 6, 128, 5e-4, 1),
    'J2b': ([(40, -5, -25, 31, 56), (56, -10, -32, 23, 67)], 0.1, 0.40, 18, 256, 2e-4, 1),
    'S1even': ([(26, -4, -14, 11, 31)], 0.3, 0.27, 0, 256, 2e-4, 1),
    'S1odd': ([(26, -4, -14, 11, 31)], 0.3, 0.27, 0, 256, 2e-4, 1),
    'J3': ([(56, -4, -24, 26, 66), (66, -12, -38, 27, 79), (79, -5, -33, 37, 93)], 0.1, 0.45, 28, 256, 2e-4, 1),
}


def modes_of(steps):
    M = [steps[0][0]] + [s[4] for s in steps]
    low = []
    for s in steps:
        low += [s[2], s[3], s[1]]
    return M, low


def resonant_system(modes, s):
    """all ordered relations n1+n2+n3=n1'+n2'+n with equal squares, n and all entries in modes (exact integers)."""
    n = len(modes)
    left = defaultdict(list)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                a, b, c = modes[i], modes[j], modes[k]
                left[(a + b + c, a * a + b * b + c * c)].append((i, j, k))
    rows = []
    for w in range(n):
        for u in range(n):
            for v in range(n):
                a, b, c = modes[u], modes[v], modes[w]
                for tr in left.get((a + b + c, a * a + b * b + c * c), ()):
                    rows.append(tr + (u, v, w))
    A = np.array(rows)

    def rhs(t, y):
        a = y[:n] + 1j * y[n:]
        c = a.conj()
        val = a[A[:, 0]] * a[A[:, 1]] * a[A[:, 2]] * c[A[:, 3]] * c[A[:, 4]]
        R = np.bincount(A[:, 5], weights=val.real, minlength=n) + 1j * np.bincount(A[:, 5], weights=val.imag, minlength=n)
        d = -1j * s * R
        return np.concatenate([d.real, d.imag])

    return rhs, len(rows)


def run(case, rho, scheme=2, h=None, N=None, nout=60, k=1):
    steps, eta, tau, shift, N0, h0, sg = CASES[case]
    steps = [tuple(k * x for x in s) for s in steps]   # dilation x -> kx of section 3 (k=1: none)
    shift *= k
    N = N or N0
    h = h or h0
    M, low = modes_of(steps)
    modes = M + low
    a0 = np.array([eta] + [0.0] * (len(M) - 1) + [1.0] * len(low), complex)
    if case.startswith('S1'):                          # nu=2: a_{-n} = +-a_n
        modes = modes + [-m for m in modes]
        a0 = np.concatenate([a0, a0 if case.endswith('even') else -a0])
    rhs, nrel = resonant_system(modes, sg)
    tt = np.linspace(0, tau, nout + 1)
    sol = solve_ivp(rhs, (0, tau), np.concatenate([a0.real, a0.imag]), method='DOP853', rtol=1e-11, atol=1e-13, t_eval=tt)
    n = len(modes)
    pred = abs(sol.y[:n] + 1j * sol.y[n:])
    T = tau / rho ** 4
    inp = '%d %d %.17g %.17g %d %d %d %d\n' % (N, scheme, h, T, nout, sg, shift, n)
    inp += ''.join('%d %.17g %.17g\n' % (m, rho * a.real, rho * a.imag) for m, a in zip(modes, a0))
    t0 = time.time()
    out = subprocess.run(['taskset', '-c', '3', '/tmp/a6_pde'], input=inp, capture_output=True, text=True).stdout
    D = np.array([[float(x) for x in l.split()] for l in out.strip().split('\n')])
    U = D[:, 1:1 + n].T / rho
    err = abs(U - pred)
    print('%s k=%d rho=%.3f scheme=%d N=%d h=%.1e T=%.0f (%.0fs) sign=%+d relations=%d: max_t,n | |u_n|/rho-|a_n| | = %.4f (high modes: %.4f)'
          % (case, k, rho, scheme, N, h, T, time.time() - t0, sg, nrel, err.max(), err[:len(M)].max()))
    print('   max over t of l1 norm of the other modes / rho = %.2e ; mass drift %.1e'
          % (D[:, 1 + n].max() / rho, abs(D[:, 2 + n] / D[0, 2 + n] - 1).max()))
    print('   final |z_j| PDE  :', np.round(U[:len(M), -1], 4))
    print('   final |z_j| pred.:', np.round(pred[:len(M), -1], 4))
    ns = np.array(modes, float)
    w = 1 + ns ** 2
    ratios = []
    for q in range(5):
        sig = 2 * (q + 1)
        r_pde = D[-1, 3 + n + q] / D[0, 3 + n + q]
        r_pred = np.sqrt((w ** sig * pred[:, -1] ** 2).sum() / (w ** sig * pred[:, 0] ** 2).sum())
        best = (D[:, 3 + n + q] / D[0, 3 + n + q]).max()
        ratios.append('H^%d: %.3f (pred %.3f; max over t %.3f)' % (sig, r_pde, r_pred, best))
    print('   ||u(T)||/||u(0)||: ' + '; '.join(ratios))
    sys.stdout.flush()
    return D, pred


if __name__ == '__main__':
    case, rho = sys.argv[1], float(sys.argv[2])
    kw = {}
    if len(sys.argv) > 3:
        kw = dict(scheme=int(sys.argv[3]), h=float(sys.argv[4]), N=int(sys.argv[5]))
    if len(sys.argv) > 6:
        kw['k'] = int(sys.argv[6])
    run(case, rho, **kw)
