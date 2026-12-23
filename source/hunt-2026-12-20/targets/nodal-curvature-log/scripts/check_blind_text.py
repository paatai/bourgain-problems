"""Independent tests of the steps of BLIND.md that have no counterpart in our proof.

Written by the constructor (AI) while refereeing the blind reconstruction, 22 December 2026.
Nothing here is used in a proof. Names and numbers of formulas are those of BLIND.md.

 1. (4.5) for arbitrary index sets, and (4.7) for the set S(z) chosen in Proposition P
 2. the integral in Proposition P
 3. Lemmas P1 and P2
 4. Lemma D
 5. (3.2), (3.3) and the density of d(arg H) ^ d(alpha) in Section 4.8, with b != 0
 6. Lemma G and (4.16): largest omega for which their conclusions could fail
"""
import numpy as np

rng = np.random.default_rng(20261222)
log = np.log


def configurations():
    def disc(n, R=2.0):
        return R * np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))

    for n in (1, 2, 5, 20, 80, 256):
        yield f"random n={n}", disc(n, 1.4 if n < 10 else 2.0)
    for n in (16, 64, 256):
        k = int(np.sqrt(n))
        g = np.linspace(-0.4, 0.4, k)
        yield f"grid n={n}", (g[:, None] + 1j * g[None, :]).ravel()
    for n, q in ((16, 0.5), (40, 0.5), (40, 0.8), (120, 0.9)):
        yield f"nested n={n} q={q}", 1.2 * q ** np.arange(n) * np.exp(1j * np.arange(n))
    for d in (3, 4):
        pts = np.array([0j])
        for lev in range(d):
            pts = (pts[:, None] + 0.9 * 0.12**lev * np.array([1, 1j, -1, -1j])[None, :]).ravel()
        yield f"Cantor n={len(pts)}", pts
    yield "one point, multiplicity 50", np.full(50, 0.3 + 0.1j)
    yield "multiplicity 50 and 50 random", np.concatenate([np.full(50, 0.3 + 0.1j), disc(50)])
    c = disc(12, 1.2)
    yield "12 tight clusters of 10", (c[:, None] + 1e-6 * disc(10, 1.0)[None, :]).ravel()


def QS(absb, dist2, S, Sigma):
    """Q_S of Section 4.2; S is a boolean mask, dist2 = |a_i-a_j|^2."""
    m = S.sum()
    off = absb[~S]
    if m == 0:
        return (absb**2).sum() + Sigma
    b = absb[S]
    lam = off.sum()
    first = (b[:, None] ** 2 * b[None, :] ** 2 * dist2[np.ix_(S, S)]).sum() / (2 * m)
    return first + (off**2).sum() + Sigma + 2 / m * b.sum() * (lam + Sigma) + (lam + Sigma) ** 2 / m


def choose_S(r, n, Sigma):
    """The set S(z) of Proposition P; r = |z-a_j|."""
    t0 = (2.0 + n + Sigma) ** -2
    if r.min() >= t0:
        return np.zeros(n, bool), None
    k = int(np.floor(-np.log2(r.min()))) + 2
    while k >= -2:
        S = r <= 2.0**-k
        m = S.sum()
        if m >= 1 and 2.0**-k * (1 / r[~S]).sum() <= m:
            return S, k
        k -= 1
    raise AssertionError("no k: contradicts Section 4.3")


print("1./2. pointwise bounds and the integral of Proposition P")
print(f"{'configuration':32s} {'(4.5)':>9s} {'(4.7)':>9s} {'integral/(Sigma+n log(2+n))':>28s}")
for name, a in configurations():
    n = len(a)
    Sigma = 1.0
    d2 = np.abs(a[:, None] - a[None, :]) ** 2
    worst45 = worst47 = 0.0
    # sigma' <= Sigma and sigma <= Sigma: constants are enough for a pointwise test
    M = 4000 if n <= 100 else 1500
    total = np.zeros(M)
    # sampling: mixture of the uniform law on D_{3/2} and, for each j, a law with density c/|z-a_j|^2 in log-polar form
    tmin, tmax = 1e-14, 3.5
    J = rng.integers(0, n, M)
    uni = rng.random(M) < 0.2
    t = tmin * (tmax / tmin) ** rng.random(M)
    z = np.where(uni, 1.5 * np.sqrt(rng.random(M)) * np.exp(2j * np.pi * rng.random(M)),
                 a[J] + t * np.exp(2j * np.pi * rng.random(M)))
    for i in range(M):
        r = np.abs(z[i] - a)
        # Q <= C/|z-a_j| near a_j, so the discs |z-a_j| < 2 tmin contribute nothing; rounding can push a sample below
        # tmin, where the sampling density omits the near points
        if abs(z[i]) >= 1.5 or r.min() < 2 * tmin:
            continue
        absb = 1 / r
        dens = 0.2 / (np.pi * 2.25) + 0.8 / n * np.where((r > tmin) & (r < tmax), absb**2, 0).sum() / (
            2 * np.pi * log(tmax / tmin))
        S, k = choose_S(r, n, Sigma)
        Q = QS(absb, d2, S, Sigma)
        total[i] = Q / dens
        b = 1 / (z[i] - a)
        for SS in (S, rng.random(n) < rng.random(), r <= np.sort(r)[rng.integers(0, n)]):
            sg, sgp = Sigma * np.exp(2j * np.pi * rng.random(2))
            H = b.sum() + sg
            Hp = -(b**2).sum() + sgp
            m = SS.sum()
            lhs = abs(Hp + (H * H / m if m else 0))
            # cancellation: compare with the rounding level of the largest term
            tol = 1e-12 * ((absb**2).sum() + abs(H) ** 2)
            worst45 = max(worst45, (lhs - tol) / QS(absb, d2, SS, Sigma))
        if k is not None:
            m = S.sum()
            bs = absb[S]
            lam = absb[~S].sum()
            T = (bs[:, None] ** 2 * bs[None, :] ** 2 * d2[np.ix_(S, S)]).sum() / (2 * m)
            Y = lam / m * bs.sum()
            worst47 = max(worst47, Q / (T + 5 * Y + Sigma + 2 * Sigma / r.min() + 2 * Sigma**2))
    print(f"{name:32s} {worst45:9.4f} {worst47:9.4f} {total.mean() / (Sigma + n * log(2 + n)):28.2f}")

print("\n3. Lemma P1 (bound 4 n log n, four grids) and Lemma P2 (bound 13 log n)")
for name, a in configurations():
    n = len(a)
    if n < 2:
        continue
    worst1 = 0.0
    for ix in (0, 1):
        for iy in (0, 1):
            s = 0.0
            for l in range(-5, 45):
                side = 2.0**-l
                sh = (-1) ** l / 3
                key = np.stack([np.floor(a.real / side - ix * sh), np.floor(a.imag / side - iy * sh)], 1)
                _, inv = np.unique(key, axis=0, return_inverse=True)
                inv = inv.ravel()
                cnt = np.bincount(inv)
                mean = (np.bincount(inv, a.real) + 1j * np.bincount(inv, a.imag)) / cnt
                s += (np.abs(a - mean[inv]) ** 2).sum() / side**2
            worst1 = max(worst1, s / (4 * n * log(n)))
    worst2 = 0.0
    D = np.abs(a[:, None] - a[None, :])
    for i in range(n):
        s = 0.0
        for l in range(-3, 60):
            far = D[i] > 2.0**-l
            s += min(1.0, (2.0**-l / D[i][far]).sum() / (n - far.sum()))
        worst2 = max(worst2, s / (13 * log(n)))
    print(f"{name:32s} P1: {worst1:7.4f}   P2: {worst2:7.4f}   (both must be <= 1)")

print("\n4. Lemma D: max of |w| on |z|=1/2 divided by 6 (9/r)^nu max_{|z|=r} |w|")
worst = 0.0
th = 2 * np.pi * np.arange(4096) / 4096
for trial in range(4000):
    deg = rng.integers(1, 25)
    kind = trial % 3
    if kind == 0:
        c = (rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)) * rng.random() ** np.arange(deg + 1)
    elif kind == 1:
        c = np.zeros(deg + 1, complex)
        c[-1] = 1
        c += 10 ** (-6 * rng.random()) * (rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1))
    else:
        c = (rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)) * (1 + 3 * rng.random()) ** np.arange(deg + 1)
    pol = np.polynomial.polynomial.Polynomial(c)
    sg = np.sign(pol(np.exp(1j * th)).real)
    nu = int((sg != np.roll(sg, 1)).sum()) // 2
    r = 0.5 * 10 ** (-2 * rng.random())
    q = log(np.abs(pol(0.5 * np.exp(1j * th))).max()) - log(6) - nu * log(9 / r) - log(
        np.abs(pol(r * np.exp(1j * th))).max())
    worst = max(worst, np.exp(q))
print(f"largest quotient in 4000 cases: {worst:.4f} (must be <= 1)")

print("\n5. (3.2), (3.3) and the density in 4.8 for a non-harmonic u, by finite differences")
# u = phi/phi0 with phi, phi0 explicit solutions of Delta f + V f = 0, V = k^2 constant: b = grad log phi0
k = 0.3
f = lambda x, y: np.sin(k * (0.6 * x + 0.8 * y)) + 0.7 * np.cos(k * y) * 0.2 - 0.4 * np.sin(k * x)
f0 = lambda x, y: np.cos(k * (0.28 * x - 0.96 * y) * 0.5) * np.cos(k * np.sqrt(0.75) * (0.96 * x + 0.28 * y))
u = lambda x, y: f(x, y) / f0(x, y)
h = 1e-3


def dx(F, x, y):
    return (8 * (F(x + h, y) - F(x - h, y)) - (F(x + 2 * h, y) - F(x - 2 * h, y))) / (12 * h)


def dy(F, x, y):
    return (8 * (F(x, y + h) - F(x, y - h)) - (F(x, y + 2 * h) - F(x, y - 2 * h))) / (12 * h)


G = lambda x, y: dx(u, x, y) - 1j * dy(u, x, y)
e1 = e2 = 0.0
for _ in range(200):
    x, y = rng.uniform(-1, 1, 2)
    g0 = G(x, y)
    bb = dx(lambda s, t: log(f0(s, t)), x, y) + 1j * dy(lambda s, t: log(f0(s, t)), x, y)
    beta = -0.5 * (bb + np.conj(bb) * np.conj(g0) / g0)
    dbG = 0.5 * (dx(G, x, y) + 1j * dy(G, x, y))
    e1 = max(e1, abs(dbG - beta * g0) / abs(g0))
    al = lambda s, t: -np.angle(G(s, t) / g0)
    ga = dx(al, x, y) + 1j * dy(al, x, y)
    h1 = 0.5 * (dx(G, x, y) - 1j * dy(G, x, y)) / g0 - np.conj(beta)  # = H + del s - conj(beta)
    e2 = max(e2, abs(ga + 1j * np.conj(h1)))
print(f"|delbar G - beta G|/|G| <= {e1:.1e},  |grad alpha + i conj(h_1)| <= {e2:.1e}")
e3 = 0.0
for _ in range(200):
    a = rng.normal(size=4) + 1j * rng.normal(size=4)
    Hf = lambda s, t: (1 / (s + 1j * t - a)).sum()
    x, y = rng.uniform(-1, 1, 2)
    H0 = Hf(x, y)
    arg = lambda s, t: np.angle(Hf(s, t) / H0)
    h1 = H0 + 0.1 * (rng.normal() + 1j * rng.normal())
    gH = dx(arg, x, y) + 1j * dy(arg, x, y)
    ga = -1j * np.conj(h1)
    wedge = gH.real * ga.imag - gH.imag * ga.real
    Hp = -(1 / (x + 1j * y - a) ** 2).sum()
    e3 = max(e3, abs(wedge + (Hp / H0 * np.conj(h1)).imag) / (abs(Hp / H0) * abs(h1)))
print(f"density of d(arg H)^d(alpha) against -Im((H'/H) conj(h_1)): relative error {e3:.1e}")

print("\n6. Lemma G: smallest omega = r^2 Q_S(zeta) at which a conclusion fails, over random configurations")
# r(z), S(zeta) as in 4.4 and Proposition P, zeta the best of several points of B(z). A failure with omega <= 1e-9 would be an error.
fail_G = fail_16 = np.inf
good = seen = 0
for trial in range(6000):
    n = int(rng.integers(1, 30))
    kind = trial % 4
    if kind == 0:
        a = 2 * np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    elif kind == 1:
        a = np.full(n, 0.2 + 0.1j) + 10 ** (-9 * rng.random()) * (rng.normal(size=n) + 1j * rng.normal(size=n))
    elif kind == 2:
        a = np.concatenate([np.full(n, 0.1j), [1.9]])
    else:
        a = 1.2 * (0.1 + 0.8 * rng.random()) ** np.arange(n) * np.exp(1j * np.arange(n))
    n = len(a)
    Sigma = 1.0
    sg = lambda w: Sigma * 0.5 * np.exp(0.3 * w) / np.e
    Hf = lambda w: (1 / (np.atleast_1d(w)[:, None] - a[None, :])).sum(1) + sg(np.atleast_1d(w))
    z = a[rng.integers(0, n)] + 10 ** (-7 * rng.random()) * np.exp(2j * np.pi * rng.random())
    if abs(z) >= 1.25:
        continue
    rho = np.abs(z - a).min()
    circ = np.exp(2j * np.pi * np.arange(256) / 256)
    lo, hi = 0.0, min(1 / 250, rho / 20)
    if hi == 1 / 250 and hi * np.abs(Hf(z + 20 * hi * circ)).max() <= 1:
        continue  # r = 1/250: bad by definition
    for _ in range(60):
        mid = (lo + hi) / 2
        # maximum principle: the maximum of |H| over the disc is on the circle
        if mid * np.abs(Hf(z + 20 * mid * circ)).max() <= 1:
            lo = mid
        else:
            hi = mid
    r = lo
    if r == 0:
        continue
    seen += 1
    d2 = np.abs(a[:, None] - a[None, :]) ** 2
    om = np.inf
    for ze in z + r / 5 * np.sqrt(rng.random(4)) * np.exp(2j * np.pi * rng.random(4)):
        rr = np.abs(ze - a)
        S, _ = choose_S(rr, n, Sigma)
        om = min(om, r * r * QS(1 / rr, d2, S, Sigma))
    good += om <= 1e-9
    w = z + 5 * r * np.sqrt(rng.random(64)) * np.exp(2j * np.pi * rng.random(64))
    Hw = Hf(w)
    if np.abs(Hw).min() < 1 / (1000 * r):
        fail_G = min(fail_G, om)
    Hp = -(1 / (w[:, None] - a[None, :]) ** 2).sum(1) + 0.3 * sg(w)
    if (np.abs(Hp / Hw) > 1.1 / r).any():
        fail_16 = min(fail_16, om)
print(f"{seen} discs, {good} of them good (omega <= 1e-9)")
print(f"least omega with |H| < 1/(1000 r) somewhere: {fail_G:.3g};  with |H'/H| > 1.1/r somewhere: {fail_16:.3g}")
