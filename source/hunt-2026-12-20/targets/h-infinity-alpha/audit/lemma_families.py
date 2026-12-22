"""Independent stress test of the Lemma in CONSTRUCTOR.md (audit of P022).

Lemma: n >= 2, I an arc with m(I) = 1/n, h in H^infty, Re h >= 0 a.e. Then
    (log n - log(1+pi)) * int_I Re h dm <= (pi/2 + log 2) * int |h| dm.

For each family below h is given in closed form (no FFT, no discrete Hilbert
transform).  All integrals are composite Gauss-Legendre sums on a partition
which is graded geometrically towards the end points of I and towards the
angles where h is nearly singular.

Reported quantity:  R = LHS / RHS.  A value R > 1 would refute the lemma.
Also reported:      Q = (int |h|) / (int_I Re h),  whose infimum over all
admissible h is the exact constant lambda*(n) computed in convex_problem.py.
"""
import numpy as np

rng = np.random.default_rng(20261222)
LOG1PI = np.log(1 + np.pi)
C0 = np.pi / 2 + np.log(2)
GX, GW = np.polynomial.legendre.leggauss(16)


def nodes(sing, breaks=(), jmax=44, base=128):
    """Quadrature nodes/weights for dm on [-pi, pi), graded at angles `sing`."""
    pts = {-np.pi, np.pi}
    pts.update(np.linspace(-np.pi, np.pi, base + 1))
    for s in list(sing) + list(breaks):
        s = (s + np.pi) % (2 * np.pi) - np.pi
        for j in range(jmax):
            for sg in (-1, 1):
                t = s + sg * np.pi * 2.0 ** (-j)
                pts.add((t + np.pi) % (2 * np.pi) - np.pi)
        pts.add(s)
    p = np.array(sorted(pts))
    p = p[np.concatenate([[True], np.diff(p) > 1e-15])]
    a, b = p[:-1], p[1:]
    mid, half = (a + b) / 2, (b - a) / 2
    th = (mid[:, None] + half[:, None] * GX[None, :]).ravel()
    w = (half[:, None] * GW[None, :]).ravel() / (2 * np.pi)
    return th, w


def in_arc(th, centre, n):
    d = (th - centre + np.pi) % (2 * np.pi) - np.pi
    return np.abs(d) <= np.pi / n


def evaluate(h, n, centre, sing=()):
    """Return (R, Q, min Re h, int|h|) for the arc of measure 1/n about `centre`."""
    ends = [centre - np.pi / n, centre + np.pi / n]
    th, w = nodes(sing, breaks=ends)
    val = h(np.exp(1j * th))
    mask = in_arc(th, centre, n)
    U = np.sum(w[mask] * val.real[mask])
    T = np.sum(w * np.abs(val))
    R = (np.log(n) - LOG1PI) * U / (C0 * T)
    return R, (T / U if U > 0 else np.inf), val.real.min(), T


# ---------------------------------------------------------------- families
def fam_cauchy(n):
    a = rng.uniform(-3, 3) * np.pi / n
    eps = np.exp(rng.uniform(np.log(1e-4 / n), 0))
    rho = 1 - eps * 0.999
    f = lambda z: 1 / (1 - rho * np.exp(-1j * a) * z)
    return f, [a], f"1/(1-rho z), 1-rho={1-rho:.2e}"


def fam_herglotz(n):
    a = rng.uniform(-3, 3) * np.pi / n
    rho = 1 - np.exp(rng.uniform(np.log(1e-4 / n), 0)) * 0.999
    g = rng.normal() * rng.choice([0, 0.1, 1, n])
    f = lambda z: (1 + rho * np.exp(-1j * a) * z) / (1 - rho * np.exp(-1j * a) * z) + 1j * g
    return f, [a], f"Poisson kernel + i*{g:.2g}, 1-rho={1-rho:.2e}"


def fam_sector(n):
    a = rng.uniform(-3, 3) * np.pi / n
    rho = 1 - np.exp(rng.uniform(np.log(1e-4 / n), 0)) * 0.999
    beta = rng.uniform(0, 1)
    gam = rng.uniform(-1, 1) * (1 - beta) * np.pi / 2
    f = lambda z: np.exp(1j * gam) * ((1 + rho * np.exp(-1j * a) * z) / (1 - rho * np.exp(-1j * a) * z)) ** beta
    return f, [a, a + np.pi], f"sector beta={beta:.3f} gamma={gam:.3f} 1-rho={1-rho:.2e}"


def fam_strip(n):
    a = rng.uniform(-3, 3) * np.pi / n
    rho = 1 - np.exp(rng.uniform(np.log(1e-4 / n), 0)) * 0.999
    s = rng.choice([-1, 1])
    f = lambda z: 1 + s * (2j / np.pi) * np.log((1 + rho * np.exp(-1j * a) * z) / (1 - rho * np.exp(-1j * a) * z))
    return f, [a, a + np.pi], f"strip s={s} 1-rho={1-rho:.2e}"


def arc_G(z, centre, half):
    """Analytic completion of the indicator of the arc |t-centre|<half."""
    a, b = np.exp(1j * (centre - half)), np.exp(1j * (centre + half))
    # Im log((1 - z conj b)/(1 - z conj a)) is constant on each of the two arcs and jumps
    # by pi at a and b, so Re G takes two values differing by 1; G(0) = half/pi fixes them.
    L = np.log(1 - z * np.conj(b)) - np.log(1 - z * np.conj(a))
    return L / (1j * np.pi) + half / np.pi


def fam_outer_step(n):
    """1 - psi, psi outer with |psi| = eps on an arc, 1 elsewhere (Bourgain's Lemma 5)."""
    half = np.pi / n * np.exp(rng.uniform(-3, 1.5))
    a = rng.uniform(-1, 1) * np.pi / n
    eps = np.exp(-np.exp(rng.uniform(-3, 2.5)))
    f = lambda z: 1 - np.exp(np.log(eps) * arc_G(z * (1 - 1e-13), a, half))
    return f, [a - half, a + half], f"1-outer(step) eps={eps:.2e} half*n/pi={half*n/np.pi:.2f}"


def fam_blaschke(n):
    k = rng.integers(1, 6)
    zs = (1 - np.exp(rng.uniform(np.log(1e-3 / n), 0, k)) * 0.999) * np.exp(1j * rng.uniform(-4, 4, k) * np.pi / n)
    uni = np.exp(1j * rng.uniform(-np.pi, np.pi)) if rng.random() < 0.5 else 1.0

    def f(z):
        B = uni * np.ones_like(z)
        for w in zs:
            B = B * (w - z) / (1 - np.conj(w) * z)
        return 1 - B
    return f, list(np.angle(zs)), f"1-Blaschke deg {k}"


def fam_singular_inner(n):
    s = np.exp(rng.uniform(np.log(1e-3 / n), 1))
    rho = 1 - 1e-9
    a = rng.uniform(-2, 2) * np.pi / n
    f = lambda z: 1 - np.exp(-s * (1 + rho * np.exp(-1j * a) * z) / (1 - rho * np.exp(-1j * a) * z))
    return f, [a], f"1-singular inner s={s:.2e}"


def fam_exp_poly(n):
    K = int(rng.integers(1, min(6 * n, 400)))
    k = np.arange(1, K + 1)
    c = (rng.normal(size=K) + 1j * rng.normal(size=K)) * k ** (-rng.uniform(0.3, 1.5))
    grid = np.exp(2j * np.pi * np.arange(16 * K + 64) / (16 * K + 64))
    poly = lambda z: np.polynomial.polynomial.polyval(z, np.concatenate([[0], c]))
    M = np.abs(poly(grid).imag).max() * 1.02
    sc = rng.uniform(0.05, 1) * (np.pi / 2) / M
    f = lambda z: np.exp(sc * poly(z))
    return f, [], f"exp(random poly deg {K}), |Im|<=pi/2"


def fam_riesz(n):
    """Re h = |p|^2 for a random polynomial p, h its analytic completion."""
    K = int(rng.integers(1, min(6 * n, 300)))
    p = rng.normal(size=K + 1) + 1j * rng.normal(size=K + 1)
    if rng.random() < 0.5:
        p = np.abs(p.real)       # nonnegative coefficients: peaked at z = 1
    ac = np.correlate(p, p, "full")[K:]     # c_k = sum p_{j+k} conj p_j
    c = np.concatenate([[ac[0]], 2 * ac[1:]])
    g = rng.choice([0, rng.normal() * abs(c[0])])
    f = lambda z: np.polynomial.polynomial.polyval(z, c) + 1j * g
    return f, [], f"Re h=|random poly deg {K}|^2"


def fam_mix(n):
    J = int(rng.integers(2, 9))
    al = rng.uniform(-6, 6, J) * np.pi / n
    rh = 1 - np.exp(rng.uniform(np.log(1e-3 / n), 0, J)) * 0.999
    wt = rng.exponential(size=J) * np.exp(rng.uniform(-4, 4, J))

    def f(z):
        s = 0
        for a, r, w in zip(al, rh, wt):
            s = s + w / (1 - r * np.exp(-1j * a) * z)
        return s
    return f, list(al), f"mixture of {J} Cauchy kernels"


def fam_lemma_extremal(n):
    """h = (1 - r z)^(-b), 0 < b < 1, with the singularity at the scale 1/n used in the proof."""
    b = rng.uniform(0.2, 1)
    r = 1 - rng.uniform(0.05, 5) / n
    r = max(r, 0.01)
    f = lambda z: (1 - r * z) ** (-b)
    return f, [0.0], f"(1-rz)^(-{b:.2f}), n(1-r)={n*(1-r):.2f}"


FAMS = [fam_cauchy, fam_herglotz, fam_sector, fam_strip, fam_outer_step, fam_blaschke,
        fam_singular_inner, fam_exp_poly, fam_riesz, fam_mix, fam_lemma_extremal]


def main():
    # sanity check of the arc completion: Re G = 1 on the arc, 0 off it
    th = np.array([0.0, 0.05, 0.2, 1.0, -2.0, 3.0])
    G = arc_G(np.exp(1j * th) * (1 - 1e-13), 0.0, 0.1)
    print("check of arc_G (expect 1 1 0 0 0 0):", np.round(G.real, 6))
    # sanity check of quadrature: int |1/(1-rho z)|^2 dm = 1/(1-rho^2)
    thq, wq = nodes([0.0])
    for rho in (0.9, 1 - 1e-6):
        print("check of quadrature, relative error:", abs(np.sum(wq / np.abs(1 - rho * np.exp(1j * thq)) ** 2) * (1 - rho ** 2) - 1))
    worst_all = -1
    print(f"{'n':>7} {'family':<22} {'trials':>6} {'max R':>8} {'min Q':>9} {'bound on Q':>10}  worst example")
    for n in (2, 3, 5, 8, 16, 64, 256, 1024, 16384, 2 ** 20):
        low = (np.log(n) - LOG1PI) / C0
        for fam in FAMS:
            best = (-np.inf, np.inf, "")
            trials = 150 if n <= 1024 else 60
            for _ in range(trials):
                h, sing, name = fam(n)
                for centre in (0.0, rng.uniform(-3, 3) * np.pi / n, rng.uniform(-np.pi, np.pi)):
                    R, Q, mn, T = evaluate(h, n, centre, sing)
                    assert mn > -1e-8 * max(1, T), (name, mn)
                    if Q < best[1]:
                        best = (R, Q, name)
                    worst_all = max(worst_all, R)
            print(f"{n:>7} {fam.__name__:<22} {trials*3:>6} {best[0]:>8.4f} {best[1]:>9.4f} {low:>10.4f}  {best[2]}")
    print("largest R over all tests:", worst_all, "(a counterexample needs R > 1)")


if __name__ == "__main__":
    main()
