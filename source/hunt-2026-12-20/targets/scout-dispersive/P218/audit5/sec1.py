# Own checks for Section 1 of CONSTRUCTOR5 (frozen 14:10).  One core.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import itertools, math, random
import numpy as np, mpmath as mp
mp.mp.dps = 60
random.seed(5); rng = np.random.default_rng(5)

def ball(d, l):
    return [x for x in itertools.product(range(-l, l + 1), repeat=d) if sum(map(abs, x)) <= l]
def adj(x, y): return sum(abs(a - b) for a, b in zip(x, y)) == 1

# ---- Lemma 3(b), Lemma 4: 60 digits, every entry of the quadratic form compared
worst = 0
for d, l, eps in ((1, 2, .3), (1, 6, -.7), (2, 2, .2), (2, 3, .05), (3, 2, -.1)):
    for rep in range(3 if d < 3 else 1):
        B = ball(d, l); j = tuple([0] * d); Bp = [x for x in B if x != j]; n = len(Bp); e = mp.mpf(eps)
        V = [mp.mpf(random.uniform(-1, 1)) for _ in Bp]; E = mp.mpf(random.uniform(-1.5, 1.5))
        H = mp.zeros(n); chi = mp.matrix([1 if adj(x, j) else 0 for x in Bp])
        for a in range(n):
            for b in range(n): H[a, b] = V[a] if a == b else (e if adj(Bp[a], Bp[b]) else 0)
        f = -e * mp.lu_solve(H - E * mp.eye(n), chi)
        Vj = E - e * (chi.T * f)[0]; c = 1 / mp.sqrt(1 + (f.T * f)[0])
        HB = mp.zeros(n + 1); HB[0, 0] = Vj                               # index 0 = j
        for a in range(n):
            HB[0, a + 1] = HB[a + 1, 0] = e * chi[a]
            for b in range(n): HB[a + 1, b + 1] = H[a, b]
        phi = c * mp.matrix([1] + list(f))
        r1 = mp.norm(HB * phi - E * phi)
        U = mp.zeros(n + 1, n)
        for b in range(n):
            U[0, b] = -c * f[b]
            for a in range(n): U[a + 1, b] = (1 if a == b else 0) - c ** 2 / (1 + c) * f[a] * f[b]
        W = mp.zeros(n + 1)                                               # columns phi, U
        for a in range(n + 1):
            W[a, 0] = phi[a]
            for b in range(n): W[a, b + 1] = U[a, b]
        r2 = mp.norm(W.T * W - mp.eye(n + 1))
        M = -(e * c / (1 + c)) * (f * chi.T + chi * f.T) + (c / (1 + c)) ** 2 * (Vj - E) * (f * f.T)
        T = mp.zeros(n + 1); T[0, 0] = E
        for a in range(n):
            for b in range(n): T[a + 1, b + 1] = H[a, b] + M[a, b]
        r3 = mp.norm(W.T * HB * W - T)
        worst = max(worst, r1, r2, r3)
print('Lemma 3(b), 4: largest residual of H_B phi = E phi, unitarity, and the full matrix of the quadratic form (60 digits):', mp.nstr(worst, 3))

# ---- Lemma 1, Lemma 2: Monte Carlo, d = 1, uniform on [-1,1]: D_0 = 1/2, V_* = 1
D0 = .5; Vs = 1.; A0 = 1 + 4 * D0; I = 2 * (Vs + 1)
for eps in (1e-2, 1e-3):
    q = 2 * A0 * eps ** .5; n = 12; m = 200000 // n
    V = rng.uniform(-1, 1, (m, n)); H = V[:, :, None] * np.eye(n) + eps * (np.eye(n, k=1) + np.eye(n, k=-1))
    w, P = np.linalg.eigh(H); P = np.abs(P)
    S32 = np.einsum('txn,tyn->xy', P ** 1.5, P ** .5) / m; S = np.einsum('txn,tyn->xy', P, P) / m
    r = max(S32[x, y] / (D0 * I * q ** abs(x - y)) for x in range(n) for y in range(n) if x != y)
    r2 = max(S[x, y] / (D0 * I * q ** abs(x - y)) for x in range(n) for y in range(n) if x != y)
    G = np.abs(np.linalg.inv(H - .3 * np.eye(n))) ** .5; g = G.mean(0)
    r1 = max(g[x, y] / (A0 * q ** abs(x - y)) for x in range(n) for y in range(n))
    print(f'eps={eps}: q={q:.3f}; largest quotient left side/bound: Lemma 1 {r1:.3f}, E sum|psi(x)|^1.5|psi(y)|^.5 {r:.3f}, E S(x,y) {r2:.3f}')

# ---- Lemma 3: measure of I \ G*, Lipschitz constants on G*  (d = 1, l = 6)
def gstar(eps, l, d=1, ngrid=4000):
    B = ball(d, l); j = tuple([0] * d); Bp = [x for x in B if x != j]; n = len(Bp)
    dist = np.array([sum(map(abs, x)) for x in Bp]); D = np.array([[sum(abs(a - b) for a, b in zip(x, y)) for y in Bp] for x in Bp])
    V = rng.uniform(-1, 1, n); H = np.diag(V) + eps * (D == 1); chi = (dist == 1) * 1.
    lam, Q = np.linalg.eigh(H); E = np.sort(np.concatenate([rng.uniform(-2, 2, ngrid)] + [v + s * np.geomspace(1e-7, .3, 60) for v in lam for s in (1, -1)]))
    G = np.einsum('xa,ea,ya->exy', Q, 1 / (lam[None] - E[:, None]), Q)
    bound = eps ** -.25 * (1 + dist[:, None] + dist[None]) ** (4 * d + 4) * np.exp(-8. * D)
    ok = np.all(np.abs(G) <= bound[None], axis=(1, 2)) & (np.abs(E) <= 2)
    f = -eps * G @ chi; v = E - eps * f @ chi; c = (1 + (f ** 2).sum(1)) ** -.5
    return E, ok, f, v, c, dist
for eps in (1e-4, 1e-6, 1e-8, 1e-10, 1e-12):
    bad = []; Lf = Lv = supf = 0; cm = 1
    for rep in range(40):
        E, ok, f, v, c, dist = gstar(eps, 5)
        g = np.gradient(E); bad.append(((~ok) * g)[np.abs(E) <= 2].sum())
        if ok.sum() < 2: continue
        e = E[ok]; F = f[ok]; h = (v - E)[ok]
        i1 = np.arange(len(e) - 1); de = np.diff(e); k = de > 1e-13
        Lf = max(Lf, (np.abs(np.diff(F, axis=0))[k] / de[k, None] * np.exp(6. * dist)[None]).max() / eps ** .5); supf = max(supf, (np.abs(F) * np.exp(6. * dist)).max() / eps ** .5)
        a, b = rng.integers(0, len(e), (2, 20000)); k = np.abs(e[a] - e[b]) > 1e-12
        Lv = max(Lv, (np.abs(h[a] - h[b])[k] / np.abs(e[a] - e[b])[k]).max() / eps ** 1.5); cm = min(cm, c[ok].min())
    print(f'Lemma 3, d=1, l=5, eps={eps:g}: mean |I minus G*|={np.mean(bad):.4f} ({np.mean(bad) / eps ** .125:.3f} eps^(1/8));  sup|f_x|e^(6|x|)/eps^(1/2) <= {supf:.3g}, Lip {Lf:.3g};  Lip(v-id)/eps^(3/2) <= {Lv:.3g};  min c={cm:.6f}')
