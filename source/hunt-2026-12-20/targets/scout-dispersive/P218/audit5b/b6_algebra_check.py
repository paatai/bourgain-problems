#!/usr/bin/env python3
"""Independent check of the algebra in BLIND6.md (Sections 3 and 5), random data, n = 2 angles.

Operators T = T1 + T2 # are stored as dictionaries k -> (T1(k), T2(k)); a symbol f stands for sum_k f(k) e^{-ik.theta}.
Checked: (3.1), (3.2), (3.3) with W = e^Y, the rotation (5.1) with the formula for B_new,
the formula for R^(0) of Lemma 6(b), the solution formula of Lemma 7 (all blocks, also JJ), (5.4),
Lemma 7(b), and the reduction of the w-block in Lemma 10(2).
"""
import itertools
import numpy as np

rng = np.random.default_rng(218)
N = 2
om = np.array([1.234567, -0.713579])


def dot(k):
    return k[0] * om[0] + k[1] * om[1]


def neg(k):
    return (-k[0], -k[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


class Op:
    def __init__(self, d, m):
        self.d, self.m = d, m

    def get(self, k):
        z = np.zeros((self.m, self.m))
        return self.d.get(k, (z, z))

    def __add__(self, o):
        return Op({k: (self.get(k)[0] + o.get(k)[0], self.get(k)[1] + o.get(k)[1]) for k in set(self.d) | set(o.d)}, self.m)

    def __sub__(self, o):
        return self + o.scale(-1)

    def scale(self, c):
        return Op({k: (c * a, c * b) for k, (a, b) in self.d.items()}, self.m)

    def __mul__(self, o):
        r = {}
        for k, (a, b) in self.d.items():
            for l, (c, e) in o.d.items():
                # T1 S1 , T1 S2 at k+l
                q = add(k, l)
                x = r.setdefault(q, [np.zeros((self.m, self.m)), np.zeros((self.m, self.m))])
                x[0] = x[0] + a @ c
                x[1] = x[1] + a @ e
                # T2 S2^# , T2 S1^# at k-l
                q = add(k, neg(l))
                x = r.setdefault(q, [np.zeros((self.m, self.m)), np.zeros((self.m, self.m))])
                x[0] = x[0] + b @ e
                x[1] = x[1] + b @ c
        return Op({k: tuple(v) for k, v in r.items()}, self.m)

    def T(self):
        return Op({k: (self.get(neg(k))[0].T, self.get(k)[1].T) for k in set(self.d) | {neg(k) for k in self.d}}, self.m)

    def til(self):
        return Op({k: (a, -b) for k, (a, b) in self.d.items()}, self.m)

    def par(self):
        return Op({k: (dot(k) * a, dot(k) * b) for k, (a, b) in self.d.items()}, self.m)

    def norm(self):
        return max([np.abs(a).max() + np.abs(b).max() for a, b in self.d.values()] + [0.0])

    def cut(self, K):
        return Op({k: v for k, v in self.d.items() if abs(k[0]) + abs(k[1]) <= K}, self.m)


def one(m):
    return Op({(0, 0): (np.eye(m), np.zeros((m, m)))}, m)


def rnd(m, K, eps=1.0, sym=False):
    d = {}
    for k in itertools.product(range(-K, K + 1), repeat=2):
        if abs(k[0]) + abs(k[1]) <= K:
            d[k] = (eps * rng.normal(size=(m, m)), eps * rng.normal(size=(m, m)))
    r = Op(d, m)
    return (r + r.T()).scale(0.5) if sym else r


def expo(Y, terms=14):
    r, t = one(Y.m), one(Y.m)
    for j in range(1, terms):
        t = (t * Y).scale(1.0 / j)
        r = r + t
    return r


m = 4
A, B = rnd(m, 2), rnd(m, 2)
print("(3.1) transpose of a product  %.1e" % ((A * B).T() - B.T() * A.T()).norm())
print("(3.1) tilde is multiplicative %.1e" % ((A * B).til() - A.til() * B.til()).norm())
print("(3.2) derivation rule         %.1e" % ((A * B).par() - (A.par() * B + A.til() * B.par())).norm())
print("(3.2) transpose of d          %.1e" % (A.par().T() + (A.til().T()).par()).norm())

# (3.3): W = e^Y with Y^T = -Y~, K symmetric
X = rnd(m, 1, 0.004)
Y = X - X.til().T()
print("Y in the Lie algebra          %.1e" % (Y.T() + Y.til()).norm())
W = expo(Y, 7)
print("W^T W~ = 1                    %.1e" % (W.T() * W.til() - one(m)).norm())
K_ = rnd(m, 1, 1.0, sym=True)
S = W.T() * K_ * W - W.T() * W.par()
print("(3.3) symmetry                %.1e" % (S - S.T()).norm())

# (5.1): static rotation and B_new; L = 5 sites, one new site
L = 5
H = rng.normal(size=(L, L)); H = (H + H.T) / 2
eps = 0.05
one_n = np.zeros(L); one_n[[1, 3]] = 1.0
E = 7.3
g = eps * np.linalg.solve(E * np.eye(L) - H, one_n)
t = g @ g
c = (1 + t) ** -0.5
sg = c / (1 + c)
be = c * sg
P = np.eye(L) - be * np.outer(g, g)
U = np.block([[P, c * g[:, None]], [-c * g[None, :], np.array([[c]])]])
V0 = E - eps * one_n @ g
M = np.block([[H, eps * one_n[:, None]], [eps * one_n[None, :], np.array([[V0]])]])
Bn = -sg * eps * (np.outer(one_n, g) + np.outer(g, one_n)) - sg ** 2 * (eps * one_n @ g) * np.outer(g, g)
D = U.T @ M @ U
tar = np.block([[H + Bn, np.zeros((L, 1))], [np.zeros((1, L)), np.array([[E]])]])
print("(5.1) orthogonal %.1e, block form with B_new %.1e, beta t = 1-c %.1e" % (np.abs(U.T @ U - np.eye(L + 1)).max(), np.abs(D - tar).max(), abs(be * t - (1 - c))))

# Lemma 7(a): normal form N0 = A0 (+) (1/2) T (1+#), 3 L-sites and 2 J-sites; admissible Z (charges), modes 0<|k|<=K
nl, nj = 3, 2
mm = nl + nj
A0 = rng.normal(size=(nl, nl)); A0 = (A0 + A0.T) / 2
T0 = rng.normal(size=(nj, nj)); T0 = (T0 + T0.T) / 2
Z0 = np.zeros((mm, mm))
N1, N2 = Z0.copy(), Z0.copy()
N1[:nl, :nl] = A0
N1[nl:, nl:] = T0 / 2
N2[nl:, nl:] = T0 / 2
N0 = Op({(0, 0): (N1, N2)}, mm)
Kc = 4


def ch(k):
    return k[0] + k[1]


Zd = {}
for k in itertools.product(range(-Kc, Kc + 1), repeat=2):
    if 0 < abs(k[0]) + abs(k[1]) <= Kc:
        a, b = Z0.copy(), Z0.copy()
        if ch(k) == 0:
            a[:nl, :nl] = rng.normal(size=(nl, nl)); a[nl:, nl:] = rng.normal(size=(nj, nj)); b[nl:, nl:] = rng.normal(size=(nj, nj))
        if ch(k) == 2:
            b[:nl, :nl] = rng.normal(size=(nl, nl))
        if ch(k) == 1:
            a[:nl, nl:] = rng.normal(size=(nl, nj)); b[:nl, nl:] = rng.normal(size=(nl, nj)); b[nl:, :nl] = rng.normal(size=(nj, nl))
        if ch(k) == -1:
            a[nl:, :nl] = rng.normal(size=(nj, nl))
        Zd[k] = (a, b)
Z = Op(Zd, mm)
ev, psi = np.linalg.eigh(A0)


def GA(e):
    return np.linalg.inv(e * np.eye(nl) - A0)


def solve(Z, do_JL=True):
    Yd = {}
    for k in Z.d:
        kw = dot(k)
        z1, z2 = Z.get(k)
        y1, y2 = Z0.copy(), Z0.copy()
        for b in range(nl):
            y1[:nl, :nl] += np.outer(GA(kw + ev[b]) @ z1[:nl, :nl] @ psi[:, b], psi[:, b])
            y2[:nl, :nl] += np.outer(GA(kw - ev[b]) @ z2[:nl, :nl] @ psi[:, b], psi[:, b])
        X_ = GA(kw) @ (z1[:nl, nl:] - z2[:nl, nl:])
        y1[:nl, nl:] = GA(kw) @ (z1[:nl, nl:] - 0.5 * X_ @ T0)
        y2[:nl, nl:] = GA(kw) @ (z2[:nl, nl:] - 0.5 * X_ @ T0)
        Yd[k] = (y1, y2)
    Y = Op(Yd, mm)
    # JJ block: (1 + a + a^2) d^{-1}, a = (frak a - frak b)
    JJ = Op({k: (np.block([[np.zeros((nl, nl)), np.zeros((nl, nj))], [np.zeros((nj, nl)), v[0][nl:, nl:]]]),
                 np.block([[np.zeros((nl, nl)), np.zeros((nl, nj))], [np.zeros((nj, nl)), v[1][nl:, nl:]]])) for k, v in Z.d.items()}, mm)
    T1 = Z0.copy(); T1[nl:, nl:] = T0
    TT = Op({(0, 0): (T1 / 2, T1 / 2)}, mm)

    def dinv(Q):
        return Op({k: (a / dot(k), b / dot(k)) for k, (a, b) in Q.d.items()}, mm)

    def ab(Q):
        fa = dinv(TT * Q)
        fb = dinv(Q.til() * TT)
        return fa - fb
    y0 = dinv(JJ)
    y1_ = ab(y0)
    y2_ = ab(y1_)
    y3_ = ab(y2_)
    print("Lemma 7 JJ: (a-b)^3 = 0       %.1e  (size of (a-b)^2: %.1e)" % (y3_.norm(), y2_.norm()))
    Y = Y + y0 + y1_ + y2_
    if do_JL:
        # JL block by transposition: D(-Y~^T) = (DY)^T
        ZT = Z.T()
        only = {}
        for k, v in ZT.d.items():
            a, b = Z0.copy(), Z0.copy()
            a[:nl, nl:] = v[0][:nl, nl:]; b[:nl, nl:] = v[1][:nl, nl:]
            only[k] = (a, b)
        YLJ = {}
        for k in only:
            kw = dot(k)
            z1, z2 = only[k]
            y1, y2 = Z0.copy(), Z0.copy()
            X_ = GA(kw) @ (z1[:nl, nl:] - z2[:nl, nl:])
            y1[:nl, nl:] = GA(kw) @ (z1[:nl, nl:] - 0.5 * X_ @ T0)
            y2[:nl, nl:] = GA(kw) @ (z2[:nl, nl:] - 0.5 * X_ @ T0)
            YLJ[k] = (y1, y2)
        Q = Op(YLJ, mm)
        Y = Y + Q.til().T().scale(-1.0)
    return Y


Y = solve(Z)
DY = Y.par() - N0 * Y + Y.til() * N0
print("Lemma 7(a): D Y = Z           %.1e (|Y| %.1e)" % ((DY - Z).norm(), Y.norm()))
Ys = Y.til().T().scale(-1.0)
DYs = Ys.par() - N0 * Ys + Ys.til() * N0
print("Lemma 7(a): D(-Y~^T)=(DY)^T   %.1e" % (DYs - Z.T()).norm())

# second representation of the LL blocks: psi_b^t Y1 = - psi_b^t Z1 G(E_b - k.om), psi_b^t Y2 = psi_b^t Z2 G(k.om - E_b)
err = 0.0
for k in Z.d:
    for b in range(nl):
        y1, y2 = Y.get(k)
        z1, z2 = Z.get(k)
        err = max(err, np.abs(psi[:, b] @ y1[:nl, :nl] + psi[:, b] @ z1[:nl, :nl] @ GA(ev[b] - dot(k))).max())
        err = max(err, np.abs(psi[:, b] @ y2[:nl, :nl] - psi[:, b] @ z2[:nl, :nl] @ GA(dot(k) - ev[b])).max())
print("Lemma 7: second formula       %.1e" % err)

# Lemma 7(b), w-part
r = {k: rng.normal(size=nj) for k in Zd if ch(k) == 0}
err = 0.0
for k in r:
    kw = dot(k)
    e = (r[k] - r[neg(k)]) / kw
    y = (r[k] + 0.5 * T0 @ e) / kw
    ym = (r[neg(k)] + 0.5 * T0 @ ((r[neg(k)] - r[k]) / (-kw))) / (-kw)
    err = max(err, np.abs(kw * y - 0.5 * T0 @ (y + ym) - r[k]).max(), np.abs(e - (y + ym)).max())
print("Lemma 7(b), w-part            %.1e" % err)

# (5.4) to second order in the size: R symmetric small, Y in g
for h in (2e-2, 1e-2):
    R = Op({k: v for k, v in rnd(mm, 1, h, sym=True).d.items()}, mm)
    X = rnd(mm, 1, h)
    Yg = X - X.til().T()
    WW = expo(Yg, 8)
    lhs = WW.T() * WW.par() - WW.T() * (N0 + R) * WW          # = -(K') in (3.3)
    Zz = Yg.par() - N0 * Yg + Yg.til() * N0
    # Q(Z) by Gauss quadrature in t
    x, w = np.polynomial.legendre.leggauss(5)
    Qz = Op({}, mm)
    inner = R * Yg - Yg.til() * R
    for xi, wi in zip(x, w):
        s = (xi + 1) / 2
        em, ep = expo(Yg.til().scale(-s), 8), expo(Yg.scale(s), 8)
        Qz = Qz + (em * (inner - Zz) * ep + Zz).scale(wi / 2)
    rhs = (N0 + R + Qz).scale(-1) + Zz
    print("(5.4) size %.0e: error        %.1e (|Q(Z)| %.1e)" % (h, (lhs - rhs).norm(), Qz.norm()))

# Lemma 10(2): w-block with M1, M2
M1 = rng.normal(size=(nj, nj)); M1 = M1 + M1.T
M2 = rng.normal(size=(nj, nj)); M2 = M2 + M2.T
kw = 1.7
y, ym = rng.normal(size=nj), rng.normal(size=nj)
z = kw * y - M1 @ y + M2 @ ym
zm = -kw * ym - M1 @ ym + M2 @ y
e, o, zp, zq = y + ym, y - ym, z + zm, z - zm
Mp, Mq = M1 + M2, M1 - M2
print("Lemma 10(2) %.1e %.1e %.1e" % (np.abs(kw * o - Mq @ e - zp).max(), np.abs(kw * e - Mp @ o - zq).max(), np.abs((kw ** 2 * np.eye(nj) - Mp @ Mq) @ e - kw * zq - Mp @ zp).max()))
