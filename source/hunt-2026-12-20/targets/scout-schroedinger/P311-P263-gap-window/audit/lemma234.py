"""Audit checks (floating point) of Lemma 2, Lemma 3, Lemma 4, (6.1) and the conjugation by S.

Matrix elements <rho_g e_n, e_m> are computed by FFT of (tau_{g^-1}')^{1/2} exp(i n tau_{g^-1}) on a fine grid.
Spectrum on BOTH sides of 0 is used, and both parities (the author's check_gap.py has only even n > 0).
"""
import numpy as np
from scipy.linalg import expm, eigh
rng = np.random.default_rng(3)
X = np.array([[0, 1.], [0, 0]]); Y = np.array([[0, 0], [1., 0]]); I2 = np.eye(2)


def tau(g, th):
    """continuous lift of the action on directions, and |g e|"""
    x = g[0, 0] * np.cos(th) + g[0, 1] * np.sin(th); y = g[1, 0] * np.cos(th) + g[1, 1] * np.sin(th)
    t = np.unwrap(np.arctan2(y, x))
    return t, np.hypot(x, y)


def block(g, ns, M=None):
    """matrix of rho_g on span{e_n : n in ns}"""
    m = int(np.max(np.abs(ns)))
    if M is None:
        M = 1
        while M < 16 * m + 256: M *= 2
    th = 2 * np.pi * np.arange(M) / M
    t, r = tau(np.linalg.inv(g), th)
    out = np.empty((len(ns), len(ns)), complex)
    for i, n in enumerate(ns):
        F = np.fft.fft(np.exp(1j * n * t) / r) / M
        out[:, i] = F[ns % M]
    return out


def lem2(N, parity, noise=0.0):
    ns = np.array([n for n in list(range(-4 * N, -N + 1)) + list(range(N, 4 * N + 1)) if n % 2 == parity])
    d = 1 / (2 * N); A = np.zeros((len(ns), len(ns)), complex)
    for Z in (X, Y):
        g = expm(d * Z)
        if noise:
            p, q, r = rng.normal(size=3); K = np.array([[p, q], [r, -p]]); K /= np.linalg.norm(K, 2)
            g = g @ expm(noise * d * K)
        B = block(g, ns); A += 2 * np.eye(len(ns)) - B - B.conj().T
    return eigh(A, eigvals_only=True, subset_by_index=[0, 0])[0]


print("Lemma 2: min of sum_Z |f-rho_{exp(dZ)}f|^2/|f|^2, spectrum N<=|n|<=4N, both signs; classical limit 8 sin^2(1/8) =", 8 * np.sin(1 / 8) ** 2)
for N in (4, 8, 16, 32, 64, 128, 256, 512):
    print(f"  N={N:4d}  even n: {lem2(N, 0):.5f}   odd n: {lem2(N, 1):.5f}   with |g-exp(dZ)| = 0.05 d: {lem2(N, 0, 0.05):.5f}", flush=True)


# ---------- Lemma 3
def chi_profile():
    """chi(r) smooth, supported in [1,4], sum_j chi(2^-j r)^2 = 1"""
    def h(x):  # smooth step 0 -> 1 on [0,1]
        x = np.clip(x, 0, 1); a = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0); b = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-300)), 0)
        return a / (a + b)
    def chi(r):
        l = np.log2(np.maximum(r, 1e-300))        # support l in [0,2]
        up = np.sin(np.pi / 2 * h(l)); dn = np.cos(np.pi / 2 * h(l - 1))
        return np.where(l <= 0, 0, np.where(l < 1, up, np.where(l < 2, dn, 0)))
    return chi


chi = chi_profile(); rr = np.linspace(1.0, 50, 2000)
print("Lemma 3: partition of unity error", np.max(np.abs(sum(chi(rr * 2.0 ** (-j)) ** 2 for j in range(-3, 8)) - 1)))
for parity in (0, 1):
    for s in (0.3, 0.1, 0.01):
        row = []
        for Mx in (64, 128, 256, 512):
            big = int(Mx * (1 + 3 * s)) + 40      # rows kept beyond the columns, so that nothing leaks out
            ns = np.array([n for n in range(-big, big + 1) if n % 2 == parity]); col = np.abs(ns) <= Mx
            best = 0
            for Z in (X, Y):
                B = block(I2 + s * Z, ns); T = np.zeros((col.sum(), col.sum()), complex)
                for j in range(0, 14):
                    c = chi(np.abs(ns) * 2.0 ** (-j)); K = (B * c[None, :] - c[:, None] * B)[:, col]
                    T += K.conj().T @ K
                best = max(best, eigh(T, eigvals_only=True, subset_by_index=[col.sum() - 1, col.sum() - 1])[0])
            row.append(f"|n|<={Mx}: {best / s ** 2:.3f}")
        print(f"  parity {parity} s={s}:  norm of sum_j [rho,chi_j]*[rho,chi_j] / s^2 = " + "  ".join(row), flush=True)


# ---------- Lemma 4, (6.1), S
def act(g, f, th):
    """(rho_g f)(th) for a trigonometric polynomial f given as dict"""
    t, r = tau(np.linalg.inv(g), th)
    return evalf(f, t) / r


def evalf(f, t): return sum(c * np.exp(1j * n * t) for n, c in f.items())


def rho_apply(g, F):
    """rho_g applied to a function F given as a callable"""
    gi = np.linalg.inv(g)
    def G(th):
        th = np.asarray(th); x = gi[0, 0] * np.cos(th) + gi[0, 1] * np.sin(th); y = gi[1, 0] * np.cos(th) + gi[1, 1] * np.sin(th)
        return F(np.arctan2(y, x)) / np.hypot(x, y)
    return G


Mg = 4096; th = 2 * np.pi * np.arange(Mg) / Mg
nor = lambda F: np.sqrt(np.mean(np.abs(F(th)) ** 2))
worst4 = 9; worstS = 0; worst61 = 0; worsth = 0; eqmin = 9
for it in range(3000):
    E = rng.uniform(-1.9, 1.9); lam = 10 ** rng.uniform(-3, -0.5); s = 2 * lam
    gp = np.array([[E + lam, -1], [1, 0]]); gm = np.array([[E - lam, -1], [1, 0]])
    f = {int(n): rng.normal() + 1j * rng.normal() for n in rng.integers(-12, 13, size=rng.integers(1, 6))}
    G = lambda t, f=f: evalf(f, t)
    ip, im = np.linalg.inv(gp), np.linalg.inv(gm)
    def Q(F): A, B = rho_apply(ip, F), rho_apply(im, F); return lambda t: 0.5 * (A(t) + B(t))
    kE = np.array([[1, -(E + lam)], [0, 1]]); Gp = rho_apply(kE, G); u = I2 + s * X; v = I2 + s * Y
    D = sum(nor(lambda t, w=w: Gp(t) - rho_apply(w, Gp)(t)) for w in (u, v))
    lhs = nor(G) ** 2 - nor(Q(Q(G))) ** 2
    worst4 = min(worst4, lhs / D ** 2)
    kap = np.arccos(E / 2); S = np.array([[1, -np.cos(kap)], [0, np.sin(kap)]]) / np.sqrt(np.sin(kap)); Si = np.linalg.inv(S)
    rot = np.array([[np.cos(kap), -np.sin(kap)], [np.sin(kap), np.cos(kap)]]); cot = np.array([[1, np.cos(kap) / np.sin(kap)], [0, 0]])
    worstS = max(worstS, np.abs(S @ gp @ Si - rot - lam * cot).max(), np.abs(S @ gm @ Si - rot + lam * cot).max())
    h = gp @ u @ ip; worsth = max(worsth, np.abs(kE @ h @ np.linalg.inv(kE) - np.linalg.inv(v)).max(), np.abs(gp @ im - u).max(), np.abs(ip @ gm - v).max(), np.abs(kE @ u @ np.linalg.inv(kE) - u).max())
    if abs(E) < 1.5:
        sig = lambda t: 1 / ((S[0, 0] * np.cos(t) + S[0, 1] * np.sin(t)) ** 2 + (S[1, 0] * np.cos(t) + S[1, 1] * np.sin(t)) ** 2)
        def P1(F):
            def R(t):
                a = [np.arctan2(g[1, 0] * np.cos(t) + g[1, 1] * np.sin(t), g[0, 0] * np.cos(t) + g[0, 1] * np.sin(t)) for g in (gp, gm)]
                return 0.5 * (F(a[0]) + F(a[1]))
            return R
        sF = lambda t: np.sqrt(sig(t)) * G(t)
        dif = nor(lambda t: np.sqrt(sig(t)) * P1(G)(t) - Q(sF)(t)); worst61 = max(worst61, dif / (lam * nor(sF)))
print("Lemma 4: smallest (|G|^2-|Q^2G|^2)/D(rho_k G)^2 over 3000 random (E,lambda,G):", worst4, " (claimed >= 1/36 =", 1 / 36, ")")
print("S g S^-1, k h k^-1, g+g-^-1, g+^-1g-: largest entry error", worstS, worsth)
print("(6.1): largest |sigma^(1/2)P_1F - Q sigma^(1/2)F|/(lambda |sigma^(1/2)F|), |E|<1.5:", worst61)
