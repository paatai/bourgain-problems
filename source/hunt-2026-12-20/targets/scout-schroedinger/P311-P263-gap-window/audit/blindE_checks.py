"""Audit script: independent numerical checks of the second proof of the density-of-states theorem
(BLIND-E.md, described in Remark 21 of the paper, version 2). One core, floating point; not part of a proof.

Coordinates of the paper: S_E = (sin k)^(-1/2) [[1,-cos k],[0,sin k]], tg_pm = S_E g_pm S_E^(-1) = R_k (1 +- lam M), M^2 = 0.
Even functions only: basis exp(2 i n theta), |n| <= K.

 1. first order term of P* - Q*:  (P* - Q*)F = (lam/4) b (rho_+ F - rho_- F) + O(lam^2)
 2. truncated stationary equation: L(E) and N(E) from f_E, compared with the values of theoremEF_checks_out.txt and
    with a second truncation; size of the inverse of 1 - Pi P* on mean-zero functions
 3. growth of the products, E log|w e(theta)| / (n eps^2), near E = 0 (Lemma 4 of BLIND-E)
"""
import numpy as np, time

t0 = time.time()

def setup(E, lam):
    k = np.arccos(E / 2)
    S = np.array([[1, -np.cos(k)], [0, np.sin(k)]]) / np.sqrt(np.sin(k))
    Si = np.linalg.inv(S)
    gs = [S @ np.array([[E + s * lam, -1], [1, 0]]) @ Si for s in (1, -1)]
    return k, S, gs

def act(g, th):
    x = g[0, 0] * np.cos(th) + g[0, 1] * np.sin(th)
    y = g[1, 0] * np.cos(th) + g[1, 1] * np.sin(th)
    return x, y

def lift(g, k, th):
    """lift of tau_g that is theta + k + small"""
    x, y = act(g, th)
    a = np.arctan2(y, x)
    d = a - (th + k)
    return th + k + (d - 2 * np.pi * np.round(d / (2 * np.pi)))

def mat_composition(g, k, K, M, half):
    """matrix of F -> (tau_g')^(half/2) F o tau_g in the basis exp(2 i n theta)"""
    th = np.pi * np.arange(M) / M
    x, y = act(g, th)
    der = 1 / (x * x + y * y)
    ph = lift(g, k, th)
    n = np.arange(-K, K + 1)
    out = np.empty((2 * K + 1, 2 * K + 1), complex)
    w = der ** (half / 2)
    for i, nn in enumerate(n):
        c = np.fft.fft(w * np.exp(2j * nn * ph)) / M
        out[:, i] = c[n % M]
    return out

print("1. first order term of P* - Q*")
rng = np.random.default_rng(1)
for E in (0.0, 0.7, 1.5):
    for lam in (0.1, 0.05, 0.025, 0.0125):
        k, S, gs = setup(E, lam)
        M = 4096
        th = np.pi * np.arange(M) / M
        Mm = np.array([[np.cos(k)], [-np.sin(k)]]) @ np.array([[1, np.cos(k) / np.sin(k)]])
        u = th - k
        c, s = np.cos(u), np.sin(u)
        b = 2 * ((Mm[0, 0] * c + Mm[0, 1] * s) * c + (Mm[1, 0] * c + Mm[1, 1] * s) * s)
        worst = 0
        for trial in range(20):
            n = np.arange(-60, 61)
            co = rng.normal(size=121) + 1j * rng.normal(size=121)
            F = lambda t: (np.exp(2j * np.outer(t, n)) @ co)
            nF = np.sqrt(np.sum(abs(co) ** 2))
            r, p = [], []
            for g in gs:
                gi = np.linalg.inv(g)
                x, y = act(gi, th)
                der = 1 / (x * x + y * y)
                tau = np.arctan2(y, x)
                v = F(tau)
                r.append(np.sqrt(der) * v)
                p.append(der * v)
            diff = (p[0] + p[1]) / 2 - (r[0] + r[1]) / 2 - lam / 4 * b * (r[0] - r[1])
            worst = max(worst, np.sqrt(np.mean(abs(diff) ** 2)) / nF)
        print(f"  E={E:3.1f} lam={lam:6.4f}  ||(P*-Q*)F - main term|| / (lam^2 ||F||) <= {worst/lam**2:.3f}")

print("2. truncated stationary equation")
def solve(E, lam, K, M=None):
    M = M or 8 * K
    k, S, gs = setup(E, lam)
    P = sum(mat_composition(g, k, K, M, 0) for g in gs) / 2
    Pst = P.conj().T                       # adjoint = transfer operator on densities, truncated on both sides
    idx = np.arange(2 * K + 1) != K
    A = np.eye(2 * K) - Pst[np.ix_(idx, idx)]
    q = Pst[idx, K]
    w = np.linalg.solve(A, q)
    f = np.zeros(2 * K + 1, complex)
    f[K] = 1
    f[idx] = w
    th = np.pi * np.arange(M) / M
    n = np.arange(-K, K + 1)
    dens = (np.exp(2j * np.outer(th, n)) @ f).real
    psi = sum(0.5 * np.log(sum(z * z for z in act(g, th))) for g in gs) / 2
    beta = sum(lift(g, k, th) - th for g in gs) / 2
    L = np.mean(psi * dens)
    Nn = 1 - np.mean(beta * dens) / np.pi
    wts = np.abs(2 * n[idx]).astype(float)
    inv = np.linalg.inv(A)
    norm1 = np.linalg.norm((wts[:, None] * inv) / wts[None, :], 2)
    return L, Nn, dens.min(), lam ** 2 * norm1

for E, lam in ((1.0, 0.4), (0.5, 0.4), (0.0, 0.3), (0.02, 0.3), (1.2, 0.2), (0.0, 0.1), (0.01, 0.1)):
    L, Nn, mn, nr = solve(E, lam, 100)
    L2, N2, mn2, nr2 = solve(E, lam, 160)
    print(f"  E={E:4.2f} lam={lam:3.1f}: L={L:.8f} ({L2:.8f})  N={Nn:.8f} ({N2:.8f})  min density {mn2:.3f}  lam^2||(1-Pi P*)^-1||_1 = {nr:.3f} ({nr2:.3f})")

print("3. growth of the products near E = 0: min over theta of E log|w e(theta)| / (n eps^2), n = ceil(4/lam^2)")
for lam in (0.1, 0.05, 0.03):
    for t in (0.0, 0.3, 1.0, 3.0, 30.0):
        E = t * lam ** 2
        k, S, gs = setup(E, lam)
        n = int(np.ceil(4 / lam ** 2))
        K, M = 40, 512
        P = sum(mat_composition(g, k, K, M, 0) for g in gs) / 2
        th = np.pi * np.arange(M) / M
        psi = sum(0.5 * np.log(sum(z * z for z in act(g, th))) for g in gs) / 2
        c = np.fft.fft(psi) / M
        v = c[np.arange(-K, K + 1) % M]
        tot = np.zeros_like(v)
        for j in range(n):
            tot += v
            v = P @ v
        vals = (np.exp(2j * np.outer(th, np.arange(-K, K + 1))) @ tot).real
        eps = lam / np.sin(k)
        print(f"  lam={lam:4.2f} E={t:4.1f} lam^2: {vals.min()/(n*eps**2):.4f}")
print(f"time {time.time()-t0:.1f} s")
