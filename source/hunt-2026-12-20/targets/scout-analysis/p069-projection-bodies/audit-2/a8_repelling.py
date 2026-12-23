# AUDIT-2, section "Final paper" (AI-generated referee code).
# Independent test of Section 5 of papers/p069-iterated-projection-bodies.tex (Lemma 15, Proposition 14), many n.
#
# Part 1: Lemma 15, inequality (5.5), and the pointwise inequality (5.6), by quadrature.
# Part 2: Proposition 14, q(Pi K) >= psi(q(K)), for bodies of revolution in R^n, n = m+1.
#   Pi K is computed from the definition h_{PiK}(u) = 1/2 int |<u,nu>| dS_K(nu): K is a polygon profile, S_K = rings,
#   mean of |1 + x <omega,e>| over the sphere S^{m-1} from the Beta law of <omega,e>^2 (checked against direct quadrature).
#   Pi K itself is replaced by the outer polygon given by tangent lines of slope s_j; no formula (5.8)-(5.12) of the paper is used.
#   q(.) is evaluated from its definition (5.1) on the rings of the polygon.
# Part 3: the same with the direct geometry of revbody.py for n = 3, 4.
# Part 4: the family "flat cones on a cylinder", where I expect equality in Proposition 14 for every n.
# Part 5: orbits that start near the cylinder.
import numpy as np, time, sys
from scipy.special import betainc, gammaln
from math import pi, exp, sqrt, log
import revbody as rb
rng = np.random.default_rng(20261222)
t00 = time.time()

def EU(m):      # E|<omega,e>|, omega uniform on S^{m-1}
    return exp(gammaln(m / 2) - gammaln((m + 1) / 2)) / sqrt(pi)
def dlt(m): return sqrt(EU(m) / m)
def psi(m, x): return -dlt(m) * np.expm1(m * np.log1p(-np.minimum(x, 1 - 1e-300)))

# ---------------------------------------------------------------- Part 1
def lemma(u, N=600):
    """left and right side of (5.5)"""
    u = np.asarray(u, float); m = len(u); mx = u.max()
    if mx >= 1: return 0.0, 0.0
    x, wt = np.polynomial.legendre.leggauss(N)
    # composite rule in x, s = mx + (1-mx) x^2 removes the square root at s = mx
    tot = 0.0
    for lo, hi in ((0, .05), (.05, .2), (.2, 1)):
        X = lo + (hi - lo) * (x + 1) / 2; W = wt * (hi - lo) / 2
        s = mx + (1 - mx) * X * X
        with np.errstate(divide='ignore'):
            f = np.exp((m - 1) / 2 * np.sum(np.log1p(-np.minimum((u[:, None] / s) ** 2, 1.0)), axis=0))
        tot += np.sum(W * f * 2 * X * (1 - mx))
    return tot, float(np.prod(1 - u))

def Em(x):      # E_m(x) = P(at most one event); stable for x in [0,1)
    x = np.asarray(x, float)
    pr = np.prod(1 - x); return pr * (1 + np.sum(x / (1 - x)))

def part1():
    print("Part 1. (5.5): smallest right/left and smallest right-left; (5.6): smallest right/left; random u of several types")
    for m in (2, 3, 4, 5, 6, 8, 11, 16, 25, 50, 100, 300, 1000):
        best = np.inf; bestd = np.inf; worst = None; bp = np.inf; cnt = 0
        for k in range(1200 if m <= 25 else 400):
            typ = k % 8
            if typ == 0: u = rng.random(m)
            elif typ == 1: u = np.full(m, rng.random() ** 2)
            elif typ == 2: u = rng.random(m) ** rng.uniform(1, 12)
            elif typ == 3: u = np.zeros(m); u[: rng.integers(1, m + 1)] = rng.random()
            elif typ == 4: u = rng.random(m) / m
            elif typ == 5: u = np.full(m, 10 ** rng.uniform(-6, 0)); u[0] = rng.random()
            elif typ == 6: u = 1 - 10 ** rng.uniform(-6, 0, m)
            else: u = 10 ** rng.uniform(-6, 0, m)
            u = np.minimum(u, 1 - 1e-9)
            L, R = lemma(u)
            if L > 1e-250 and R > 0:
                cnt += 1
                if R / L < best: best = R / L; worst = (typ, u.max(), u.min())
                bestd = min(bestd, R - L)
            x = u
            lp = (m - 1) / 2 * np.sum(np.log1p(-x * x)); e = Em(x)
            if e > 1e-280: bp = min(bp, exp(min(700, np.log(e) - lp)))
        print(f"  m={m:5d}: (5.5) min right/left = {best:.9f}, min right-left = {bestd:+.2e} ({cnt} vectors; worst type {worst[0]}, max u {worst[1]:.3g}, min u {worst[2]:.3g});"
              f"  (5.6) min right/left = {bp:.12f}")
        sys.stdout.flush()

# ---------------------------------------------------------------- Part 2: general n, from the definition
def g(m, x):
    """E |1 + x <omega,e>| = E max(1, x U), U^2 ~ Beta(1/2, (m-1)/2)"""
    x = np.asarray(x, float); out = np.ones_like(x); I = x > 1
    y = 1 - 1 / x[I] ** 2
    a = (m - 1) / 2
    out[I] = 1 - betainc(a, .5, y) + x[I] * EU(m) * betainc(a, 1.0, y)
    return out
def g_quad(m, x, N=200000):
    ph = (np.arange(N) + .5) * pi / N
    w = np.exp((m - 2) * np.log(np.sin(ph))); w /= w.sum()
    return float(np.sum(w * np.abs(1 + x * np.cos(ph))))

class Body:
    """body of revolution with base radius 1: slopes p_i (nondecreasing) on rings with v = r^m in (v_{i-1}, v_i), a_i = v_i - v_{i-1}, belt b."""
    def __init__(s, m, a, p, b): s.m, s.a, s.p, s.b = m, np.asarray(a, float), np.asarray(p, float), float(b)
    def w(s): return s.b + np.sum(s.a * s.p) / s.m
    def q(s):
        # definition (5.1); unit of (n-1)-volume: kappa_m. Rings: nu ~ (p omega, +-1), mass a_i each; belt: nu = (omega, 0), mass 2 b m.
        al = 2 * np.sum(s.a * s.p) + 2 * s.b * s.m; be = 2 * np.sum(s.a)
        return 2 * np.sum(s.a * np.minimum(s.p / al, dlt(s.m) / be))
    def Pi(s, J=4000, slopes=None):
        """outer polygon of Pi K, rescaled to base radius 1"""
        m = s.m; P = s.p[s.p > 0]
        if slopes is None:
            lo, hi = 1 / P.max(), 3e2 * sqrt(m) / P.min()
            slopes = np.exp(np.linspace(log(lo) - 1e-9, log(hi), J))
        h = np.zeros_like(slopes)
        for i0 in range(0, len(s.p), 400):
            pp = s.p[i0:i0 + 400]; h += g(m, np.outer(slopes, pp)) @ s.a[i0:i0 + 400]
        gam = m * EU(m)                                  # gamma / kappa_m
        h += gam * s.b * slopes
        A = gam * s.w()                                  # base radius of Pi K = lim h(s)/s
        r = np.concatenate([[max(0.0, (h[0] - 1.0) / slopes[0])], np.diff(h) / np.diff(slopes), [A]])   # vertices of the outer polygon (half-height 1 = kappa_m)
        r = np.minimum(np.maximum.accumulate(r), A) / A
        v = np.exp(m * np.log(np.maximum(r, 1e-300)))
        a = np.concatenate([[v[0]], np.diff(v)]); p = np.concatenate([[0.0], slopes * A])
        bb = max(0.0, h[-1] - slopes[-1] * A)
        return Body(m, a, p, bb)
    def norm(s):
        """half-height 1"""
        r = np.cumsum(s.a) ** (1 / s.m); r0 = np.concatenate([[0], r[:-1]])
        H = s.b + np.sum(s.p * (r - r0)); return Body(s.m, s.a, s.p / H, s.b / H)

def rand_body(m, k):
    N = int(rng.integers(1, 9)); typ = k % 7
    v = np.sort(rng.random(N - 1)) if typ != 3 else np.sort(rng.random(N - 1)) ** (1.0 / m)
    v = np.concatenate([[0], v, [1]]); a = np.diff(v)
    if typ in (0, 3): p = np.sort(rng.random(N))
    elif typ == 1: p = np.sort(10 ** rng.uniform(-6, 6, N))
    elif typ == 2: p = np.sort(10 ** rng.uniform(-2, 2, N)); p[: rng.integers(0, N)] = 0
    elif typ == 4: p = np.sort(10 ** rng.uniform(-3, 0, N))
    elif typ == 5: p = np.sort(rng.exponential(1, N)); p[0] = 0
    else: p = np.full(N, 1.0)
    if p.max() == 0: p[-1] = 1
    b = 0.0 if rng.random() < .35 else 10 ** rng.uniform(-3, 3) * np.sum(a * p) / m
    return Body(m, a, p, b)

def part2():
    print("\nPart 2. E|1+x<omega,e>|: Beta law against direct quadrature:",
          max(abs(g(m, np.array([x]))[0] / g_quad(m, x) - 1) for m in (2, 3, 5, 20, 100) for x in (.5, 1.2, 3., 40.)))
    print("  smallest q(Pi K)/psi(q(K)) over random polygons; delta, m delta; largest q seen (I expect q <= delta)")
    for m, cnt in ((2, 1500), (3, 1500), (4, 1000), (5, 1000), (7, 700), (9, 700), (14, 500), (19, 500), (29, 400), (49, 400), (99, 300), (299, 200), (999, 120)):
        best = np.inf; mq = 0; wb = None
        for k in range(cnt):
            K = rand_body(m, k); q = K.q(); L = K.Pi(J=2500); r = L.q() / psi(m, q); mq = max(mq, q, L.q())
            if r < best: best = r; wb = (k % 7, q, L.q())
        print(f"  n={m+1:5d}: min ratio = {best:.7f}  (type {wb[0]}, q(K)={wb[1]:.4g}, q(PiK)={wb[2]:.4g});  delta={dlt(m):.5f}, m*delta={m*dlt(m):.5f}, max q={mq:.5f}   [{time.time()-t00:.0f}s]")
        sys.stdout.flush()

# ---------------------------------------------------------------- Part 3: direct geometry n = 3, 4
def q_rev(K):
    beta, mass = K.edges(); m = K.m; sb, cb = np.sin(beta), np.abs(np.cos(beta))
    al, be = 2 * np.sum(mass * sb), 2 * np.sum(mass * cb)
    return 2 * np.sum(mass * np.minimum(sb / al, dlt(m) * cb / be))
def part3():
    print("\nPart 3. Direct geometry (revbody.py), n = 3, 4: q(Pi K)/psi(q(K)), and difference to Part 2 for the same body")
    for n, NG in ((3, 4000), (3, 32000), (4, 4000), (4, 32000)):
        G = rb.grid(NG, 1e-6, 1e6); rng = np.random.default_rng(7); globals()["rng"] = rng
        best = np.inf; md = 0; inv = 0
        for k in range(200 if NG < 9999 else 60):
            K = rand_body(n - 1, k); K = K.norm()
            r = np.cumsum(K.a) ** (1 / K.m); r0 = np.concatenate([[0], r[:-1]]); f = np.concatenate([[1.0], 1.0 - np.cumsum(K.p * (r - r0))])
            f = np.maximum(f, 0); f[-1] = K.b
            rr = np.concatenate([[0], r]); rr[-1] = 1.0
            zz = f
            if K.b > 0: rr = np.append(rr, 1.0); zz = np.append(zz, 0.0)
            else: zz[-1] = 0.0
            R = rb.Rev(rr, zz, n); qK = q_rev(R); qL = q_rev(R.Pi(G)); best = min(best, qL / psi(n - 1, qK))
            md = max(md, abs(qK - K.q()), abs(qL - K.Pi(J=4000).q()))
            s, t = 10 ** rng.uniform(-1, 1, 2); inv = max(inv, abs(q_rev(rb.Rev(R.r * s, R.z * t, n)) - qK))
        B = rb.ball(n); C = rb.cylinder(n); D = rb.double_cone(n)
        print(f"  n={n}, {NG} normals, {200 if NG < 9999 else 60} bodies: min ratio {best:.6f}; largest difference of q to Part 2: {md:.1e}; q(Delta K)-q(K) at most {inv:.1e};"
              f" q(ball)={q_rev(B):.5f}, psi(q(ball))={psi(n-1,q_rev(B)):.5f}, q(cylinder)={q_rev(C):.1e}, q(double cone)={q_rev(D):.5f}, delta={dlt(n-1):.5f}")

# ---------------------------------------------------------------- Part 4: equality family
def part4():
    print("\nPart 4. Flat cones on a cylinder: slope p on the whole base, belt b. For p/w <= m delta I expect q(Pi K) = psi(q(K)).")
    for m in (2, 3, 4, 9, 29, 99, 999):
        out = []
        for fr in (1e-3, .1, .5, .99, 1.0, 1.05, 1.5):         # p/w = fr * m * delta ; w = b + p/m = 1
            p = fr * m * dlt(m); b = 1 - p / m
            if b < 0: out.append("  --  "); continue
            K = Body(m, [1.0], [p], b); out.append(f"{K.Pi(J=20000).q()/psi(m,K.q())-1:+.1e}")
        print(f"  n={m+1:4d}: ratio - 1 for p/w = (.001,.1,.5,.99,1,1.05,1.5)*m*delta: ", *out)

# ---------------------------------------------------------------- Part 5: orbits from near the cylinder
def wnorm(K):   # scale the axis so that w = 1
    w = K.w(); return Body(K.m, K.a, K.p / w, K.b / w)
def part5():
    print("\nPart 5. Orbits K_{j+1} = Pi K_j that start near the cylinder (q_0 about 1e-4), no merging of rings, slopes on a fixed log grid 1e-6..1e6 (units w = 1).")
    print("  start A = flat cones on the cylinder, start B = small chamfer at the edge; smallest q_{j+1}/psi(q_j); smallest growth factor q_{j+1}/q_j while q_{j+1} < 0.05 delta; q at the end")
    J = 1600
    for m, steps in ((2, 45), (3, 32), (4, 26), (5, 22), (9, 18), (19, 16), (49, 14)):
        x = (np.arange(400000) + .5) / 400000 * pi / 2; sr, cr = np.sin(x), np.cos(x); dx = pi / 2 / 400000
        w = np.sum(sr ** m) * dx; qB = np.sum(np.minimum(sr / cr / w, m * dlt(m)) * sr ** (m - 1) * cr) * dx
        for name in "AB":
            if name == "A": p = 1e-4 * m; K = Body(m, [1.0], [p], 1 - p / m)
            else: e = 2e-4; K = Body(m, [1 - e, e], [0.0, 1.0 * m], 1 - e)
            K = wnorm(K); qs = [K.q()]; Ps = []
            for j in range(steps):
                A = m * EU(m); K = wnorm(K.Pi(slopes=np.exp(np.linspace(log(1e-6), log(1e6), J)) / A)); qs.append(K.q())
            qs = np.array(qs); ra = qs[1:] / psi(m, qs[:-1]); gr = (qs[1:] / qs[:-1])[qs[1:] < .05 * dlt(m)]
            print(f"  n={m+1:3d} {name}: min q_(j+1)/psi(q_j) = {ra.min():.6f} (step {ra.argmin()}); min growth = {gr.min():.5f}, max {gr.max():.5f} (m*delta = {m*dlt(m):.5f}, {len(gr)} steps);"
                  f" q after {steps} steps = {qs[-1]:.5f}, q(ball) = {qB:.5f}   [{time.time()-t00:.0f}s]")
            sys.stdout.flush()

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "12345"
    if "1" in which: part1()
    if "2" in which: part2()
    if "3" in which: part3()
    if "4" in which: part4()
    if "5" in which: part5()
    print(f"total {time.time()-t00:.0f}s")
