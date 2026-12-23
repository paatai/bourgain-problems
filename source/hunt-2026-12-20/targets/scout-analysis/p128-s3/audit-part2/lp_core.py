"""Linear programme for the interpolation constant (audit of PART2.md; independent of the proof).

Line model: disjoint open gaps l_i = (a_i, a_i + h_i); the rest of the line is filled densely with points of E, so
Im Phi = g = v' with v supported by the gaps, and
    Re Phi(x) = F(x) = -(1/pi) p.v. int g(t)/(x-t) dt = (1/pi) int v(t)/(x-t)^2 dt  (x not in supp v).
On gap i: v = sum_p c_{ip} h_i psi_p((t-a_i)/h_i), psi_p(s) = s^2 (1-s)^2 T_p(2s-1).
For points x_1..x_n in the filled part and signs sig: maximize s with sig_k F(x_k) >= s, |F| <= 1, |g| <= 1.
Then C(sig) = 1/s, and C = max over sig. After the LP the sup norms are evaluated on a finer grid and s is corrected, so
C_upper is (up to that grid) an upper bound for the true constant with the norm max(|Re|,|Im|).
Metric (normalization of PART1): f_x(t) = dist(t,E) * 2/(x-t)^2, D(x,y) = ||f_x - f_y||_1, h(x) = ||f_x||_1.
Lower bound from |v(t)| <= dist(t,E) sup|g|: C >= 4 pi / delta, delta = min( min D(x,y), 2 min h(x) ).
"""
import numpy as np, itertools
from numpy.polynomial import polynomial as P, chebyshev as Ch, legendre as Lg
from scipy.optimize import linprog

GN, GW = Lg.leggauss(24); GN = (GN + 1) / 2; GW = GW / 2


def psi_polys(np_):
    base = P.polymul([0, 0, 1], P.polypow([1, -1], 2))
    out = []
    for p in range(np_):
        c = Ch.cheb2poly([0] * p + [1])
        # substitute 2s-1
        q = np.array([0.0])
        for k in range(len(c) - 1, -1, -1):
            q = P.polyadd(P.polymul(q, [-1, 2]), [c[k]])
        psi = P.polymul(base, q)
        s = np.linspace(0, 1, 401)
        psi = psi / np.max(np.abs(P.polyval(s, P.polyder(psi))))
        out.append(psi)
    return out


def hilb_quot(q, tau):
    """int_0^1 (q(tau)-q(s))/(tau-s) ds, polynomial in tau."""
    res = np.zeros_like(tau)
    for k in range(1, len(q)):
        s = np.zeros_like(tau)
        for j in range(k):
            s += tau ** (k - 1 - j) / (j + 1)
        res += q[k] * s
    return res


def basis_F(psis, tau):
    """values of -(1/pi) pv int psi'(s)/(tau-s) ds for all tau, shape (len(tau), len(psis))"""
    tau = np.asarray(tau, float)
    out = np.zeros((tau.size, len(psis)))
    far = np.abs(tau - 0.5) > 1.5
    if far.any():
        ker = GW[None, :] / (tau[far][:, None] - GN[None, :]) ** 2
        for p, psi in enumerate(psis):
            out[far, p] = ker @ P.polyval(GN, psi) / np.pi
    near = ~far
    if near.any():
        t = tau[near]
        with np.errstate(divide="ignore", invalid="ignore"):
            lg = np.log(np.abs(t / (t - 1)))
        for p, psi in enumerate(psis):
            q = P.polyder(psi)
            qt = P.polyval(t, q)
            term = np.where((np.abs(t) < 1e-14) | (np.abs(t - 1) < 1e-14), 0.0, qt * np.where(np.isfinite(lg), lg, 0.0))
            out[near, p] = -(term - hilb_quot(q, t)) / np.pi
    return out


def basis_g(psis, tau):
    tau = np.asarray(tau, float)
    ins = (tau > 0) & (tau < 1)
    out = np.zeros((tau.size, len(psis)))
    for p, psi in enumerate(psis):
        out[ins, p] = P.polyval(tau[ins], P.polyder(psi))
    return out


NG = 11   # sample points per gap in the LP; raise it when many functions per gap are used


def sample_points(a, h, xs, fine=False):
    """sample points for |F|<=1: in each gap, and in the filled intervals between them"""
    if fine: tg = np.linspace(0, 1, 81)
    elif NG == 11: tg = np.array([0, .04, .12, .25, .38, .5, .62, .75, .88, .96, 1.0])
    else: tg = (1 - np.cos(np.pi * np.arange(NG) / (NG - 1))) / 2
    pts = [(a[:, None] + h[:, None] * tg[None, :]).ravel(), np.asarray(xs, float)]
    order = np.argsort(a); a = a[order]; h = h[order]
    right = a + h
    for i in range(len(a) - 1):
        L = a[i + 1] - right[i]
        if L <= 1e-13:
            continue
        r = [0.5] if not fine else np.linspace(0.03, 0.97, 15)
        pts.append(right[i] + L * np.asarray(r))
        m = 2 if not fine else 10
        for k in range(m):
            d1 = h[i] * 0.25 * 3.0 ** k * (1 if not fine else 0.4)
            if d1 < L / 2: pts.append([right[i] + d1])
            d2 = h[i + 1] * 0.25 * 3.0 ** k * (1 if not fine else 0.4)
            if d2 < L / 2: pts.append([a[i + 1] - d2])
    pts.append([a[0] - .3 * h[0], right[-1] + .3 * h[-1]])
    return np.concatenate([np.atleast_1d(np.asarray(p, float)) for p in pts])


def matrices(a, h, pts, psis):
    n = len(a); m = len(psis)
    AF = np.zeros((len(pts), n * m)); AG = np.zeros((len(pts), n * m))
    for i in range(n):
        tau = (pts - a[i]) / h[i]
        AF[:, i * m:(i + 1) * m] = basis_F(psis, tau)
        AG[:, i * m:(i + 1) * m] = basis_g(psis, tau)
    return AF, AG


# ---- metric -------------------------------------------------------------------------------------------------------
def metric(a, h, xs, nq=16):
    """D(x_j,x_k) and h(x_j) by composite Gauss quadrature on the halves of the gaps, graded towards the ends"""
    q, w = Lg.leggauss(nq); q = (q + 1) / 2; w = w / 2
    cuts = np.concatenate([[0], 2.0 ** -np.arange(8, 0, -1)])     # up to the middle of the gap
    T = []; W = []
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        t = lo + (hi - lo) * q
        T += [t, 1 - t]; W += [(hi - lo) * w] * 2
    T = np.concatenate(T); W = np.concatenate(W)
    th = (a[:, None] + h[:, None] * T[None, :]).ravel()
    di = (h[:, None] * np.minimum(T, 1 - T)[None, :]).ravel()
    we = (h[:, None] * W[None, :]).ravel()
    f = np.array([di * 2 / (x - th) ** 2 for x in xs])
    H = f @ we
    n = len(xs); D = np.full((n, n), np.inf)
    for j in range(n):
        for k in range(j):
            D[j, k] = D[k, j] = np.abs(f[j] - f[k]) @ we
    return D, H


def solve_signs(AFx, AF, AG, sig):
    nv = AF.shape[1]
    c = np.zeros(nv + 1); c[-1] = -1
    rows = [np.hstack([AF, np.zeros((AF.shape[0], 1))]), np.hstack([-AF, np.zeros((AF.shape[0], 1))]),
            np.hstack([AG, np.zeros((AG.shape[0], 1))]), np.hstack([-AG, np.zeros((AG.shape[0], 1))]),
            np.hstack([-sig[:, None] * AFx, np.ones((len(sig), 1))])]
    A = np.vstack(rows); b = np.concatenate([np.ones(2 * AF.shape[0] + 2 * AG.shape[0]), np.zeros(len(sig))])
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)] * nv + [(0, None)], method="highs")
    if r.status != 0:
        return 0.0, None
    return r.x[-1], r.x[:-1]


def interpolation_constant(a, h, xs, np_=3, signs=None, fine_check=True):
    a = np.asarray(a, float); h = np.asarray(h, float); xs = np.asarray(xs, float)
    psis = psi_polys(np_)
    pts = sample_points(a, h, xs)
    AF, AG = matrices(a, h, pts, psis)
    keep = np.abs(AG).max(axis=1) > 0
    AG = AG[keep]
    AFx, _ = matrices(a, h, xs, psis)
    if fine_check:
        fp = sample_points(a, h, xs, fine=True)
        FF, FG = matrices(a, h, fp, psis)
    n = len(xs)
    if signs is None:
        signs = [np.array((1,) + s, float) for s in itertools.product([1, -1], repeat=n - 1)]
    worst = (0, None); allv = []
    for sig in signs:
        s, c = solve_signs(AFx, AF, AG, sig)
        if c is None or s <= 0:
            allv.append(np.inf); worst = (np.inf, sig); continue
        nrm = 1.0
        if fine_check:
            nrm = max(1.0, np.abs(FF @ c).max(), np.abs(FG @ c).max())
        C = nrm / s; allv.append(C)
        if C > worst[0]: worst = (C, sig)
    D, H = metric(a, h, xs)
    delta = min(D.min() if n > 1 else np.inf, 2 * H.min())
    return worst[0], delta, worst[1], np.array(allv), D, H


if __name__ == "__main__":
    # self-test: F by closed form against quadrature of the regularised singular integral
    psis = psi_polys(4)
    from scipy.integrate import quad
    for tau in [-0.7, -0.01, 0.13, 0.5, 0.97, 1.3, 1.99, 2.2]:
        v = basis_F(psis, np.array([tau]))[0]
        w = []
        for psi in psis:
            q = P.polyder(psi)
            if 0 < tau < 1:
                qt = P.polyval(tau, q)
                I = quad(lambda s: (P.polyval(s, q) - qt) / (tau - s) if abs(s - tau) > 1e-12 else 0.0, 0, 1, points=[tau], limit=200)[0]
                I += qt * np.log(abs(tau / (tau - 1)))
            else:
                I = quad(lambda s: P.polyval(s, q) / (tau - s), 0, 1, limit=200)[0]
            w.append(-I / np.pi)
        print("tau %6.2f  max error %.1e" % (tau, np.max(np.abs(v - np.array(w)))))
    # one point, one gap: C >= 2 pi / h(x)
    C, d, sig, allv, D, H = interpolation_constant([1.0], [1.0], [0.0], np_=6)
    print("one gap (1,2), x=0: C = %.3f, lower bound 4 pi/delta = %.3f" % (C, 4 * np.pi / d))
