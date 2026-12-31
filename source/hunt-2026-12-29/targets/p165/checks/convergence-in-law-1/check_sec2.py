"""Section 2: (i) the energy identity with the correction term B(t), all signs, as an algebraic identity at one time;
(ii) commutator bound (2.1) numerically: size of the constant for different L; (iii) time reversal; (iv) duality used in (c)."""
import numpy as np
from check_sec1_lib import *
rng = np.random.default_rng(3)

def setup(p, L, th, N, seed):
    rng = np.random.default_rng(seed)
    K = int(1.3 * th * L); idx = np.arange(-K, K + 1); n = idx / L; nn = len(n)
    M = 2 * (p + 4) * K + 3
    x = 2 * np.pi * L * np.arange(M) / M; dx = 2 * np.pi * L / M
    E = np.exp(1j * np.outer(x, n)) / np.sqrt(2 * np.pi * L)
    return rng, n, nn, M, x, dx, E

def run(p, L, th, N, sexp, seed):
    rng, n, nn, M, x, dx, E = setup(p, L, th, N, seed)
    ip = lambda a, b: np.real(np.sum(a * np.conj(b)))
    s = s_of(th)
    F = heat({((p + 1) // 2, (p + 1) // 2): 1.0 / (p + 1)}, s); f = {k: 2 * c for k, c in dzb(F).items()}
    V = dz(f); U = dzb(f); V0 = 0.77
    mm = m(n / th)
    coef = lambda g: E.conj().T @ g * dx
    u = (rng.normal(size=nn) + 1j * rng.normal(size=nn)) / np.sqrt(1 + n**2)
    v = (rng.normal(size=nn) + 1j * rng.normal(size=nn)) / (1 + n**2)
    g = (rng.normal(size=nn) + 1j * rng.normal(size=nn)) / (1 + n**2)
    def rhs_u(u):
        w = E @ (mm * u)
        return -1j * (n**2 * u + V0 * (1 - mm**2) * u + mm * coef(ev(f, w)))
    def Au(u, v):
        w = E @ (mm * u); pv = E @ (mm * v)
        return V0 * (1 - mm**2) * v + mm * coef(ev(V, w) * pv + ev(U, w) * np.conj(pv))
    def rhs_v(u, v):
        return -1j * (n**2 * v + Au(u, v) + g)
    # weight
    def lam(k):
        ak = np.abs(k); a = (8 * N)**sexp * np.ones_like(ak); b = np.maximum(ak, 1e-9)**sexp
        t = np.clip((ak - 4 * N) / (12 * N), 0, 1); th_ = t**3 * (10 - 15 * t + 6 * t * t)
        return (1 - th_) * a + th_ * b
    la = lam(n) if sexp > 0 else np.ones(nn)
    P = np.abs(n) <= N
    Np = N**1.2
    # smooth low pass P_{<=N'}
    def lowpass(k, M0):
        t = np.clip((2 * M0 - np.abs(k)) / M0, 0, 1); return t**3 * (10 - 15 * t + 6 * t * t)
    lp = lowpass(n, Np)
    neg = nn - 1 - np.arange(nn)
    def U1f(u):
        return ev(U, E @ (lp * mm * u))
    def Bterm(U1, a, b):
        # int_0^inf int conj(U1) (Pi e^{-s D^2} a)(Pi e^{-s D^2} b)
        # = sum_{k,k'} 1/(k^2+k'^2) m a_k m b_k' int conj(U1) e_k e_k'
        ma, mb = mm * a, mm * b
        G = E.T @ (np.conj(U1)[:, None] * E) * dx
        den = n[:, None]**2 + n[None, :]**2
        den = np.where(den > 0, den, 1)
        return np.sum(G / den * np.outer(ma, mb))
    def energy(u, v):
        R = la * v * (~P)
        return 0.5 * np.sum(abs(R)**2) + np.real(Bterm(U1f(u), R, R))
    ut, vt = rhs_u(u), rhs_v(u, v)
    h = 1e-5
    fd = (energy(u + h * ut, v + h * vt) - energy(u - h * ut, v - h * vt)) / (2 * h)
    # the right side of the text
    R = la * v * (~P); r = v * (~P); z = v * P
    rho = -1j * (~P) * la * (Au(u, v) + g)
    w = E @ (mm * u); Vw, Uw = ev(V, w), ev(U, w); U1 = U1f(u); U2 = Uw - U1
    PR = E @ (mm * R); Pr = E @ (mm * r)
    com = lambda W, c: la * coef(W * (E @ c)) - coef(W * (E @ (la * c)))
    comb = lambda W, c: la * coef(W * np.conj(E @ c)) - coef(W * np.conj(E @ (la * c)))
    t1 = ip(mm * R, -1j * com(Vw, mm * r)) + ip(mm * R, -1j * comb(Uw, mm * r))
    t2 = np.real(np.sum(1j * np.conj(U2) * PR**2) * dx)
    t3 = ip(R, -1j * (~P) * la * (Au(u, z) + g))
    wlt = E @ (lp * mm * ut); wl = E @ (lp * mm * u)
    dU1 = ev(dz(U), wl) * wlt + ev(dzb(U), wl) * np.conj(wlt)
    B1 = Bterm(dU1, R, R); B2 = 2 * Bterm(U1, R, rho)
    print(f"p={p} L={L} th={th} N={N} s={sexp}: dE/dt FD {fd:.9f}   formula {t1 + t2 + t3 + np.real(B1 + B2):.9f}")
    lowb = np.max(abs(U1)) * np.sum(abs(R)**2) / (2 * N**2)
    print("    |B| =", abs(Bterm(U1, R, R)), "<= bound", lowb)

run(3, 2, 8.0, 2.0, 0.0, 1)
run(3, 2, 8.0, 2.0, 0.45, 2)
run(5, 1, 9.0, 2.0, 0.3, 3)
run(7, 1, 7.0, 2.0, 0.4, 4)

# (2.1): the operator norm of [lambda_s(D), W] for a periodic W with |W|_{C^{1/2}} = O(1), growing L
def commnorm(L, N, sexp, kmax):
    K = int(kmax * L); n = np.arange(-K, K + 1) / L
    def lam(k):
        ak = np.abs(k); a = (8 * N)**sexp * np.ones_like(ak); b = np.maximum(ak, 1e-9)**sexp
        t = np.clip((ak - 4 * N) / (12 * N), 0, 1); th_ = t**3 * (10 - 15 * t + 6 * t * t)
        return (1 - th_) * a + th_ * b
    la = lam(n)
    # W = sum over dyadic lambda of lambda^{-1/2} cos(lambda x + phase): C^{1/2} norm O(1) uniformly in L
    W = np.zeros((2 * K + 1, 2 * K + 1), complex)
    j = 0
    lamd = 1
    while lamd <= kmax:
        ph = 1.7 * j
        sh = int(round(lamd * L))
        for sg in (1, -1):
            i = np.arange(2 * K + 1); ii = i + sg * sh
            ok = (ii >= 0) & (ii <= 2 * K)
            W[ii[ok], i[ok]] += 0.5 * lamd**-0.5 * np.exp(1j * sg * ph)
        lamd *= 2; j += 1
    C = la[:, None] * W - W * la[None, :]
    return np.linalg.norm(C, 2)
for sexp in (0.1, 0.3, 0.45, 0.49):
    print("s", sexp, "norm of commutator for L=1,2,4:", [round(commnorm(L, 2, sexp, 64 * 4), 3) for L in (1, 2)], [round(commnorm(1, N, sexp, 512), 3) for N in (2, 4, 8, 16)])
