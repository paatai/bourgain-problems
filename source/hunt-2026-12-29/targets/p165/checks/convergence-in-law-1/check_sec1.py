"""Finite-difference checks of the algebraic identities (1.1)-(1.4) and of the integration by parts (B_1, B_2)
of Section 1 of [C].  Polynomials in (z, zbar) are stored as dicts {(a,b): coeff}."""
import numpy as np
from math import factorial
from scipy.integrate import quad

rng = np.random.default_rng(1)

def bump(x):
    x = np.asarray(x, float)
    def g(t):
        out = np.zeros_like(t)
        pos = t > 0
        out[pos] = np.exp(-1.0 / t[pos])
        return out
    ax = np.abs(x)
    t = (1 - ax) / 0.5
    return g(t) / (g(t) + g(1 - t))

def m(x):
    ax = np.abs(np.asarray(x, float))
    out = np.where(ax <= 0.5, 1.0, 0.0)
    mid = (ax > 0.5) & (ax < 1)
    if np.any(mid):
        out = np.array(out)
        out[mid] = bump(ax[mid])
    return out

def mp(x, h=1e-5):
    return (m(np.asarray(x) + h) - m(np.asarray(x) - h)) / (2 * h)

def dtheta_m(k, th):
    # derivative with respect to theta of m(k/theta)
    return -(np.asarray(k) / th**2) * mp(np.asarray(k) / th)

def s_of(th):
    f = lambda k: float((1 - m(np.array([k / th]))[0]**2) / (1 + k * k))
    a = quad(f, th / 2, th, epsabs=1e-13, epsrel=1e-13, limit=400)[0]
    b = np.pi / 2 - np.arctan(th)
    return 2 * (a + b) / (4 * np.pi)

def e_of(th):
    f = lambda k: float(m(np.array([k / th]))[0] * dtheta_m(np.array([k]), th)[0] / (1 + k * k))
    return 2 * quad(f, th / 2, th, epsabs=1e-13, epsrel=1e-13, limit=400)[0] / np.pi

# polynomial tools
def heat(P, s):
    Q = {}
    for (a, b), c in P.items():
        for k in range(min(a, b) + 1):
            co = c * (4 * s)**k / factorial(k) * factorial(a) / factorial(a - k) * factorial(b) / factorial(b - k)
            Q[(a - k, b - k)] = Q.get((a - k, b - k), 0) + co
    return Q
def dz(P):
    return {(a - 1, b): c * a for (a, b), c in P.items() if a > 0} or {(0, 0): 0.0}
def dzb(P):
    return {(a, b - 1): c * b for (a, b), c in P.items() if b > 0} or {(0, 0): 0.0}
def conjP(P):
    return {(b, a): np.conj(c) for (a, b), c in P.items()}
def ev(P, z):
    zb = np.conj(z)
    return sum(c * z**a * zb**b for (a, b), c in P.items())

class Setup:
    def __init__(self, p, L, th, kmax):
        self.p, self.L, self.th = p, L, th
        self.K = int(kmax * L)
        self.idx = np.arange(-self.K, self.K + 1)
        self.n = self.idx / L
        self.M = 2 * (p + 4) * self.K + 3
        self.x = 2 * np.pi * L * np.arange(self.M) / self.M
        self.dx = 2 * np.pi * L / self.M
        self.E = np.exp(1j * np.outer(self.x, self.n)) / np.sqrt(2 * np.pi * L)   # e_n(x)
        self.p1 = (p + 1) // 2
        self.F = {(self.p1, self.p1): 1.0 / (p + 1)}
        self.V0 = 1.234
    def field(self, u, sym):
        return self.E @ (sym * u)
    def coef(self, g):
        return self.E.conj().T @ g * self.dx
    def ip(self, g, h):
        return np.real(np.sum(g * np.conj(h))) * self.dx
    def H(self, u, th):
        s = s_of(th); Fth = heat(self.F, s)
        mm = m(self.n / th)
        w = self.field(u, mm)
        return 0.5 * np.sum(self.n**2 * abs(u)**2) + 0.5 * self.V0 * np.sum((1 - mm**2) * abs(u)**2) + np.sum(np.real(ev(Fth, w))) * self.dx
    def Q(self, u, th):
        s = s_of(th); e = e_of(th)
        F = heat(self.F, s); f = {k: 2 * c for k, c in dzb(F).items()}; V = dz(f)
        w = self.field(u, m(self.n / th)); wp = self.field(u, dtheta_m(self.n, th))
        return -self.V0 * self.ip(w, wp) + self.ip(ev(f, w), wp) - e * np.sum(np.real(ev(V, w))) * self.dx
    def q(self, u, th):
        s = s_of(th); e = e_of(th)
        F = heat(self.F, s); f = {k: 2 * c for k, c in dzb(F).items()}; V = dz(f); U = dzb(f)
        mm = m(self.n / th); mt = dtheta_m(self.n, th)
        w = self.field(u, mm); wp = self.field(u, mt)
        A = ev(V, w) * wp + ev(U, w) * np.conj(wp) - self.V0 * wp - 2 * e * ev(dzb(V), w)
        B = ev(f, w) - self.V0 * w
        return mm * self.coef(A) + mt * self.coef(B)

def test(p, L, th):
    S = Setup(p, L, th, 1.6 * th)
    nn = len(S.n)
    u = (rng.normal(size=nn) + 1j * rng.normal(size=nn)) / np.sqrt(1 + S.n**2)
    h = 1e-3
    # (1.1)
    fd = (8 * (S.H(u, th + h) - S.H(u, th - h)) - (S.H(u, th + 2 * h) - S.H(u, th - 2 * h))) / (12 * h)
    print(f"p={p} L={L} th={th}: (1.1) FD {fd:.8f}  formula {S.Q(u, th):.8f}")
    print("    d s/d theta vs -e/2:", (s_of(th + h) - s_of(th - h)) / (2 * h), -0.5 * e_of(th))
    # (1.2)
    a = (rng.normal(size=nn) + 1j * rng.normal(size=nn)) / np.sqrt(1 + S.n**2)
    b = (rng.normal(size=nn) + 1j * rng.normal(size=nn)) / np.sqrt(1 + S.n**2)
    h = 1e-4
    fd = (S.Q(u + h * a, th) - S.Q(u - h * a, th)) / (2 * h)
    qq = S.q(u, th)
    print(f"    (1.2) FD {fd:.8f}  formula {np.real(np.sum(qq*np.conj(a))):.8f}")
    # (1.3)
    s = s_of(th); e = e_of(th)
    F = heat(S.F, s); f = {k: 2 * c for k, c in dzb(F).items()}; V = dz(f); U = dzb(f)
    mm = m(S.n / th); mt = dtheta_m(S.n, th)
    w = S.field(u, mm); wp = S.field(u, mt)
    G = lambda R: ev(R, w) * np.conj(wp) - e * ev(dz(R), w)
    low = abs(S.n) <= th / 4
    d = S.coef(G(U) + np.conj(G(V)))[low] - qq[low]
    print("    (1.3) max error on |n|<=theta/4:", np.max(abs(d)), " size:", np.max(abs(qq[low])))
    # (1.4)
    fd = np.real(np.sum((S.q(u + h * a, th) - S.q(u - h * a, th)) * np.conj(b))) / (2 * h)
    Pa, Pb, Pa1, Pb1 = S.field(a, mm), S.field(b, mm), S.field(a, mt), S.field(b, mt)
    Vw, Uw = ev(V, w), ev(U, w)
    I1 = np.real(np.sum(((Vw - S.V0) * Pa + Uw * np.conj(Pa)) * np.conj(Pb1) + ((Vw - S.V0) * Pb + Uw * np.conj(Pb)) * np.conj(Pa1))) * S.dx
    fzz, fzb, fbb = dz(dz(f)), dz(dzb(f)), dzb(dzb(f))
    I2 = np.real(np.sum(G(fzz) * Pa * Pb + G(fzb) * (Pa * np.conj(Pb) + np.conj(Pa) * Pb) + G(fbb) * np.conj(Pa) * np.conj(Pb))) * S.dx
    print(f"    (1.4) FD {fd:.8f}  formula {I1 + I2:.8f}")
    # integration by parts: algebraic identity for q = 1, 2
    npsi = np.where(abs(S.n) <= th / 4, 1.0, 0.0) * (rng.normal(size=nn) + 1j * rng.normal(size=nn))
    psi = S.E @ npsi
    for R in (V, U, dzb(V), fzz):
        def Xof(uu):
            ww = S.field(uu, mm); wwp = S.field(uu, mt)
            return np.sum(psi * (ev(R, ww) * np.conj(wwp) - e * ev(dz(R), ww))) * S.dx
        X = Xof(u)
        for qpow in (1, 2):
            Gof = lambda uu: np.conj(Xof(uu))**qpow * Xof(uu)**(qpow - 1)
            lhs = 0
            jn = 1.0 / (1 + S.n**2)
            sup = np.nonzero(abs(mt) > 0)[0]
            hh = 1e-4
            for j in sup:
                def Hj(uu):
                    return np.sum(psi * ev(R, S.field(uu, mm)) * np.conj(S.E[:, j])) * S.dx * Gof(uu)
                du = np.zeros(nn, complex); du[j] = hh
                dr = (Hj(u + du) - Hj(u - du)) / (2 * hh)
                di = (Hj(u + 1j * du) - Hj(u - 1j * du)) / (2 * hh)
                lhs += mt[j] * jn[j] * 2 * 0.5 * (dr - 1j * di)
            c1 = 2 * jn * mm * mt; c2 = 2 * jn * mt**2
            eL = np.sum(c1) / (2 * np.pi * L)
            pR = S.coef(psi * ev(R, w))
            neg = nn - 1 - np.arange(nn)
            Rb = conjP(R)
            B2 = np.sum(c1 * pR * S.coef(psi * G(dz(R)))[neg])
            B1 = np.sum(c2 * abs(pR)**2) + np.sum(c1 * pR * S.coef(np.conj(psi) * (ev(dz(Rb), w) * wp - e * ev(dz(dzb(Rb)), w)))[neg])
            rhs = eL * np.sum(psi * ev(dz(R), w)) * S.dx * Gof(u) + qpow * abs(X)**(2 * qpow - 2) * B1
            if qpow > 1:
                rhs += (qpow - 1) * np.conj(X)**qpow * X**(qpow - 2) * B2
            print(f"    IBP q={qpow}: lhs {lhs:.6g}  rhs {rhs:.6g}  rel.err {abs(lhs-rhs)/abs(lhs):.2e}")
    c1f = lambda L, th: np.sum(2 / (1 + (np.arange(-int(th*L)-1, int(th*L)+2)/L)**2) * m(np.arange(-int(th*L)-1, int(th*L)+2)/L/th) * dtheta_m(np.arange(-int(th*L)-1, int(th*L)+2)/L, th)) / (2*np.pi*L)
    print("    e^L - e for L=1:", [(t, c1f(1, t) - e_of(t)) for t in (8., 16., 32., 64., 128.)])

test(3, 2, 6.0)
test(5, 1, 6.0)
test(7, 1, 5.0)
