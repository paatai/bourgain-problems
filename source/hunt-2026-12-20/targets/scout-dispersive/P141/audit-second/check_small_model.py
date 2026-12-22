"""Second audit of P141: tests on a small model.  H = |z|^4/2, d = 1.

Own code; written before any text or script of the first audit was opened.
Convention of the paper: u_n' = i(lambda_n u_n + N_n), N_n = v_n [(|phi|^2 phi)]^(n),
phi = V*u, y_n = lambda_n |u_n|^2, (y,theta) equations (4.1).

T1  vector field (4.1) against the equation for u_n (random points, 5 modes)
T2  F_A from the multilinear formula against the integral of H(phi)
T3  one averaging step (3 modes): homological equation, order of the new error,
    Jacobian determinant of the time-one map, the bracket
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np

rng = np.random.default_rng(20261222)


def monomials(modes, v):
    """list of (coef, plus, minus) of F = (1/2) sum v v v v u u ubar ubar"""
    out = {}
    for a, b, c, d in itertools.product(modes, repeat=4):
        if a + b == c + d:
            key = (tuple(sorted((a, b))), tuple(sorted((c, d))))
            out[key] = out.get(key, 0.0) + 0.5 * v[a] * v[b] * v[c] * v[d]
    return [(c, p, m) for (p, m), c in out.items()]


def nonlin(u, modes, v):
    """N_n by brute force convolution"""
    N = {n: 0j for n in modes}
    for a, b, c in itertools.product(modes, repeat=3):
        n = a + b - c
        if n in N:
            N[n] += v[n] * v[a] * v[b] * v[c] * u[a] * u[b] * np.conj(u[c])
    return N


def F_yth(y, th, lam, mono, idx):
    s = 0.0
    for c, p, m in mono:
        amp = c
        ph = 0.0
        for n in p:
            amp *= math.sqrt(y[idx[n]] / lam[idx[n]])
            ph += th[idx[n]]
        for n in m:
            amp *= math.sqrt(y[idx[n]] / lam[idx[n]])
            ph -= th[idx[n]]
        s += amp * math.cos(ph)
    return s


def T1T2():
    modes = [-2, -1, 0, 1, 2]
    idx = {n: i for i, n in enumerate(modes)}
    v = {n: math.exp(-abs(n)) for n in modes}
    mono = monomials(modes, v)
    worst = 0.0
    worstF = 0.0
    for _ in range(20):
        lam = np.array([1 + n * n + rng.uniform() for n in modes])
        y = rng.exponential(size=5) + 0.05
        th = rng.uniform(0, 2 * math.pi, size=5)
        u = {n: math.sqrt(y[idx[n]] / lam[idx[n]]) * np.exp(1j * th[idx[n]]) for n in modes}
        # T2
        M = 64
        x = 2 * math.pi * np.arange(M) / M
        phi = sum(v[n] * u[n] * np.exp(1j * n * x) for n in modes)
        FI = np.mean(0.5 * abs(phi) ** 4)
        worstF = max(worstF, abs(FI - F_yth(y, th, lam, mono, idx)) / FI)
        # T1
        N = nonlin(u, modes, v)
        h = 1e-5
        for n in modes:
            i = idx[n]
            e = np.zeros(5)
            e[i] = h
            Fy = (F_yth(y + e, th, lam, mono, idx) - F_yth(y - e, th, lam, mono, idx)) / (2 * h)
            Ft = (F_yth(y, th + e, lam, mono, idx) - F_yth(y, th - e, lam, mono, idx)) / (2 * h)
            thdot = lam[i] * (1 + Fy)
            ydot = -lam[i] * Ft
            udot = 1j * (lam[i] * u[n] + N[n])
            # from u: y = lam |u|^2, theta = arg u
            ydot_u = 2 * lam[i] * (np.conj(u[n]) * udot).real
            thdot_u = (udot / u[n]).imag
            worst = max(worst, abs(ydot - ydot_u), abs(thdot - thdot_u))
    print("T1 vector field (4.1) against the u-equation: largest difference %.2e" % worst)
    print("T2 multilinear formula for F_A against the integral: largest relative difference %.2e" % worstF)


# ---------------------------------------------------------------- T3 (mpmath, 3 modes)
mp.mp.dps = 40


class Small:
    def __init__(self, modes, v, lam, eps):
        self.modes = modes
        self.k = len(modes)
        self.idx = {n: i for i, n in enumerate(modes)}
        self.lam = [mp.mpf(x) for x in lam]
        self.mono = []
        for c, p, m in monomials(modes, {n: float(v[n]) for n in modes}):
            q = [0] * self.k
            r = [0] * self.k
            for n in p:
                q[self.idx[n]] += 1
                r[self.idx[n]] += 1
            for n in m:
                q[self.idx[n]] += 1
                r[self.idx[n]] -= 1
            self.mono.append((mp.mpf(c) * eps, q, r))  # coef, powers of |u|, angle vector

    def amp(self, c, q, y):
        a = c
        for i in range(self.k):
            a *= mp.power(y[i] / self.lam[i], mp.mpf(q[i]) / 2)
        return a

    def P(self, y, th):
        return mp.fsum(self.amp(c, q, y) * mp.cos(mp.fsum(r[i] * th[i] for i in range(self.k)))
                       for c, q, r in self.mono)

    def mean(self, y):
        return mp.fsum(self.amp(c, q, y) for c, q, r in self.mono if not any(r))

    def chi_terms(self):
        # chi = sum P_k e^{ik theta}/(i k.omega); omega = lambda (h_0 = sum y_n)
        out = []
        for c, q, r in self.mono:
            if any(r):
                kom = mp.fsum(r[i] * self.lam[i] for i in range(self.k))
                out.append((c / kom, q, r))  # c cos(r.th) -> c sin(r.th)/(r.omega)
        return out

    def chi(self, y, th, terms):
        return mp.fsum(self.amp(c, q, y) * mp.sin(mp.fsum(r[i] * th[i] for i in range(self.k)))
                       for c, q, r in terms)

    def field(self, z, terms):
        """(y', theta') = (-lam dchi/dtheta, lam dchi/dy)"""
        y, th = z[: self.k], z[self.k:]
        dy = [mp.mpf(0)] * self.k
        dt = [mp.mpf(0)] * self.k
        for c, q, r in terms:
            a = self.amp(c, q, y)
            ph = mp.fsum(r[i] * th[i] for i in range(self.k))
            s, co = mp.sin(ph), mp.cos(ph)
            for i in range(self.k):
                if r[i]:
                    dy[i] -= self.lam[i] * a * r[i] * co
                if q[i]:
                    dt[i] += self.lam[i] * a * (mp.mpf(q[i]) / 2) / y[i] * s
        return dy + dt

    def flow1(self, z, terms, steps=40):
        h = mp.mpf(1) / steps
        z = list(z)
        n = len(z)
        for _ in range(steps):
            k1 = self.field(z, terms)
            k2 = self.field([z[i] + h / 2 * k1[i] for i in range(n)], terms)
            k3 = self.field([z[i] + h / 2 * k2[i] for i in range(n)], terms)
            k4 = self.field([z[i] + h * k3[i] for i in range(n)], terms)
            z = [z[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(n)]
        return z


def T3():
    modes = [-1, 0, 1]
    v = {n: math.exp(-abs(n)) for n in modes}
    lam = ["2.31830988618379", "1.57721566490153", "2.70710678118654"]
    print("T3 modes -1,0,1; lambda =", lam)
    pts = []
    for _ in range(4):
        y = [mp.mpf(float(t)) for t in rng.exponential(size=3) + 0.3]
        th = [mp.mpf(float(t)) for t in rng.uniform(0, 6.28, size=3)]
        pts.append((y, th))
    prev = None
    for e in ("1e-1", "1e-2", "1e-3", "1e-4"):
        S = Small(modes, v, lam, mp.mpf(e))
        T = S.chi_terms()
        worst = mp.mpf(0)
        wdet = mp.mpf(0)
        whom = mp.mpf(0)
        for y, th in pts:
            z = y + th
            # homological equation {h,chi} = -(P-[P]), h = sum y_n; {h,chi} = -sum lam dchi/dtheta
            f = S.field(z, T)
            hchi = mp.fsum(f[:3])            # d/dt of sum y along the flow of chi = {h,chi}
            whom = max(whom, abs(hchi + S.P(y, th) - S.mean(y)))
            w = S.flow1(z, T)
            new = mp.fsum(w[:3]) + S.P(w[:3], w[3:])
            worst = max(worst, abs(new - mp.fsum(y) - S.mean(y)))
            # Jacobian by central differences
            hh = mp.mpf(10) ** (-10)
            J = mp.matrix(6, 6)
            for j in range(6):
                zp = list(z)
                zm = list(z)
                zp[j] += hh
                zm[j] -= hh
                a, b = S.flow1(zp, T), S.flow1(zm, T)
                for i in range(6):
                    J[i, j] = (a[i] - b[i]) / (2 * hh)
            wdet = max(wdet, abs(mp.det(J) - 1))
        r = "" if prev is None else "  ratio to the previous line %s" % mp.nstr(worst / prev, 5)
        print("   eps=%s  |{h,chi}+P-[P]| %s   new error %s%s   |det J - 1| %s"
              % (e, mp.nstr(whom, 3), mp.nstr(worst, 6), r, mp.nstr(wdet, 3)))
        prev = worst


if __name__ == "__main__":
    T1T2()
    sys.stdout.flush()
    T3()
