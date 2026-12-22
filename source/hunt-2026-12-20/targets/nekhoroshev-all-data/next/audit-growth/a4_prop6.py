#!/usr/bin/env python3
"""Audit script a4: Proposition 6, numerically, every intermediate inequality of the proof.
Own code.  Two different right hand sides:
  RAW: the resonant system assembled from the list of ALL relations in L (or L u -L) (from definition (2.1)),
       found by exhaustive search at a generic point modulo p -- it does not use (2.3);  J=5 only.
  F23: formula (2.3) with the common phase omega_c removed (gauge).
Integrator: DOP853, rtol 1e-12.
Prints for each J, nu:  min over [0,t*] of X''/eta^2 (proof: >=64), X''(formula 2.11) against a finite difference
of X', max |Gamma-dot|/(J eta^2) (proof <= 218), max |Kz|^2/eta^2 (proof <= 36+917 J^2 eta^2),
max J|z_J|^2/eta^2 (proof: 145 J|z_J|^2 <= 0.3 eta^2), conserved quantities, final sum j|z_j|^2 against J eta^2/200.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp


def rhs_factory(J, nu):
    def split(y):
        c = y[: y.size // 2] + 1j * y[y.size // 2:]
        return c[: J + 1], c[J + 1: 2 * J + 1], c[2 * J + 1: 3 * J + 1], c[3 * J + 1:]

    def rhs(t, y):
        z, B, C, D = split(y)
        p1 = nu * (np.sum(abs(z) ** 2) + np.sum(abs(B) ** 2 + abs(C) ** 2 + abs(D) ** 2))
        w = lambda v: 4 * abs(v) ** 4 - 6 * p1 * abs(v) ** 2
        G = B * C * np.conj(D) ** 2
        Rz = w(z) * z
        Rz[1:] += 6 * G * z[:-1]
        Rz[:-1] += 6 * np.conj(G) * z[1:]
        zz = z[1:] * np.conj(z[:-1])
        RB = w(B) * B + 6 * zz * D ** 2 * np.conj(C)
        RC = w(C) * C + 6 * zz * D ** 2 * np.conj(B)
        RD = w(D) * D + 12 * np.conj(zz) * B * C * np.conj(D)
        d = -1j * np.concatenate([Rz, RB, RC, RD])
        return np.concatenate([d.real, d.imag])

    return rhs, split


def ops(J, nu, z, B, C, D, dGam):
    """matrices of step 3"""
    G = B * C * np.conj(D) ** 2
    p1 = nu * (np.sum(abs(z) ** 2) + np.sum(abs(B) ** 2 + abs(C) ** 2 + abs(D) ** 2))
    S = np.diag(np.conj(G), 1)          # (Sz)_j = conj(Gamma_{j+1}) z_{j+1}
    dS = np.diag(np.conj(dGam), 1)
    Sa = S.conj().T
    K = 6 * (S + Sa)
    V = 6j * (S - Sa)
    dV = 6j * (dS - dS.conj().T)
    dK = 6 * (dS + dS.conj().T)
    X = np.diag(np.arange(J + 1.0))
    E = np.diag(4 * abs(z) ** 4 - 6 * p1 * abs(z) ** 2)
    return K, V, dK, dV, X, E, G, p1


def analyse(J, nu, eta, nt=81, T=None):
    rhs, split = rhs_factory(J, nu)
    y0 = np.zeros(4 * J + 1, complex)
    y0[0] = eta
    y0[J + 1:] = 1
    y0 = np.concatenate([y0.real, y0.imag])
    ts = J / 80 if T is None else T
    tt = np.linspace(0, ts, nt)
    sol = solve_ivp(rhs, (0, ts), y0, method='DOP853', rtol=1e-12, atol=1e-15, t_eval=tt, dense_output=False)
    assert sol.success
    res = dict(minXpp=1e9, maxdG=0, maxK=0, maxzJ=0, cons=0, fd=0, minratio=1e9, g6lo=1e9, g6hi=0)
    Xs = []

    def Xprime(y):
        z, B, C, D = split(y)
        K, V, dK, dV, X, E, G, p1 = ops(J, nu, z, B, C, D, np.zeros(J, complex))
        return (z.conj() @ (X @ V + V @ X) @ z).real

    for i, t in enumerate(tt):
        y = sol.y[:, i]
        z, B, C, D = split(y)
        dy = rhs(t, y)
        dz, dB, dC, dD = split(dy)
        dG = dB * C * np.conj(D) ** 2 + B * dC * np.conj(D) ** 2 + 2 * B * C * np.conj(D) * np.conj(dD)
        K, V, dK, dV, X, E, G, p1 = ops(J, nu, z, B, C, D, dG)
        N = 1j * (E @ V - V @ E) + dV
        iKV = 1j * (K @ V - V @ K)
        Xpp = (z.conj() @ (2 * V @ V + X @ iKV + iKV @ X + X @ N + N @ X) @ z).real
        Xs.append((z.conj() @ X @ X @ z).real)
        res['minXpp'] = min(res['minXpp'], Xpp / eta ** 2)
        res['maxdG'] = max(res['maxdG'], np.max(abs(dG)) / (J * eta ** 2))
        res['maxK'] = max(res['maxK'], np.linalg.norm(K @ z) ** 2 / eta ** 2)
        res['maxzJ'] = max(res['maxzJ'], 145 * J * abs(z[J]) ** 2 / eta ** 2)
        Tr = np.cumsum((abs(z) ** 2)[::-1])[::-1][1:]
        res['cons'] = max(res['cons'], abs(np.sum(abs(z) ** 2) - eta ** 2) / eta ** 2,
                          np.max(abs(abs(B) ** 2 - 1 + Tr)), np.max(abs(abs(C) ** 2 - 1 + Tr)),
                          np.max(abs(abs(D) ** 2 - 1 - 2 * Tr)), abs(p1 - nu * (3 * J + eta ** 2)))
        res['g6lo'] = min(res['g6lo'], np.min(abs(G)) - 1)
        res['g6hi'] = max(res['g6hi'], (np.max(abs(G)) - 1) / eta ** 2)
        if t > 0:
            res['minratio'] = min(res['minratio'], Xs[-1] / (32 * eta ** 2 * t ** 2))
        if i in (0, nt // 3, 2 * nt // 3, nt - 1):
            h = 1e-4
            s1 = solve_ivp(rhs, (0, h), y, method='DOP853', rtol=1e-13, atol=1e-16).y[:, -1]
            s2 = solve_ivp(lambda t, y: -rhs(t, y), (0, h), y, method='DOP853', rtol=1e-13, atol=1e-16).y[:, -1]
            fd = (Xprime(s1) - Xprime(s2)) / (2 * h)
            res['fd'] = max(res['fd'], abs(fd - Xpp) / eta ** 2)
    z = split(sol.y[:, -1])[0]
    jm = np.sum(np.arange(J + 1) * abs(z) ** 2) / eta ** 2
    res['final'] = jm / (J / 200)
    res['Xfinal'] = Xs[-1] / (J ** 2 * eta ** 2 / 200)
    return res, z, sol


# ---------- RAW system for J=5 from exhaustive relation search ----------
def raw_check(J, nu, eps, eta):
    P = 2 ** 61 - 1
    import random
    from a1_identities import chain_mod, labels
    random.seed(5)
    labs = labels(J)
    fs = []
    for _ in range(2):
        f = chain_mod([random.randrange(2, P) for _ in range(J)], [random.randrange(P) for _ in range(J)])
        v = [f[l] for l in labs]
        if nu == 2:
            v = v + [(-x) % P for x in v]
        fs.append(v)
    n = len(fs[0])
    from collections import defaultdict
    # ordered: group left triples by (sum, sumsq) at both points; for each target w and pair (u,v): key = n_u+n_v+n_w etc
    left = defaultdict(list)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                key = tuple(((v[i] + v[j] + v[k]) % P, (v[i] ** 2 + v[j] ** 2 + v[k] ** 2) % P) for v in fs)
                left[key].append((i, j, k))
    rows = []
    for w in range(n):
        for u in range(n):
            for x in range(n):
                key = tuple(((v[u] + v[x] + v[w]) % P, (v[u] ** 2 + v[x] ** 2 + v[w] ** 2) % P) for v in fs)
                for tr in left.get(key, ()):
                    rows.append(tr + (u, x, w))
    A = np.array(rows)
    print('RAW J=%d nu=%d: %d ordered resonant six-tuples' % (J, nu, len(rows)))

    def rhs(t, y):
        a = y[:n] + 1j * y[n:]
        c = a.conj()
        val = a[A[:, 0]] * a[A[:, 1]] * a[A[:, 2]] * c[A[:, 3]] * c[A[:, 4]]
        R = np.bincount(A[:, 5], weights=val.real, minlength=n) + 1j * np.bincount(A[:, 5], weights=val.imag, minlength=n)
        # remove the common phase omega_c by gauge
        I = abs(a) ** 2
        wc = 6 * I.sum() ** 2 - 3 * (I ** 2).sum()
        d = -1j * (R - wc * a)
        return np.concatenate([d.real, d.imag])

    a0 = np.ones(len(labs), complex)
    a0[: J + 1] = 0
    a0[0] = eta
    if nu == 2:
        a0 = np.concatenate([a0, eps * a0])
    sol = solve_ivp(rhs, (0, J / 80), np.concatenate([a0.real, a0.imag]), method='DOP853', rtol=1e-11, atol=1e-14)
    a = sol.y[:n, -1] + 1j * sol.y[n:, -1]
    return a[: J + 1]


if __name__ == '__main__':
    print('J nu eta | min X\'\'/eta^2 (>=64) | FD error | max|dGamma|/(J eta^2) (<=218) | max|Kz|^2/eta^2 (<=36+917J^2eta^2=%.2f)'
          ' | max 145J|z_J|^2/eta^2 (<=0.3) | conservation err | min|G|-1, (max|G|-1)/eta^2 | min X/(32eta^2t^2) (>=1) | X(t*)/(J^2eta^2/200) (>=1) | sum j|z|^2/(J eta^2/200) (>=1)' % (36 + 917 / 1600))
    keep = {}
    for nu in (1, 2):
        for J in (5, 6, 8, 12, 20, 40):
            eta = 1 / (40 * J)
            r, z, _ = analyse(J, nu, eta)
            keep[(J, nu)] = z
            print('%3d %d %.2e | %.3f | %.1e | %.2f | %.3f | %.2e | %.1e | %.1e, %.3f | %.4f | %.3f | %.3f'
                  % (J, nu, eta, r['minXpp'], r['fd'], r['maxdG'], r['maxK'], r['maxzJ'], r['cons'], r['g6lo'], r['g6hi'],
                     r['minratio'], r['Xfinal'], r['final']))
            sys.stdout.flush()
    for nu, eps in ((1, 0), (2, 1), (2, -1)):
        J = 5
        zr = raw_check(J, nu, eps, 1 / 200)
        zf = keep[(5, nu)]
        # the gauge differs by a common phase only if p's differ; compare moduli and relative phases
        ph = np.vdot(zr, zf)
        ph /= abs(ph)
        print('   RAW against (2.3) at t*: max |z_raw e^{i.} - z_(2.3)|/eta = %.2e ; |z|/eta = %s'
              % (np.max(abs(zr * ph - zf)) * 200, np.round(abs(zf) * 200, 5)))
        sys.stdout.flush()
