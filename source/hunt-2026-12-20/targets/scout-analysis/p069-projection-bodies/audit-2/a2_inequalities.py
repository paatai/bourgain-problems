# AUDIT-2, test 2 (AI-generated referee code).
# (A) inequality (3.1): int R_M R_K^{m-1} dt >= (c/kappa_m)|M|, R_M = section radius of Pi M taken from the DIRECT Pi M (revbody.py),
#     for K = ellipsoid of revolution (the only solutions without flat top) and random M; also K = cylinder (r_0 = 1), where it must fail.
# (B) convexity remark: P^{1/m} = (convex)/(linear) in the data (p,b): test quasi-convexity of P along segments of data.
# (C) chain (4.3) and q(s) > 1 of Section 4, for random bodies with a flat top (not solutions).
# (D) constants: m E max(U,U') / (2 E U) > 1 and Lambda_0 = m (E sqrt U)^2/E U > 1 for m = 2..12.
# (E) the Claim of Lemma 6 for m = 2,3 with explicit delta, eta, M; growth of I near the cylinder.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from math import pi, sqrt
from scipy.special import beta as Bfun
from scipy.integrate import quad
from revbody import *
rng = np.random.default_rng(777)

def section_radius(K, A):
    """t -> R_K(t) of the direct polygon of Pi K, as an interpolant on [0, kappa_m]"""
    L = K.Pi(A); z = L.z[::-1]; r = L.r[::-1]            # z increasing from 0 to kappa_m
    return L, z, r

def Rint(z, r, t):
    return np.interp(t, z, r)

def randbody(n, N=300):
    k = rng.integers(0, 6); x = np.linspace(0, 1, N + 1)
    if k == 0:   p = np.cumsum(rng.exponential(size=N) * rng.random(N) ** rng.integers(0, 14))
    elif k == 1: p = (x[1:] > rng.random()) * 1.0
    elif k == 2: xm = (x[1:] + x[:-1]) / 2; p = xm ** (4 * rng.random()) / (1 - xm ** 2) ** (0.95 * rng.random())
    elif k == 3: p = np.ones(N)
    elif k == 4: p = np.exp(20 * rng.random() * x[1:])
    else:        p = np.zeros(N); p[-1] = 1.0 * N
    p = p / p.sum()                                     # height drop 1
    b = rng.random() * 3 if rng.random() < .5 else 0.0
    z = b + 1 - np.concatenate([[0], np.cumsum(p)]); z[-1] = b
    if b > 0: return Rev(np.concatenate([x, [1]]), np.concatenate([z, [0]]), n)
    z[-1] = 0; return Rev(x, z, n)

def EU(m, k=1.0):    # E U^k, U = |omega_1| on S^{m-1}
    return Bfun((k + 1) / 2, (m - 1) / 2) / Bfun(0.5, (m - 1) / 2)

def dens(m):
    c = 2 / Bfun(0.5, (m - 1) / 2)
    return lambda x: c * (1 - x * x) ** ((m - 3) / 2)

def Emax(m):         # E max(U,U') = int_0^1 (1 - F^2)
    F = lambda x: quad(lambda th: np.sin(th) ** (m - 2), pi / 2 - np.arcsin(x), pi / 2)[0] / quad(lambda th: np.sin(th) ** (m - 2), 0, pi / 2)[0]
    return quad(lambda x: 1 - F(x) ** 2, 0, 1)[0]

if __name__ == "__main__":
    A = grid(1200, 1e-6, 1e6)
    for n in (3, 4):
        m = n - 1; km = kap(m)
        worst = {}
        for name, K in (("ellipsoid 1:1", ball(n, 1500)), ("ellipsoid 1:5", None), ("ellipsoid 1:0.2", None), ("cylinder", cylinder(n))):
            if K is None:
                B = ball(n, 1500); h = float(name.split(":")[1]); K = Rev(B.r, B.z * h, n)
            LK, zK, rK = section_radius(K, A)
            c = LK.volume() / K.volume()                 # Pi^2K = cK implies |Pi K| = c|K|
            vals = []
            for tr in range(250):
                M = randbody(n)
                LM, zM, rM = section_radius(M, A)
                t = np.unique(np.concatenate([zK, zM])); f = Rint(zM, rM, t) * Rint(zK, rK, t) ** (m - 1)
                lhs = 2 * np.sum(np.diff(t) * (f[1:] + f[:-1]) / 2)
                vals.append(lhs / (c / km * M.volume()))
            print(f"n={n}, K = {name:16s}: min over 250 random M of lhs/rhs of (3.1) = {min(vals):.6f}   (theory: >= 1 if |F| = 0)")
        # (B) quasi-convexity of P along segments of data (p,b)  (common grid of |y|)
        bad = 0; mn = 9
        for tr in range(200):
            K0, K1 = randbody(n), randbody(n)
            def dat(K):
                q = np.diff(-K.z[:301]) ; return q, (K.z[300] if len(K.z) > 301 else 0.0)
            (q0, b0), (q1, b1) = dat(K0), dat(K1); x = np.linspace(0, 1, 301)
            def mk(l):
                q = (1 - l) * q0 + l * q1; b = (1 - l) * b0 + l * b1
                z = b + q.sum() - np.concatenate([[0], np.cumsum(q)]); z[-1] = b
                return Rev(np.concatenate([x, [1]]), np.concatenate([z, [0]]), n) if b > 0 else Rev(x, np.concatenate([z[:-1], [0]]), n)
            Ps = [mk(l).P(A) for l in (0, .25, .5, .75, 1)]
            gap = (max(Ps[0], Ps[-1]) - max(Ps)) / Ps[0]; mn = min(mn, gap); bad += gap < -1e-4
        print(f"n={n}: quasi-convexity of P in the data (p,b): violations {bad} of 200, worst relative gap {mn:.1e}")
        # (C)
        EUm = EU(m); Em = Emax(m); worst = 9
        for tr in range(200):
            N = 400; x = np.linspace(0, 1, N + 1); j = rng.integers(20, 380)
            p = np.cumsum(rng.exponential(size=N) * rng.random(N) ** rng.integers(0, 14)); p[:j] = 0
            if p[-1] == 0: p[-1] = 1
            p = np.maximum.accumulate(p); p = p / p.sum() * N
            b = rng.random() if rng.random() < .5 else 0
            w = km * (x[1:] ** m - x[:-1] ** m); Fl = w[p == 0].sum(); D = p > 0; gamma = m * km * EUm
            F = (lambda s: (2 / pi) * np.arcsin(np.minimum(s, 1))) if m == 2 else (lambda s: np.minimum(s, 1))
            T = (lambda s: (2 / pi) * np.sqrt(1 - np.minimum(s, 1) ** 2)) if m == 2 else (lambda s: (1 - np.minimum(s, 1) ** 2) / 2)
            sg = np.exp(np.linspace(np.log(p[D].min() * 1e-5), np.log(p.max()), 3000))
            t = Fl + np.array([(w[D] * F(s / p[D])).sum() for s in sg]); R = b * gamma + np.array([(w[D] * p[D] * T(s / p[D])).sum() for s in sg])
            G = np.concatenate([[0], np.cumsum(np.diff(np.concatenate([[Fl], t])) * np.concatenate([[R[0]], (R[1:] + R[:-1]) / 2]) ** (m - 1))])
            g, wq = np.polynomial.legendre.leggauss(200)
            U, W = (np.sin((g + 1) * pi / 4), wq / 2) if m == 2 else ((g + 1) / 2, wq / 2)
            for s in np.quantile(p[D], [.05, .3, .6, .9]) * (1 + 1e-9):
                Delta = m * km * np.sum(W * U * np.interp(s * U, np.concatenate([[0], sg]), G))
                Rs = np.interp(s, sg, R); Ns = w[D][p[D] < s].sum()
                if Ns > 0: worst = min(worst, Delta / (m * km * Rs ** (m - 1) * .5 * Em * Ns))
        print(f"n={n}: (4.3): min of Delta(s) / [m k_m R(t(s))^(m-1) (1/2)E max(U,U') N(s)] over random bodies with flat top = {worst:.4f} (theory >= 1)")
    print("(D)  m : m E max/(2 E U)   Lambda_0 = m (E sqrt U)^2/E U    m*E U")
    for m in range(2, 13):
        print(f"     {m:2d} : {m * Emax(m) / (2 * EU(m)):.5f}          {m * EU(m, .5) ** 2 / EU(m):.5f}                  {m * EU(m):.5f}")
    # (E)  operator x -> E_Q chi(x + h + xi)
    for m in (2, 3):
        d = dens(m); Z = EU(m, .5) ** 2; L0 = m * Z / EU(m)
        delta = 0.9 * (1 - L0 ** (-0.25))
        # law of xi = log(U'/U) under Q, by quadrature on nodes of U, U'
        g, wq = np.polynomial.legendre.leggauss(600); th = (g + 1) * pi / 4
        if m == 2: u = np.sin(th); w = wq / 2
        else: u = ((g + 1) / 2) ** 2; w = wq * ((g + 1) / 2)
        xi = (np.log(u)[None, :] - np.log(u)[:, None]).ravel(); q = (np.sqrt(np.outer(u, u)) * np.outer(w, w)).ravel(); q /= q.sum()
        v = np.sum(q * xi ** 2); q0 = np.sum(q[(xi >= -3) & (xi <= -2)]); eta = delta * q0 / 8
        # condition list of the text for M
        M = 8.0
        while not ((v + 1) / delta + M * q0 / 4 < 3 * M * M / 4 and q0 * (M - 1) >= (v + 1) / delta + M * q0 / 4 and M >= 8): M *= 1.05
        hx = np.histogram(xi, bins=4001, range=(-40, 40), weights=q)[0]; cx = (np.arange(4001) + .5) * 80 / 4001 - 40
        x = np.linspace(-M, M, 1501); chi = lambda y: np.maximum(M * M - y * y, 0); mn = 9
        for h in (-eta, 0, eta):
            val = np.array([np.sum(hx * chi(xx + h + cx)) for xx in x]) - (1 - delta) * chi(x); mn = min(mn, val.min())
        print(f"(E) m={m}: Lambda_0={L0:.4f}, delta={delta:.4f}, v={v:.3f}, q_0={q0:.4f}, eta={eta:.5f}, M={M:.1f}: min_x [E_Q chi(x+h+xi) - (1-delta)chi(x)] = {mn:.3f} (theory >= 0)")
