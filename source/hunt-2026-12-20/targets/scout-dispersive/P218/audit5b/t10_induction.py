"""Audit 5B: bookkeeping of the induction (I_m) => (I_{m+1}), formula (4.3), for m = 1, 2, in d = 1 and d = 2.

Everything is evaluated at random points.  Psi_2^0 = O_1 o Phi o O_2 with Phi = time-1 flow of a random real gauge invariant function F of
degree <= 2 in the variables of Lam_1 (not the solution of the homological equation: the identity must hold for every F).
Check:   H(Psi_2^0(theta,y,z)) = const + xi_1 y_1 + xi_2 y_2 + <z,(H_{Lam_2\\S_2}+M^[1]+M^[2])z> + P_2 + Gam_2 + H_{Lam_2^c}(z),
         P_2 = {(N_1+P_1)oPhi - N_1} + {Gam_1oPhi - Gam_1} + T_2 + Y_2 + sum_{x in Lam_2\\(Lam_1 u B_2)} g(|z_x|^2),
with M^[j], T_m, Y_m from the formulas of the text (Lemma 4, Lemma 7).  Also: O_m preserves the symplectic form, and Lemma 4(b): V_j = v_j(xi).
"""
import itertools

import numpy as np

rng = np.random.default_rng(3)
lam, p = 0.7, 2


def g(t):
    return lam * t ** (p + 1) / (p + 1)


def ball(c, r, d):
    return [x for x in itertools.product(*[range(c[i] - r, c[i] + r + 1) for i in range(d)]) if sum(abs(x[i] - c[i]) for i in range(d)) <= r]


def nb(x):
    for i in range(len(x)):
        for s in (1, -1):
            yield x[:i] + (x[i] + s,) + x[i + 1:]


class Site:
    """good site j, ball B, parameter xi; sets V_j = v_j(xi)"""

    def __init__(self, j, l, V, eps, d):
        self.j, self.eps = j, eps
        self.B = ball(j, l, d)
        self.Bp = [x for x in self.B if x != j]
        ix = {x: i for i, x in enumerate(self.Bp)}
        K = np.zeros((len(ix),) * 2)
        for x in self.Bp:
            K[ix[x], ix[x]] = V[x]
            for y in nb(x):
                if y in ix:
                    K[ix[x], ix[y]] = eps
        ev = np.linalg.eigvalsh(K)
        while True:
            self.xi = rng.uniform(-1, 1)
            if np.abs(ev - self.xi).min() > .08:
                break
        self.chi = np.array([1. if self.j in set(nb(x)) else 0. for x in self.Bp])
        self.f = -eps * np.linalg.solve(K - self.xi * np.eye(len(ix)), self.chi)
        V[j] = self.xi - eps * self.chi @ self.f
        self.c = 1 / np.sqrt(1 + self.f @ self.f)
        c, f, chi = self.c, self.f, self.chi
        self.M = -eps * c / (1 + c) * (np.outer(f, chi) + np.outer(chi, f)) + (c / (1 + c)) ** 2 * (V[j] - self.xi) * np.outer(f, f)

    def open(self, zeta, z):
        """phi*zeta + U z on B; z: dict"""
        v = np.array([z[x] for x in self.Bp])
        t = self.f @ v
        out = {self.j: self.c * zeta - self.c * t}
        for x, fx, vx in zip(self.Bp, self.f, v):
            out[x] = self.c * fx * zeta + vx - self.c ** 2 / (1 + self.c) * t * fx
        return out


def quad(z, Y, V, eps):
    """<z_Y, H_Y z_Y>"""
    Y = set(Y)
    s = 0.
    for x in Y:
        s += V[x] * abs(z[x]) ** 2
        for y in nb(x):
            if y in Y:
                s += eps * (np.conj(z[x]) * z[y]).real
    return s


def coupling(z, A, B, eps):
    """2 eps Re sum conj(z_x) z_x', x in A, x' in B, |x-x'| = 1"""
    B = set(B)
    return 2 * eps * sum((np.conj(z[x]) * z[y]).real for x in A for y in nb(x) if y in B)


def run(d, R1, R2, Rtot, j1, l1, j2, l2, eps):
    X = ball((0,) * d, Rtot, d)
    V = {x: rng.uniform(-1, 1) for x in X}
    L1, L2 = ball((0,) * d, R1, d), ball((0,) * d, R2, d)
    s1, s2 = Site(j1, l1, V, eps, d), Site(j2, l2, V, eps, d)
    assert not set(s2.B) & set(ball((0,) * d, R1 + 1, d)) and set(s1.B) <= set(L1) and set(s2.B) <= set(L2)
    rho1, rho2 = .3, .05
    out1 = [x for x in X if x not in set(L1)]
    out2 = [x for x in X if x not in set(L2)]
    X1 = [x for x in L1 if x != j1]
    i1 = {x: i for i, x in enumerate(X1)}
    n = len(X1)
    # H on all of X
    def Hfull(u):
        return quad(u, X, V, eps) + sum(g(abs(u[x]) ** 2) for x in X)

    def T_Y(s, rho, th, y, z, Lm):
        zeta = np.sqrt(rho + y) * np.exp(-1j * th)
        zh = s.open(zeta, z)
        B = set(s.B)
        T = 0.
        for x in s.B:
            for xp in nb(x):
                if xp not in B:
                    i = s.Bp.index(x)
                    T += 2 * eps * (np.conj(zeta * s.c * s.f[i] - s.c ** 2 / (1 + s.c) * (s.f @ np.array([z[q] for q in s.Bp])) * s.f[i]) * z[xp]).real
        return T, sum(g(abs(zh[x]) ** 2) for x in s.B)

    def quadM(s, z):
        v = np.array([z[q] for q in s.Bp])
        return (np.conj(v) @ s.M @ v).real

    def N1(y, z):
        return s1.xi * y + quad(z, X1, V, eps) + quadM(s1, z)

    def P1(th, y, z):
        T, Y = T_Y(s1, rho1, th, y, z, L1)
        return T + Y + sum(g(abs(z[x]) ** 2) for x in L1 if x not in set(s1.B))

    # random F = 2 Re( e^{i th} g.z + e^{2 i th} (z,Bz) ) + y*2 Re(...)=0 + <z,Cz>, real, gauge invariant
    gv = (rng.normal(size=n) + 1j * rng.normal(size=n)) * .03
    B = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) * .03 / n; B = B + B.T
    C = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) * .03 / n; C = C + C.conj().T

    def rhs(th, y, v):
        e1, e2 = np.exp(1j * th), np.exp(2j * th)
        Fz = e1 * gv + 2 * e2 * (B @ v)                              # part of dF/dz, holomorphic terms
        Fth = 2 * (1j * e1 * (gv @ v) + 2j * e2 * (v @ B @ v)).real
        dzbar = np.conj(Fz) + C @ v                                 # dF/d conj z
        return 0., -Fth, -1j * dzbar                                # theta' = F_y = 0, y' = -F_theta, i z' = F_{conj z}

    def Phi(th, y, v, N=400):
        h = 1 / N
        for _ in range(N):
            k1 = rhs(th, y, v); k2 = rhs(th, y + h / 2 * k1[1], v + h / 2 * k1[2])
            k3 = rhs(th, y + h / 2 * k2[1], v + h / 2 * k2[2]); k4 = rhs(th, y + h * k3[1], v + h * k3[2])
            y = y + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            v = v + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2])
        return th, y, v

    vals = []
    for _ in range(6):
        th1, th2 = rng.uniform(0, 2 * np.pi, 2)
        y1, y2 = rng.uniform(-.05, .05), rng.uniform(-.02, .02)
        z = {x: (rng.normal() + 1j * rng.normal()) * .1 for x in X if x not in (j1, j2)}
        # O_2
        w = dict(z); w.update(s2.open(np.sqrt(rho2 + y2) * np.exp(-1j * th2), z))
        # Phi on the variables (th1, y1, w on Lam_1\S_1)
        th, y, v = Phi(th1, y1, np.array([w[x] for x in X1]))
        q = dict(w); q.update({x: v[i1[x]] for x in X1})
        # O_1
        u = dict(q); u.update(s1.open(np.sqrt(rho1 + y) * np.exp(-1j * th), q))
        lhs = Hfull(u)
        Pfin = N1(y, q) + P1(th, y, q) - N1(y1, z)
        Pbd = coupling(q, X1, out1, eps) - coupling(w, X1, out1, eps)
        T2, Y2 = T_Y(s2, rho2, th2, y2, z, L2)
        rest = sum(g(abs(z[x]) ** 2) for x in L2 if x not in set(L1) and x not in set(s2.B))
        P2 = Pfin + Pbd + T2 + Y2 + rest
        Lam2S = [x for x in L2 if x not in (j1, j2)]
        N2 = s1.xi * y1 + s2.xi * y2 + quad(z, Lam2S, V, eps) + quadM(s1, z) + quadM(s2, z)
        far = quad(z, out2, V, eps) + sum(g(abs(z[x]) ** 2) for x in out2)
        vals.append(lhs - (N2 + P2 + coupling(z, Lam2S, out2, eps) + far))
    vals = np.array(vals)
    const = s1.xi * rho1 + s2.xi * rho2
    print(f"d={d}, {len(X)} sites, eps={eps}: difference = const = xi.rho? max deviation {np.abs(vals-const).max():.1e} "
          f"(size of H {abs(lhs):.2f}, P_fin {abs(Pfin):.1e}, P_bd {abs(Pbd):.1e}, T_2 {abs(T2):.1e}, Y_2 {abs(Y2):.1e})")


run(1, 5, 14, 17, (1,), 2, (10,), 3, .05)
run(1, 5, 14, 17, (-2,), 3, (10,), 3, .2)
run(2, 4, 13, 15, (1, 0), 2, (9, 0), 3, .05)
