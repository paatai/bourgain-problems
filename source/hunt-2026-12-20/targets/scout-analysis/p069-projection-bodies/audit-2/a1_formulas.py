# AUDIT-2, test 1 (AI-generated referee code).
# (A) Pi^2 K of test bodies in R^3, R^4 computed three ways:
#     D = direct (surface area measure of K -> boundary of Pi K -> surface area measure of Pi K -> h_{Pi^2 K}),
#     W = Weil / zonoid formula h_{Pi^2K}(u) = 1/(n-1)! int..int |det(nu_1,..,nu_{n-1},u)| dS_K..dS_K  (no Pi K at all),
#     F = the claimed formulas (1.4), (1.7), coded by me from the text for piecewise constant slopes.
# (B) is Pi^2 K a multiple of K ?   ratio h_{Pi^2K}/h_K over all directions.
# (C) flat top / base radius of Pi^2 K, (1.8).
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from math import pi, factorial
from revbody import *
rng = np.random.default_rng(12345)

def EUfun(m):
    """cdf F(x)=P(U<x), tail T(x)=E[U;U>x], quantile nodes of U"""
    if m == 2:
        F = lambda x: (2 / pi) * np.arcsin(np.minimum(x, 1)); T = lambda x: (2 / pi) * np.sqrt(np.maximum(1 - np.minimum(x, 1) ** 2, 0))
        g, w = np.polynomial.legendre.leggauss(400); th = (g + 1) * pi / 4; U = np.sin(th); W = w / 2
    else:
        F = lambda x: np.minimum(x, 1); T = lambda x: (1 - np.minimum(x, 1) ** 2) / 2
        g, w = np.polynomial.legendre.leggauss(400); U = (g + 1) / 2; W = w / 2
    return F, T, U, W

def claimed(K, svals):
    """(R_K(t(s)), t(s)) and rho(s) by the formulas of the claim (base radius of K must be 1)."""
    m = K.m; km = kap(m); F, T, U, W = EUfun(m)
    gamma = m * km * np.sum(W * U)
    r0, r1, dz = K.r[:-1], K.r[1:], K.z[:-1] - K.z[1:]
    ring = r1 > r0 + 1e-15
    p = dz[ring] / (r1 - r0)[ring]; w = km * (r1 ** m - r0 ** m)[ring]
    b = np.sum(dz[~ring]); Fl = np.sum(w[p == 0]); pp, ww = p[p > 0], w[p > 0]
    def tR(s):
        s = np.atleast_1d(s)[:, None]
        t = Fl + (ww[None, :] * F(s / pp[None, :])).sum(1)
        R = b * gamma + (ww[None, :] * pp[None, :] * T(s / pp[None, :])).sum(1)
        return t, R
    # G(x) = int_0^{t(x)} R^{m-1} dt on a fine grid of x (Stieltjes integral, trapezoid in R)
    x = np.exp(np.linspace(np.log(pp.min() * 1e-7), np.log(pp.max() * (1 + 1e-12)), 60001)) if len(pp) else np.array([1.0])
    # refine near the values p_i (square root behaviour for m = 2)
    if len(pp):
        extra = np.concatenate([q * (1 - np.exp(np.linspace(-30, -0.01, 2000))) for q in np.unique(pp)] if len(np.unique(pp)) < 20 else [[]])
        x = np.unique(np.concatenate([x, extra]))
    t, R = tR(x)
    R00 = b * gamma + np.sum(ww * pp) * np.sum(W * U)
    G = np.concatenate([[Fl * R00 ** (m - 1)], Fl * R00 ** (m - 1) + np.cumsum(np.diff(np.concatenate([[Fl], t])) * ((np.concatenate([[R00], R])[1:] + np.concatenate([[R00], R])[:-1]) / 2) ** (m - 1))])
    xx = np.concatenate([[0], x])
    svals = np.atleast_1d(svals)
    rho = np.array([m * km * np.sum(W * U * np.interp(s * U, xx, G)) for s in svals])
    tt, RR = tR(svals)
    rinf = gamma * G[-1]; rho0 = gamma * Fl * R00 ** (m - 1)
    return RR, tt, rho, rinf, rho0, km * R00 ** m

def weil_h2(K, a, Nmc=4_000_000):
    """h_{Pi^2 K} from S_K alone.  n = 3: tensor quadrature in the relative angles; n = 4: Monte Carlo (error returned)."""
    beta, mass = K.edges(); mass = 2 * mass            # both halves; |det| is even in every nu
    M = mass.sum(); out = []; err = []
    for a0 in np.atleast_1d(a):
        u3 = np.array([np.sin(a0), 0.0, np.cos(a0)])
        if K.n == 3:
            N = 720; ph = (np.arange(N) + 0.5) * 2 * pi / N; tot = 0
            for i in range(len(beta)):
                v = np.stack([np.sin(beta[i]) * np.cos(ph), np.sin(beta[i]) * np.sin(ph), np.full(N, np.cos(beta[i]))], 1)
                c = np.cross(v, u3)                      # det(v, v', u) = - v'.(v x u)
                for j in range(len(beta)):
                    vp = np.stack([np.sin(beta[j]) * np.cos(ph), np.sin(beta[j]) * np.sin(ph), np.full(N, np.cos(beta[j]))], 1)
                    tot += mass[i] * mass[j] * np.mean(np.abs(c @ vp.T))
            out.append(tot / 2); err.append(0.0)
        else:
            V = []
            for k in range(3):
                idx = rng.choice(len(beta), size=Nmc, p=mass / M)
                g = rng.standard_normal((Nmc, 3)); g /= np.linalg.norm(g, axis=1)[:, None]
                V.append(np.concatenate([np.sin(beta[idx])[:, None] * g, np.cos(beta[idx])[:, None]], 1))
            u = np.array([np.sin(a0), 0, 0, np.cos(a0)])
            # remove u : 3x3 determinant of the components orthogonal to u
            E = np.array([[np.cos(a0), 0, 0, -np.sin(a0)], [0, 1, 0, 0], [0, 0, 1, 0]])
            A = [v @ E.T for v in V]
            d = np.abs(np.einsum('ij,ij->i', A[0], np.cross(A[1], A[2])))
            out.append(M ** 3 * d.mean() / factorial(3)); err.append(M ** 3 * d.std() / np.sqrt(Nmc) / 6)
    return np.array(out), np.array(err)

def bodies(n):
    a = grid(1500, 1e-5, 1e5)
    ell = Rev(np.concatenate([[0], np.sin(a), [1]]), np.concatenate([[1], np.cos(a), [0]]) * 0.37, n)     # half axes 1, 0.37
    s = np.linspace(0, 1, 400)
    small = np.concatenate([[1], 1 - 0.8 * (s ** 2)])                                                    # small flat top r0 = 0.05, belt 0.2
    smallr = np.concatenate([[0], 0.05 + 0.95 * s])
    return [("ellipsoid 1:0.37", ell), ("cylinder", cylinder(n)), ("double cone", double_cone(n)),
            ("truncated double cone r0=.5", trunc_cone(n, 0.5)), ("truncated cone r0=.5 belt .3", trunc_cone(n, 0.5, 0.3)),
            ("small flat top r0=.05 + belt .2", Rev(np.concatenate([smallr, [1]]), np.concatenate([small, [0]]), n))]

if __name__ == "__main__":
    A = grid(3000, 1e-7, 1e7)
    sv = np.array([0.01, 0.1, 0.5, 1.0, 2.0, 10.0, 100.0])
    for n in (3, 4):
        m = n - 1
        print(f"===== n = {n} =====   P(ball) = {PB(n):.5f}")
        for name, K in bodies(n):
            L = K.Pi(A); M2 = L.Pi(A)
            hr = L.hPi(A)[0] / K.h(A)
            print(f"[{name}]  |K| = {K.volume():.6f}, P(K) = {L.volume() / K.volume() ** m:.5f}, "
                  f"h_Pi2K/h_K: min {hr.min():.5f} max {hr.max():.5f}  (max/min = {hr.max() / hr.min():.6f})")
            if name != "cylinder":
                aa = np.arctan(sv)
                RR, tt, rho, rinf, rho0, H = claimed(K, sv)
                a1 = np.arctan(1 / sv)      # Lemma 1(iii): the normal is (e, s), that is tan(angle from the axis) = 1/s
                h, dh = K.hPi(a1); rD, zD = h * np.sin(a1) + dh * np.cos(a1), h * np.cos(a1) - dh * np.sin(a1)
                h2, dh2 = L.hPi(aa); rho_D = h2 * np.sin(aa) + dh2 * np.cos(aa)
                e1 = np.max(np.abs(rD - RR) / RR[0]); e2 = np.max(np.abs(zD - tt) / kap(m)); e3 = np.max(np.abs(rho_D - rho) / rinf)
                print(f"     (1.4)/Lemma 1(iii): max rel. error R {e1:.1e}, t {e2:.1e};  (1.7) rho(s) vs direct: {e3:.1e}")
                h0, dh0 = L.hPi(np.array([1e-9]))
                print(f"     flat top of Pi^2K: direct {dh0[0]:.6f}, claimed {rho0:.6f};  base radius: direct {M2.r[-1]:.6f}, claimed {rinf:.6f};  half height: direct {M2.z[0]:.6f}, claimed {H:.6f}")
            if name in ("double cone", "truncated double cone r0=.5", "truncated cone r0=.5 belt .3", "cylinder"):
                aa = np.array([0.2, 0.7, 1.2])
                w, er = weil_h2(K, aa); d = L.hPi(aa)[0]
                print("     Weil determinant formula vs direct, relative difference:", np.array2string((w - d) / d, precision=2),
                      "" if n == 3 else "(MC std " + np.array2string(er / d, precision=6, suppress_small=False) + ")")
