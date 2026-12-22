# Audit of the paper p027 (version sha256 6de5c0cf...): Lemmas 2, 3, Proposition 5, (4.1), Corollary 11(c),
# Theorem 13, Corollary 14. Floating point tests of every identity and inequality, with the true parameters
# N = 4^{n+1} for n = 1, 2, 3 (and 4 for Lemma 2). Written by the auditing agent. The proof uses no computation.
import numpy as np
from itertools import product

rng = np.random.default_rng(20261222)


def cg(*shape):
    return (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)


def nu_of(n):
    nu = 1
    while 4 ** nu < n:
        nu += 1
    return nu


def I_num(p, nu, M=1 << 12):
    y = (np.arange(M) + 0.5) * 2 * np.pi / M
    F = np.ones(M) + 2 * sum((1 - k / nu) * np.cos(k * y) for k in range(1, nu))
    return (np.sin(y) ** p * np.sin(nu * y) * F).mean()      # exact for this trigonometric polynomial


def rho_coef(n):
    nu = nu_of(n)
    I = [I_num(p, nu) for p in range(n + 1)]
    c = {}
    for e in product((-1, 0, 1), repeat=n):
        if sum(e) == -1:
            a = sum(map(abs, e))
            c[sum(ej * 4 ** (j + 1) for j, ej in enumerate(e))] = 2.0 ** (1 - a) * I[a]
    return c, 1 / (2 * nu)


def normX(x, N):
    return max(np.abs(x).max(), np.sqrt((np.abs(x) ** 2).sum() / N))


# ---------------------------------------------------------------- Lemma 2 and Lemma 3
print("Lemma 2: local search for sup over h, b of the left side of (2.4), random unit vectors, N = 4^{n+1}")
A = {}
for n in (1, 2, 3, 4):
    N = 4 ** (n + 1)
    a = cg(n * N, N)
    a /= np.linalg.norm(a, axis=1, keepdims=True)
    A[n] = a
    best = 0
    for _ in range(12 if n < 4 else 4):
        h = cg(N)
        h /= np.linalg.norm(h)
        old = 0
        for it in range(60):
            t = np.abs(a.conj() @ h) ** 2                       # |<h, a_s>|^2
            S = np.argpartition(-t, N - 1)[:N]
            val = t[S].sum()
            if val - old < 1e-9:
                break
            old = val
            # top right singular vector of h -> (<h, a_s>)_{s in S} by a few power steps
            for _ in range(15):
                h = a[S].T @ (a[S].conj() @ h)
                h /= np.linalg.norm(h)
        best = max(best, old)
    print("n = %d, N = %4d: found %.3f, proved bound 48(1+log n) = %.1f" % (n, N, best, 48 * (1 + np.log(n))))

print("\nLemma 3 and (4.1), n = 1, 2, 3: E J = id, ||J(x)|| <= 7 sqrt(1+log n) ||x||, ||E(b)|| <= ||b||")
for n in (1, 2, 3):
    N, m = 4 ** (n + 1), n * 4 ** (n + 1)
    a = A[n]
    J = lambda x: x[:, None] * a.conj()                          # (J(x) h)_s = x_s <h, a_s>
    E = lambda b: np.einsum('sk,sk->s', b, a)                    # (b a_s)_s
    w1 = w2 = w3 = 0
    for t in range(40):
        x = cg(m) if t % 2 else (rng.random(m) < 1 / n) * np.exp(2j * np.pi * rng.random(m))
        w1 = max(w1, np.abs(E(J(x)) - x).max())
        w2 = max(w2, np.linalg.norm(J(x), 2) / normX(x, N))
        if t % 3 == 0:
            b = cg(m, N)
        elif t % 3 == 1:
            b = np.linalg.qr(cg(m, N))[0]
        else:
            b = J(x) / np.maximum(np.abs(x), 1e-9)[:, None]
        w3 = max(w3, normX(E(b), N) / np.linalg.norm(b, 2))
    # the extreme case for the l2 part of E: b with |b^* e_s| = |<a_s, b^* e_s>|
    print("n = %d: error of E J = id %.1e, max ||J(x)||/||x|| = %.3f (bound %.2f), max ||E(b)||/||b|| = %.3f (bound 1)"
          % (n, w1, w2, 7 * np.sqrt(1 + np.log(n)), w3))

# ---------------------------------------------------------------- Proposition 5 with the function of Lemma 6
print("\nProposition 5, rho of Lemma 6, random extensions V that do not commute with rotations")
for n in (2, 3):
    N, m = 4 ** (n + 1), n * 4 ** (n + 1)
    c, kappa = rho_coef(n)
    D = max(abs(k) for k in c)
    s = np.exp(2j * np.pi * np.arange(m) / m)
    for scale in (0.02, 0.2):
        # V(z^k) in X_n: for 0 <= k <= Dmax forced, for k < 0 arbitrary
        Dm = N // 2
        V = {k: c.get(k, 0) * s ** k for k in range(0, Dm)}
        for k in range(1, Dm):
            V[-k] = scale * cg(m) * rng.random(m) + (c.get(-k, 0) * s ** (-k) if rng.random() < .5 else 0)
        Phi = {k: np.mean([(np.conj(s[t]) ** k) * V[k][t] for t in range(m)]) for k in V}
        e1 = max(abs(Phi[k] - c.get(k, 0)) for k in V if k >= 0)
        r2 = max(abs(Phi[k]) / (normX(V[k], N) / np.sqrt(n)) for k in V if normX(V[k], N) > 0)
        # h with hhat(k) = Phi(z^{-k}) - rhohat(-k), k >= 1
        L = 8 * m
        hc = np.zeros(L, complex)
        for k in range(1, Dm):
            hc[k] = Phi[-k] - c.get(-k, 0)
        h = np.fft.ifft(hc) * L
        l1 = np.abs(h).mean()
        paley = np.sqrt(sum(abs(hc[4 ** j]) ** 2 for j in range(1, n + 1)))
        # duality for a random trigonometric polynomial f and definition of Phi with f_s
        fc = {k: cg(1)[0] for k in V}
        zz = np.exp(2j * np.pi * np.arange(L) / L)
        fval = sum(fc[k] * zz ** k for k in fc)
        lhs = 0
        for t in range(m):
            lhs += sum(fc[k] * np.conj(s[t]) ** k * V[k][t] for k in fc)
        lhs = lhs / m - sum(c.get(k, 0) * fc[k] for k in fc)
        e2 = abs(lhs - (fval * h).mean())
        tri = min(abs(Phi[-4 ** j]) + abs(hc[4 ** j]) for j in range(1, n + 1)) - kappa
        print("n = %d, scale %.2f: |Phi(z^k) - rhohat(k)| <= %.1e (k >= 0); max ratio in (3.2) %.3f <= 1; duality error %.1e; Paley %.4f <= %.4f; kappa - triangle %.1e <= 0"
              % (n, scale, e1, r2, e2, paley, 2 * l1, -tri))

# ---------------------------------------------------------------- Corollary 11(c)
print("\nCorollary 11(c): maps j, e between X (nN = 2^q coordinates) and dyadic BMO, random labels")


def bmo(coef):                       # coef[l] = array of <b, h_J>, |J| = 2^-l
    S = np.zeros(2 ** (len(coef) - 1) * 2)
    best = 0
    for l in range(len(coef) - 1, -1, -1):
        S = np.abs(coef[l]) ** 2 + (S[0::2] + S[1::2])
        best = max(best, (S * 2.0 ** l).max())
    return np.sqrt(best)


for n, N in ((2, 64), (2, 4), (4, 4), (4, 1), (8, 1), (4, 8)):
    m = n * N
    q = int(np.log2(m))
    lev = n * q + 1
    lab = {}
    for i in range(1, n + 1):
        par = 2 ** ((i - 1) * q)
        lab[i] = np.concatenate([rng.permutation(m) for _ in range(par)])
    r1 = r2 = r3 = r4 = 0
    for t in range(12):
        x = cg(m) if t % 3 else (np.arange(m) < N) * 1.0
        coef = [np.zeros(2 ** l, complex) for l in range(lev)]
        for i in range(1, n + 1):
            coef[i * q] = 2.0 ** (-i * q / 2) * x[lab[i]]
        b2 = bmo(coef) ** 2
        r1 = max(r1, b2 / (np.abs(x).max() ** 2 + (np.abs(x) ** 2).sum() / N))

        def e(co):
            out = np.zeros(m, complex)
            for i in range(1, n + 1):
                beta = 2.0 ** (i * q / 2) * co[i * q]
                np.add.at(out, lab[i], N * 2.0 ** (-i * q) * beta)
            return out
        r2 = max(r2, np.abs(e(coef) - x).max())
        co = [cg(2 ** l) * 2.0 ** (-l / 2) * rng.random() for l in range(lev)]
        nb = bmo(co)
        y = e(co)
        r3 = max(r3, np.abs(y).max() / nb)
        r4 = max(r4, np.sqrt((np.abs(y) ** 2).sum() / N) / nb)
        y = e(coef)
        r3 = max(r3, np.abs(y).max() / np.sqrt(b2))
        r4 = max(r4, np.sqrt((np.abs(y) ** 2).sum() / N) / np.sqrt(b2))
    print("n = %d, N = %2d, q = %d: ||j(x)||^2/(max^2 + mean) = %.4f <= 1, error e(j(x)) = x: %.1e, ||e(b)||/||b||: sup part %.3f, l2 part %.3f (<= 1)"
          % (n, N, q, r1, r2, r3, r4))

# ---------------------------------------------------------------- Theorem 13, Corollary 14
print("\nTheorem 13 and Corollary 14: T_1 = S^T, T_2 = S (truncated shifts), Gamma a random Hankel matrix")
for d in (4, 9, 16):
    S = np.diag(np.ones(d - 1), -1).astype(complex)
    g = cg(2 * d)
    G = np.array([[g[i + j] if i + j < d else 0 for j in range(d)] for i in range(d)])   # S^T G = G S on C^d
    err0 = np.abs(S.T @ G - G @ S).max()
    T = np.block([[S.T, G], [np.zeros((d, d)), S]])

    def poly(co, X):
        out = np.zeros_like(X)
        P = np.eye(X.shape[0], dtype=complex)
        for ck in co:
            out = out + ck * P
            P = P @ X
        return out
    der = lambda co: np.array([k * co[k] for k in range(1, len(co))] or [0])
    delta = lambda co: G @ poly(der(co), S)
    co = cg(12)
    e1 = np.abs(poly(co, T)[:d, d:] - delta(co)).max()
    f1, f2 = cg(7), cg(6)
    f12 = np.convolve(f1, f2)
    e2 = np.abs(delta(f12) - (poly(f1, S.T) @ delta(f2) + delta(f1) @ poly(f2, S))).max()
    e3 = np.abs(poly(f1, S.T) @ delta(f2) - delta(f2) @ poly(f1, S)).max()
    # (6.3) with g = 2 P_+ b - bhat(0), b real, ||b|| = 1/2
    L = 512
    b = np.zeros(L, complex)
    b[0] = rng.standard_normal()
    for k in range(1, 9):
        b[k] = cg(1)[0]
        b[-k] = np.conj(b[k])
    bv = (np.fft.ifft(b) * L).real
    b *= .5 / np.abs(bv).max()
    gcoef = np.concatenate([[b[0]], 2 * b[1:9]])
    gv = sum(gcoef[k] * np.exp(2j * np.pi * k * np.arange(L) / L) for k in range(9))
    e4 = np.abs(gv.real - bv * .5 / np.abs(bv).max()).max()
    eg = np.fft.fft(np.exp(gv)) / L
    emg = np.fft.fft(np.exp(-gv)) / L
    rhs = delta(eg[:80]) @ poly(emg[:80], S)
    e5 = np.abs(delta(gcoef) - rhs).max()
    print("d = %2d: errors: Hankel %.1e, f(T)_12 %.1e, (6.1) %.1e, (6.2) %.1e, Re g = b %.1e, (6.3) %.1e; sup|e^g| = %.4f, sup|e^-g| = %.4f, e^{1/2} = %.4f"
          % (d, err0, e1, e2, e3, e4, e5, np.abs(np.exp(gv)).max(), np.abs(np.exp(-gv)).max(), np.exp(.5)))
