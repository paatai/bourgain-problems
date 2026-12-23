"""Sanity checks for CONSTRUCTOR.md (P128).  NOT part of any proof.

1. Lemma 3 (selection of arcs): S <= 13 and S >= min(1/128, T/43) for random and hierarchical families.
2. Theorem 2(a): the function Phi = F*K of Section 4 for a truncated one-sided set, checked end to end:
   u(z) = Im int_0^z Phi(s)/(i s) ds is evaluated along radii inside the disc; it must take the same value at all points of E,
   and D_n u = -Re Phi must vanish on E although u is not constant.
3. Section 7, Step 1: the alternating address stays at distance >= |Q|/12 from the removed arc and from the end points.
"""
import numpy as np

rng = np.random.default_rng(1)


# ---------------------------------------------------------------- 1. Lemma 3
def rho(x, a, b):
    d = np.maximum(np.maximum(a - x, x - b), 0.0)
    return d + (b - a)


def select(a, b):
    order = np.argsort(-(b - a), kind="stable")
    a, b = a[order], b[order]
    L = b - a
    c = (a + b) / 2
    sel = np.zeros(len(a), bool)
    for i in range(len(a)):
        idx = np.nonzero(sel[:i])[0]
        s = np.sum(L[idx] ** 2 / rho(c[i], a[idx], b[idx]) ** 2) if len(idx) else 0.0
        sel[i] = s <= 1.0
    return a, b, sel


def check_family(a, b, xs):
    a, b, sel = select(a, b)
    L = b - a
    worstS, worstratio = 0.0, np.inf
    for x in xs:
        t = L ** 2 / rho(x, a, b) ** 2
        S, T = t[sel].sum(), t.sum()
        worstS = max(worstS, S)
        worstratio = min(worstratio, S / min(1 / 128, T / 43))
    return worstS, worstratio, sel.mean()


def whitney(gaps, nmax=8):
    A, B = [], []
    for s, t in gaps:
        L = t - s
        A.append(s + L / 4), B.append(s + 3 * L / 4)
        for n in range(1, nmax):
            A.append(s + L * 2.0 ** (-n - 2)), B.append(s + L * 2.0 ** (-n - 1))
            A.append(t - L * 2.0 ** (-n - 1)), B.append(t - L * 2.0 ** (-n - 2))
    return np.array(A), np.array(B)


def cantor_gaps(eps, L0=2.0):
    I, G = [(0.0, L0)], []
    for e in eps:
        J = []
        for s, t in I:
            m, h = (s + t) / 2, e * (t - s) / 2
            G.append((m - h, m + h))
            J += [(s, m - h), (m + h, t)]
        I = J
    return G, I


def part1():
    out = []
    for trial in range(30):
        n = rng.integers(20, 400)
        L = rng.pareto(rng.uniform(0.3, 2.0), n) + 1e-4
        g = rng.pareto(rng.uniform(0.3, 2.0), n) + 1e-6
        pos = np.cumsum(L + g)
        sc = 3.0 / pos[-1]
        a, b = (pos - L) * sc, pos * sc
        xs = np.concatenate([rng.uniform(0, 3, 300), a - 1e-9, b + 1e-9])
        out.append(check_family(a, b, xs))
    for eps in ([0.3] * 6, [0.05] * 7, [0.5, 0.01, 0.01, 0.5, 0.01, 0.01, 0.5]):
        G, I = cantor_gaps(eps)
        a, b = whitney(G)
        xs = np.array([s for s, t in I] + [t for s, t in I])
        out.append(check_family(a, b, xs))
    out = np.array(out)
    print("1. Lemma 3: max S = %.3f (bound 13); min S/min(1/128,T/43) = %.2f (must be >= 1)" % (out[:, 0].max(), out[:, 1].min()))
    assert out[:, 0].max() <= 13 and out[:, 1].min() >= 1


# ---------------------------------------------------------------- 2. Theorem 2(a)
def part2():
    ystar = 1.5                                   # Y = [-1.5, 0]
    bstar = np.array([1.2, 0.3, 0.075])           # truncated E_*
    pts = []
    for k, b in enumerate(bstar):
        lo = bstar[k + 1] if k + 1 < len(bstar) else 0.0
        hi = bstar[k - 1] if k else 2.0
        for d, sg in ((hi - b, 1), (b - lo, -1)):
            s = 0.5 * d
            for j in range(12):
                pts.append(b + sg * s)
                s = s - 1.6 * s * s / d * 0.5
    pts = np.array(sorted(set(np.round(pts, 12))))
    E = np.array(sorted(list(pts) + list(bstar) + [0.0]))

    e = lambda t: np.exp(1j * np.asarray(t, float))
    m0 = lambda z: (z - 1) / (z - e(-ystar))
    kap = np.conj(m0(e(0.7))) / abs(m0(e(0.7)))
    w = lambda z: np.sqrt(kap * m0(z))
    wb = np.real(w(e(bstar)))

    def F(z):
        W = w(z)
        r = W / (1 + W)
        for x in wb:
            r = r * (W - x) / (W + x)
        return r

    tt = np.linspace(0.01, 2 * np.pi - ystar - 0.01, 500)
    print("2. F real on I: max|Im F| = %.1e; F(b) = %s" % (np.abs(np.imag(F(e(tt)))).max(), np.abs(F(e(bstar)))))

    x, wt = np.polynomial.legendre.leggauss(60)
    x, wt = (x + 1) / 2, wt / 2
    psi = np.where((x > 0.25) & (x < 0.75), np.exp(-1.0 / np.maximum((x - 0.25) * (0.75 - x), 1e-300) / 16 + 1), 0.0)
    # use smooth bump on [1/4,3/4] with its own quadrature
    x4 = 0.25 + 0.5 * x
    b0 = np.exp(1 - 1 / (4 * x * (1 - x)))
    db0 = b0 * (-(2 * x - 1) / (4 * x ** 2 * (1 - x) ** 2)) / 0.5
    # check derivative sign: d/dy of exp(1-1/(4y(1-y))) = exp(..)*(1-2y)/(4 y^2 (1-y)^2)
    db0 = b0 * ((1 - 2 * x) / (4 * x ** 2 * (1 - x) ** 2)) / 0.5

    def bump_nodes(s, L):
        """nodes, weights, values of v' for v(theta)=L*bump((theta-s)/L)"""
        return s + L * x4, 0.5 * L * wt, db0

    def local(p, eta=0.03):
        gapR = E[E > p + 1e-13].min() - p if np.any(E > p + 1e-13) else 0.5
        gapL = p - E[E < p - 1e-13].max()
        th, we, val = [], [], []
        for s, L in ((p + eta * gapR, eta * gapR), (p - 2 * eta * gapL, eta * gapL)):
            a, b, c = bump_nodes(s, L)
            th.append(a), we.append(b), val.append(c)
        th, we, val = map(np.concatenate, (th, we, val))
        h = -np.real(F(e(p))) * val / np.real(F(e(th)))
        hp = np.sum(we * h / np.tan((p - th) / 2)) / (2 * np.pi)
        return th, we, h / hp

    loc = [local(p) for p in pts]
    tilde = lambda q, L: np.sum(L[1] * L[2] / np.tan((q - L[0]) / 2)) / (2 * np.pi)
    M = np.array([[tilde(q, L) for L in loc] for q in pts])
    off = np.abs(M - np.diag(np.diag(M))).sum(1).max()
    print("   %d isolated points; diagonal = 1: %s; max row sum off the diagonal = %.3f" % (len(pts), np.allclose(np.diag(M), 1), off))

    # basis for h_0: four bumps in int Y
    base = []
    for j in range(5):
        s, L = -ystar + 0.1 + 0.26 * j, 0.25
        base.append((s + L * x4, 0.5 * L * wt, b0))
    sols, conds = [], []

    def Kfun(z, h0, t):
        r = 0j
        for (th, we, h), c in list(zip(loc, t)) + [(h0, 1.0)]:
            E1 = e(th)
            r += c * np.sum(we * h * (E1 + z) / (E1 - z)) / (2 * np.pi)
        return 1j * r

    # integral of Im Phi over all of T is 2 pi Im Phi(0); the arcs not meeting Y have integral 0, so Phi(0)=0 gives the long arc for free
    for h0 in base:
        t = np.linalg.solve(M, -np.array([tilde(q, h0) for q in pts]))
        P0 = F(0j) * Kfun(0j, h0, t)
        sols.append(t), conds.append([P0.real, P0.imag])
    A = np.array(conds).T
    coef = np.linalg.svd(A)[2][-1]
    t = sum(c * s for c, s in zip(coef, sols))
    h0 = tuple(np.concatenate([b[i] * (c if i == 2 else 1) for b, c in zip(base, coef)]) for i in range(3))
    Phi = lambda z: F(z) * Kfun(z, h0, t)
    print("   Phi(0) = %.1e; sup|t| = %.3f" % (abs(Phi(0j)), np.abs(t).max()))
    vals = []
    X, WX = np.polynomial.legendre.leggauss(40)
    for q in E:
        # graded radial quadrature on [0,1]
        tot, r0 = 0.0, 0.0
        for j in range(26):
            r1 = 1 - 2.0 ** (-j - 1) if j < 25 else 1.0
            r = r0 + (r1 - r0) * (X + 1) / 2
            f = np.array([Phi(rr * e(q)) for rr in r]) / (1j * r)
            tot += np.sum(WX * f) * (r1 - r0) / 2
            r0 = r1
        vals.append(np.imag(tot))
    vals = np.array(vals)

    def u(q):
        tot, r0 = 0.0, 0.0
        for j in range(26):
            r1 = 1 - 2.0 ** (-j - 1) if j < 25 else 1.0
            r = r0 + (r1 - r0) * (X + 1) / 2
            f = np.array([Phi(rr * e(q)) for rr in r]) / (1j * r)
            tot += np.sum(WX * f) * (r1 - r0) / 2
            r0 = r1
        return np.imag(tot)

    mids = [(E[i] + E[i + 1]) / 2 for i in range(0, len(E) - 1, 9)] + [-0.4, -0.8, -1.2, 3.0]
    print("   u minus its value on E, at points outside E: " + ", ".join("%.2e" % (u(q) - vals.mean()) for q in mids))
    print("   |Phi(e^{iq}/2)|, q in E: between %.2e and %.2e" % (min(abs(Phi(0.5 * e(q))) for q in E), max(abs(Phi(0.5 * e(q))) for q in E)))
    re = np.array([np.real(Phi((1 - 1e-9) * e(q))) for q in E])
    zz = [0.5 * e(s) for s in np.linspace(0, 6, 13)] + [0.999 * e(s) for s in np.linspace(0, 6.2, 200)]
    print("   u on E: spread %.2e around %.4f;  max|Re Phi| on E = %.1e;  max|Phi| on a grid = %.3f"
          % (np.ptp(vals), vals.mean(), np.abs(re).max(), max(abs(Phi(z)) for z in zz)))


# ---------------------------------------------------------------- 3. alternating address
def part3():
    worst = 1.0
    for trial in range(2000):
        eps = rng.uniform(0, 0.125, 40) if trial % 3 else rng.choice([0.0, 0.125], 40)
        s, t = 0.0, 1.0
        Q, rem = [], []
        for i, ee in enumerate(eps):
            m, h = (s + t) / 2, ee * (t - s) / 2
            Q.append((s, t)), rem.append((m - h, m + h))
            s, t = (s, m - h) if i % 2 == 0 else (m + h, t)
        b = (s + t) / 2
        for (s, t), (g, k) in list(zip(Q, rem))[:30]:
            L = t - s
            worst = min(worst, (b - s) / L, (t - b) / L, max(g - b, b - k) / L)
    print("3. alternating address: min distance / |Q| = %.4f (claimed >= 1/12 = %.4f)" % (worst, 1 / 12))
    assert worst >= 1 / 12


part1()
part3()
part2()
