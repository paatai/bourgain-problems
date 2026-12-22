"""Referee's own checks for CONSTRUCTOR-2.md (sha256 d0d74564...). Sanity checks, not proofs.

A  kernel (3.4): identity, constant 3;  regular functions: constant 100
B  Step 2 (i), (ii) and the sup norm of eta, with an exact outer function (exp of an analytic polynomial)
C  Lemma 7: L1 norms of the kernels in (a), (b) and of kappa_i in (4.6)
D  (3.5): norm of (1-P_delta)R_-: L2(1/varpi) -> L2(1/w), true weights w_I, couplings that change on all scales >= delta
E  (3.7): (1-q) int S / M for point masses, true weights w_I, the same couplings
F  4.3 for a Blaschke product b: b^N (V_N g)(z(y),y) is analytic, sup norm <= 3
G  Theorem 5: the two identities for G_j, with a non-constant analytic pole
H  Proposition 6: loss for n = 1 with R_- and with (1-P_delta)R_-; the same for a functional on a finer scale
"""
import numpy as np

rng = np.random.default_rng(20261222)
TAU = 2 * np.pi


def freqs(n):
    return np.fft.fftfreq(n, 1 / n).round().astype(int)


def mult(h, m, axis=0):
    c = np.fft.fft(h, axis=axis)
    sh = [1] * h.ndim
    sh[axis] = len(m)
    return np.fft.ifft(c * m.reshape(sh), axis=axis)


def G_of(g):
    """boundary values of the analytic function with real part g and real mean"""
    n = g.shape[-1]
    c = np.fft.fft(g, axis=-1) / n
    k = freqs(n)
    c = np.where(k < 0, 0, np.where(k > 0, 2 * c, c))
    return np.fft.ifft(c, axis=-1) * n


def A():
    worst = 0
    for d in (1, .7, .5, .1, .01, 1e-3):
        s = np.concatenate([np.geomspace(1e-7, np.pi, 20001), -np.geomspace(1e-7, np.pi, 20001)])
        r = 1 - d
        k1 = 1 / (1 - np.exp(-1j * s)) - 1 / (1 - r * np.exp(-1j * s))
        k2 = d * np.exp(-1j * s) / ((1 - np.exp(-1j * s)) * (1 - r * np.exp(-1j * s)))
        assert np.max(np.abs(k1 - k2) / np.abs(k2)) < 1e-6
        a = np.abs(np.exp(1j * s) - 1)
        worst = max(worst, np.max(np.abs(k2) * a * (d + a) / d))
    reg = 0
    for d in (.5, .1, .01, 1e-3):
        x = np.linspace(0, TAU * d, 401)
        for t in np.concatenate([np.linspace(-3 * d, TAU * d + 3 * d, 61), [np.pi]]):
            P = 1 / np.abs(np.exp(1j * x) - (1 - d) * np.exp(1j * t)) ** 2
            Q = 1 / (d + np.abs(np.exp(1j * x) - np.exp(1j * t))) ** 2
            reg = max(reg, P.max() / P.min(), Q.max() / Q.min())
    print(f"A  sup |k| |s|(delta+|s|)/delta = {worst:.3f} (claim <= 3);  regular functions: sup ratio {reg:.1f} (claim <= 100)")


def outer_half(n, deg=6, size=1.0):
    x = TAU * np.arange(n) / n
    a = (rng.normal(size=deg) + 1j * rng.normal(size=deg)) * size / np.sqrt(deg)
    ex = lambda r: np.exp(sum(a[m] * (r * np.exp(1j * x)) ** m for m in range(deg)))
    return ex


def B():
    n = 256
    k = freqs(n)
    err1 = err2 = 0
    for d in (1, .3, .05):
        P = outer_half(n)
        p1, pin = P(1), P(1 - d)
        eta = pin / p1
        F = np.zeros((n, n), complex)
        for a in range(-25, 26):
            for b in range(-25, 26):
                F[a % n, b % n] = rng.normal() + 1j * rng.normal()
        Z = F.copy()
        neg = (k[:, None] <= 0) & (k[None, :] <= 0)
        Z[neg] = 0
        F, Z = np.fft.ifft2(F), np.fft.ifft2(Z)
        m = np.where(k <= 0, 1 - (1 - d) ** np.abs(k).astype(float), 0)
        R = lambda h: p1[:, None] * mult(h / p1[:, None], m)
        g = np.zeros((n, n), complex)
        for a in range(13):
            for b in range(13):
                g[a, b] = rng.normal() + 1j * rng.normal()
        Pg = np.fft.ifft2(g * np.where(k >= 0, (1 - d) ** np.abs(k).astype(float), 0)[:, None])
        g = np.fft.ifft2(g)
        lhs, rhs = np.mean((F - R(F)) * g), np.mean(F * eta[:, None] * Pg)
        err1 = max(err1, abs(lhs - rhs) / abs(rhs))
        c = np.fft.fft(R(Z), axis=1)
        err2 = max(err2, np.abs(c[:, k <= 0]).max() / np.abs(c).max())
    print(f"B  Step 2 (i): relative error {err1:.1e};  Step 2 (ii): y-frequencies <= 0 of R Z: {err2:.1e}")


def l1_of_coeffs(c):
    n = 1 << int(np.ceil(np.log2(16 * len(c) + 64)))
    return np.abs(np.fft.ifft(c, n) * n).mean()


def C():
    a = max(l1_of_coeffs((1 - d) ** np.arange(int(40 / d)) - (1 - 2 * d) ** np.arange(int(40 / d)))
            for d in 2.0 ** -np.arange(1, 13))
    b = 0
    for d in (.5, .6, .8, .999, 1.0):
        c = (1 - d) ** np.arange(200.0)
        c[0] = 0
        b = max(b, l1_of_coeffs(c))
    ki = 0
    v = lambda k, N: np.minimum(1, 2 * np.maximum(0, 1 - k / N))
    for h in (.5, .3, .1, .01, .001):
        N = int(np.ceil(1 / h))
        for i in range(6):
            k = np.arange(2 ** (i + 1) * N + 2.0)
            ki = max(ki, l1_of_coeffs((1 - h) ** k * (v(k, 2 ** (i + 1) * N) - v(k, 2 ** i * N))))
    print(f"C  L1 norms: (a) sup over delta=2^-1..2^-12: {a:.3f};  (b) {b:.3f};  kappa_i in (4.6): {ki:.3f}")


def coupling(m, ny, step=2.0):
    """varpi_J(y) for 2^m arcs J: product over the scales 2^-1..2^-m of random factors that depend on
    the dyadic interval of x and on a random dyadic-like set of y; mass 1 in y for each J."""
    M = 1 << m
    L = np.zeros((M, ny))
    for s in range(1, m + 1):
        lab = np.repeat(np.arange(1 << s), M >> s)
        sig = rng.choice([-1, 1], size=(1 << s, ny >> max(0, int(np.log2(ny)) - s - 1)))
        sig = np.repeat(sig, ny // sig.shape[1], axis=1)
        L += np.log(step) * sig[lab]
    w = np.exp(L)
    # regular in x at the scale delta: smooth the arcs by the kernel r^-4 (keeps multi-scale structure)
    r = np.abs(np.arange(M)[:, None] - np.arange(M)[None, :])
    r = 1 + np.minimum(r, M - r)
    w = (r ** -4.0) @ w
    return w / w.mean(axis=1, keepdims=True)


def weights(vp):
    M = vp.shape[0]
    r = np.abs(np.arange(M)[:, None] - np.arange(M)[None, :])
    r = 1 + np.minimum(r, M - r)
    v = 1 + (r ** -1.5) @ vp
    return np.abs(G_of(np.sqrt(v))) ** 2, v


def D():
    out = []
    for m in (2, 3, 4, 5, 6, 7):
        d, per = 2.0 ** -m, 8
        M, n, ny = 1 << m, (1 << m) * per, 256
        k = freqs(n)
        s = np.where(k <= 0, 1 - (1 - d) ** np.abs(k).astype(float), 0)
        T = np.fft.ifft(np.fft.fft(np.eye(n), axis=0) * s[:, None], axis=0)
        best = Bmax = 0
        for trial in range(3):
            vp = coupling(m, ny, step=(1.5, 2, 4)[trial])
            Bmax = max(Bmax, (vp / np.roll(vp, 1, axis=0)).max(), (np.roll(vp, 1, axis=0) / vp).max())
            w, _ = weights(vp)
            cols = np.unique(np.concatenate([vp.max(axis=0).argsort()[-3:], rng.integers(0, ny, 5)]))
            for y in cols:
                om, ww = np.repeat(vp[:, y], per), np.repeat(w[:, y], per)
                best = max(best, np.linalg.norm(T * np.sqrt(om)[None, :] / np.sqrt(ww)[:, None], 2))
        out.append(f"1/{M}: {best:.2f} (B={Bmax:.0f})")
    print("D  norm in (3.5), Psi = 1:  " + "  ".join(out))


def E():
    for q in (.8, .95):
        out = []
        for m in (2, 3, 4, 5, 6, 7):
            d, M = 2.0 ** -m, 1 << m
            n = 1024
            per = n // M
            k = freqs(n)
            s = np.where(k <= 0, 1 - (1 - d) ** np.abs(k).astype(float), 0)
            e = np.exp(1j * TAU * np.arange(n) / n)
            worst = 0
            for trial in range(4):
                vp = coupling(m, n, step=(1.5, 2, 4, 4)[trial])
                w, _ = weights(vp)
                w = np.repeat(w, per, axis=0)
                # one point mass in x for each y, sampled from varpi (conditional law of x given y)
                p = np.repeat(vp, per, axis=0)
                p /= p.sum(axis=0)
                u01 = rng.random(n)
                tau = (np.cumsum(p, axis=0) < u01[None, :]).sum(axis=0).clip(0, n - 1)
                if trial == 3:
                    tau = p.argmax(axis=0)
                F = np.zeros((n, n), complex)
                F[tau, np.arange(n)] = n * np.exp(1j * TAU * rng.random(n))
                u = np.abs(F).mean(axis=1)
                Mn = u.mean() / 2
                ker = 1 / d / (1 + np.abs(e[:, None] - e[None, :]) / d) ** 2
                U = Mn + ker @ u / n
                P12 = np.exp(G_of(np.log(1 + u / U)) / 2)
                a = np.abs(P12[:, None] * mult(F / P12[:, None], s))
                S = ((a ** q * w ** (1 - q)).mean(axis=1)) ** (1 / q)
                worst = max(worst, (1 - q) * S.mean() / Mn)
            out.append(f"1/{M}: {worst:.2f}")
        print(f"E  (1-q) int S / M, q={q}:  " + "  ".join(out))


def F_():
    n = 2048
    y = TAU * np.arange(n) / n
    e = np.exp(1j * y)
    k = freqs(n)
    al = .5 + .3j
    b = e * (e - al) / (1 - np.conj(al) * e)
    worst = sup = 0
    for h in (.5, .2, .07):
        N = int(np.ceil(1 / h))
        z = (1 - h) * np.conj(b)
        for _ in range(5):
            deg = 3 * N
            g = rng.normal(size=(deg, 9)) + 1j * rng.normal(size=(deg, 9))
            X = np.exp(1j * TAU * np.outer(np.arange(512) / 512, np.arange(deg)))
            Y = np.exp(1j * TAU * np.outer(np.arange(64) / 64, np.arange(9)))
            g /= np.abs(X @ g @ Y.T).max()
            v = np.minimum(1, 2 * np.maximum(0, 1 - np.arange(deg) / N))
            val = b ** N * sum(v[j] * z ** j * (g[j] @ np.array([e ** l for l in range(9)])) for j in range(N))
            c = np.fft.fft(val) / n
            worst = max(worst, np.abs(c[k < 0]).max() / np.abs(c).max())
            sup = max(sup, np.abs(val).max())
    print(f"F  b Blaschke of degree 2: negative frequencies of b^N (V_N g)(z(y),y): {worst:.1e};  sup norm {sup:.2f} (claim <= 3)")


def G_():
    n = 256
    x = TAU * np.arange(n) / n
    e = np.exp(1j * x)
    k = freqs(n)
    z = .8 * e * (e - .4) / (1 - .4 * e)
    V = np.exp(np.cos(x) + .5 * np.sin(3 * x))
    Phi0 = np.exp(G_of(np.log(V * (1 - np.abs(z) ** 2)) / 2))
    p = e[:, None] - z[None, :]
    Phi = Phi0[None, :] / p
    assert np.allclose(np.abs(Phi) ** 2, V[None, :] * (1 - np.abs(z) ** 2)[None, :] / np.abs(p) ** 2)
    neg = (k[:, None] <= 0) & (k[None, :] <= 0)
    K = lambda h: np.fft.ifft2(np.fft.fft2(h) * neg)
    F = rng.normal(size=(n, n)) * np.abs(Phi) ** 2
    G = F - Phi * K(F / Phi)
    e1 = e2 = 0
    for _ in range(10):
        c = np.zeros((n, n), complex)
        c[:10, :10] = rng.normal(size=(10, 10)) + 1j * rng.normal(size=(10, 10))
        r = np.fft.ifft2(c) * n * n
        e1 = max(e1, abs(np.mean(G * p * r)) / np.mean(np.abs(G * p * r)))
        gz = sum(z ** a * (c[a, :10] @ np.array([e ** l for l in range(10)])) for a in range(10))
        e2 = max(e2, abs(np.mean(G * r) - np.mean(G.mean(axis=0) * gz)) / np.mean(np.abs(G * r)))
    print(f"G  Theorem 5: iint G p r = 0 up to {e1:.1e};  iint G g = int gamma(y) g(z(y),y) dy up to {e2:.1e}")


def H():
    row1, row2, row3 = [], [], []
    n = 1 << 18
    s = TAU * (np.arange(n) + .5) / n
    for m in (2, 4, 6, 8, 10):
        d = 2.0 ** -m
        r = 1 - d
        row1.append(np.abs(1 / (1 - r * np.exp(1j * s))).mean())
        row2.append(np.abs(1 / (1 - r * np.exp(1j * s)) - 1 / (1 - r * r * np.exp(1j * s))).mean())
        r0 = 1 - 2.0 ** -2           # operator at the fixed scale 1/4, functional on the scale d
        row3.append(np.abs(1 / (1 - r * np.exp(1j * s)) - 1 / (1 - r0 * r * np.exp(1j * s))).mean())
    f = lambda v: " ".join(f"{t:.2f}" for t in v)
    print(f"H  delta = 2^-2,-4,..,-10:  R_-: {f(row1)};  (1-P_delta)R_-: {f(row2)};  (1-P_1/4)R_- on the functional of scale delta: {f(row3)}")


for t in (A, B, C, D, E, F_, G_, H):
    t()
