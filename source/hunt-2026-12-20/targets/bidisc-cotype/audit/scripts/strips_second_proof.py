"""Checks for audit/STRIPS-SECOND-PROOF.md (sanity checks, not proofs). b = Blaschke product of degree 2, b(0)=0.

(S2) for Z in script-Z the slices (R Z)(x,.) have only y-frequencies >= 1
(S3) R h represents f - f o T   (T = 0 if sigma = conj b)
(P3) int w_x(y) dy = 1,  d/3 <= |p| <= d
(S6) sup over (t,y) of (1-q) int kappa_{t,y}(x) dx, kappa = d(t,y)/(d(x,y)(delta+|x-t|)) (delta/d(x,y))^s, s=(1-q)/(2q)
(S6') (1-q) int S / M for point masses, for q -> 1 and delta -> 0
"""
import numpy as np

rng = np.random.default_rng(7)
TAU = 2 * np.pi


def freqs(n):
    return np.fft.fftfreq(n, 1 / n).round().astype(int)


def blaschke(e, al=.35 + .3j):
    return e * (e - al) / (1 - np.conj(al) * e)


def outer_half(n, deg=6):
    x = TAU * np.arange(n) / n
    a = (rng.normal(size=deg) + 1j * rng.normal(size=deg)) / np.sqrt(deg)
    return lambda zeta: np.exp(sum(a[m] * zeta ** m for m in range(deg)))


def Rminus(h, k):
    return np.fft.ifft(np.fft.fft(h, axis=0) * (k <= 0)[:, None], axis=0)


def pfun(e, b, r, sgn):
    return e[:, None] - r * b[None, :] if sgn == 1 else 1 - r * e[:, None] * b[None, :]


n = 1024
k = freqs(n)
e = np.exp(1j * TAU * np.arange(n) / n)
b = blaschke(e)
for sgn in (1, -1):
    r2 = r3 = m1 = 0
    lo, hi = 9, 0
    for d in (1, .5, .3):          # smaller delta only adds aliasing on this grid
        r = 1 - d
        P = outer_half(n)
        p1 = P(e)
        p = pfun(e, b, r, sgn)
        sig = b if sgn == 1 else np.conj(b)
        dist = d + np.abs(e[:, None] - sig[None, :])
        lo, hi = min(lo, (np.abs(p) / dist).min()), max(hi, (np.abs(p) / dist).max())
        w = (1 - r * r) / np.abs(p) ** 2
        m1 = max(m1, np.abs(w.mean(axis=1) - 1).max())
        c = np.zeros((n, n), complex)
        c[np.ix_(np.arange(-25, 26), np.arange(-25, 26))] = rng.normal(size=(51, 51)) + 1j * rng.normal(size=(51, 51))
        Z = c.copy()
        Z[(k[:, None] <= 0) & (k[None, :] <= 0)] = 0
        F, Z = np.fft.ifft2(c), np.fft.ifft2(Z)
        R = lambda h: p1[:, None] / p * Rminus(p * h / p1[:, None], k)
        cz = np.fft.fft(R(Z), axis=1)
        r2 = max(r2, np.abs(cz[:, k <= 0]).max() / np.abs(cz).max())
        g = rng.normal(size=(11, 11)) + 1j * rng.normal(size=(11, 11))
        V = e[:, None] ** np.arange(11)
        gv = V @ g @ V.T
        Tg = 0
        if sgn == 1:
            z = r * b
            Tg = (1 / p1)[:, None] * (P(z) * ((z[:, None] ** np.arange(11)) @ g * V).sum(axis=1))[None, :]
        lhs, rhs = np.mean(R(F) * gv), np.mean(F * (gv - Tg))
        r3 = max(r3, abs(lhs - rhs) / abs(np.mean(np.abs(F * gv))))
    print(f"sigma={'b' if sgn == 1 else 'conj b':6s} (S2) {r2:.1e}  (S3) {r3:.1e}  (P3) |int w - 1| {m1:.1e}, |p|/d in [{lo:.3f},{hi:.3f}]")

print()
x = np.concatenate([-np.geomspace(1e-9, np.pi, 6000)[::-1], np.geomspace(1e-9, np.pi, 6000)])
for q in (.8, .95, .99, .999):
    s = (1 - q) / (2 * q)
    row = []
    for m in (2, 5, 10, 15, 20):
        d = 2.0 ** -m
        best = 0
        for D in np.concatenate([[0], np.geomspace(d / 4, np.pi, 40)]):      # |t - sigma| = D, sigma at 0
            grid = np.unique(np.concatenate([x, (D + x + np.pi) % TAU - np.pi]))   # both singular points resolved, also across +-pi
            ab = lambda v: np.abs(2 * np.sin(v / 2))
            kap = (d + ab(D)) / ((d + ab(grid)) * (d + ab(grid - D))) * (d / (d + ab(grid))) ** s
            best = max(best, np.trapezoid(kap, grid) / TAU)
        row.append(f"2^-{m}: {(1 - q) * best:.2f}")
    print(f"(S6) q={q:<5}  (1-q) sup int kappa:  " + "  ".join(row))

print()
n = 2048
k = freqs(n)
e = np.exp(1j * TAU * np.arange(n) / n)
b = blaschke(e)


def G_of(g):
    c = np.fft.fft(g) / len(g)
    kk = freqs(len(g))
    c = np.where(kk < 0, 0, np.where(kk > 0, 2 * c, c))
    return np.fft.ifft(c) * len(g)


for sgn in (1, -1):
    sig = b if sgn == 1 else np.conj(b)
    near = np.array([np.abs(e - s0).argmin() for s0 in sig])
    for name in ("on the graph", "shift 1/8", "random", "const"):
        tau = {"on the graph": near, "shift 1/8": (near + n // 8) % n, "random": rng.integers(0, n, n), "const": 0 * near}[name]
        F = np.zeros((n, n), complex)
        F[tau, np.arange(n)] = n * np.exp(1j * TAU * rng.random(n))
        u = np.abs(F).mean(axis=1)
        M = u.mean() / 2
        row = []
        for m in (2, 4, 6, 8):
            d = 2.0 ** -m
            U = M + (1 / d / (1 + np.abs(e[:, None] - e[None, :]) / d) ** 2) @ u / n
            p1 = np.exp(G_of(np.log(1 + u / U)) / 2)
            p = pfun(e, b, 1 - d, sgn)
            a = np.abs(p1[:, None] / p * Rminus(p * F / p1[:, None], k))
            w = (1 - (1 - d) ** 2) / np.abs(p) ** 2
            row.append(f"1/{2 ** m}: " + " ".join(f"{(1 - q) * ((a ** q * w ** (1 - q)).mean(axis=1) ** (1 / q)).mean() / M:.2f}" for q in (.8, .95, .99)))
        print(f"(S6') sigma={'b' if sgn == 1 else 'conj b':6s} {name:13s} " + "   ".join(row) + "   (q=.8 .95 .99)")
