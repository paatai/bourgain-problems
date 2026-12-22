# AUDIT-2, test 7 (AI-generated referee code).  Inequality (5.4) of Lemma 6, by direct geometry (revbody.py).
#   I(Phi^2 K) >= (m/EU) (rho(a/theta)/rho(oo))^{m-1} (R(t(a'/theta))/R_0)^{m-1} int_D E[ U psi(theta p U'/U) ] dy ,   supp psi in [a,a'],
# with the test functions psi(s) = sqrt(s) (M0^2 - log^2 s)_+ .
#   left side:  slopes of the direct polygon of Pi(Pi K), normalised to base radius 1 and half-height 1;
#   rho(s)   :  radius of the boundary point of Pi^2K with normal (s w, 1)      (direct, from h_{Pi^2K} and its derivative);
#   R(t(s))  :  radius of the boundary point of Pi K  with normal (e, s)        (direct, from h_{Pi K} and its derivative);
#   theta    :  base radius / half-height of Pi^2K (direct).
# (i) random bodies: left/right must be >= 1.   (ii) bodies tending to the cylinder: theta, the two factors and left/right must tend to 1
# (all estimates in the derivation become equalities there), which tests the constant m/EU;  I(Phi^2K)/I(K) shows the growth.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from math import pi
from revbody import *
from a2_inequalities import EU, randbody

rng = np.random.default_rng(20261222)


def nodes(m, N=500):
    g, w = np.polynomial.legendre.leggauss(N)
    return (np.sin((g + 1) * pi / 4), w / 2) if m == 2 else ((g + 1) / 2, w / 2)


def psi(s, M0):
    s = np.asarray(s, float); out = np.zeros_like(s); ok = s > 0
    out[ok] = np.sqrt(s[ok]) * np.maximum(M0 ** 2 - np.log(s[ok]) ** 2, 0)
    return out


def slopes(K):
    """slope and weight kappa_m (r_1^m - r_0^m) of the edges of the profile over D"""
    dr = np.diff(K.r); ok = dr > 1e-15
    return (-np.diff(K.z))[ok] / dr[ok], kap(K.m) * (K.r[1:] ** K.m - K.r[:-1] ** K.m)[ok]


def I(K, M0):
    p, w = slopes(K); return np.sum(w * psi(p, M0))


def radius(K, a):
    h, dh = K.hPi(a); return (h * np.sin(a) + dh * np.cos(a))[0]


def test(K, M0, A):
    m = K.m; K = K.normalised(); L = K.Pi(A); Q = L.Pi(A)
    rinf = L.hPi(pi / 2)[0][0]; H = L.hPi(1e-12)[0][0]; theta = rinf / H
    R0 = K.hPi(pi / 2)[0][0]
    f1 = radius(L, np.arctan(np.exp(-M0) / theta)) / rinf
    f2 = radius(K, np.arctan(theta / np.exp(M0))) / R0
    U, W = nodes(m); p, w = slopes(K); q = p > 0
    X = np.array([np.sum(np.outer(W * U, W) * psi(theta * pp * U[None, :] / U[:, None], M0)) for pp in p[q]]) if q.any() else np.zeros(0)
    rhs = m / EU(m) * f1 ** (m - 1) * f2 ** (m - 1) * np.sum(w[q] * X)
    lhs = I(Q.normalised(), M0)
    return lhs, rhs, theta, f1, f2, I(K, M0)


if __name__ == "__main__":
    A = grid(3000, 1e-9, 1e9)
    for n in (3, 4):
        m = n - 1; L0 = m * EU(m, .5) ** 2 / EU(m)
        for M0 in (2.0, 5.0):
            v = []
            for tr in range(60):
                K = randbody(n, N=12)
                l, r, *_ = test(K, M0, A)
                if r > 1e-12: v.append(l / r)
            print(f"n={n}, M0={M0}: (5.4) left/right over {len(v)} random bodies: min {min(v):.4f}, median {np.median(v):.3f}   (theory >= 1)")
        for M0 in (3.0, 6.0):
            for e in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
                l, r, th, f1, f2, i0 = test(trunc_cone(n, 1 - e, 1 - e), M0, A)
                print(f"   n={n}, M0={M0}, chamfered cylinder {e:.0e}: theta={th:.6f}, rho(a/theta)/rho(oo)={f1:.6f}, R(t(a'/theta))/R_0={f2:.6f}, left/right={l / r:.5f}, I(Phi^2K)/I(K)={l / i0:.4f}   (Lambda_0={L0:.4f})")
