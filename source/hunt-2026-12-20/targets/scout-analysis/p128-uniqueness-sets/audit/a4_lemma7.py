"""Audit check A4 (P128, Lemma 7 and Remark 5.4): distances of a Poisson kernel P_alpha to spans of kappa_{b_k} = cot((b_k - .)/2) in L^1(Y).

  d_n  = distance to span{kappa_{b_1}, ..., kappa_{b_n}};   d_n' = distance to the subspace with sum of the coefficients = 0;   d_n <= d_n'.
Two independent computations:
  (LP)   minimise the L^1 norm on a graded quadrature grid (linear programming, scipy/HiGHS), small n only; for d_n and d_n';
  (dual) the extremal problem behind Lemma 7:  d_n' = 2 pi max Re F(alpha), where F is analytic in the complement of Y, |Re F| <= 1,
         F(e^{i b_k}) = 0, F(1/conj z) = -conj F(z).  (For d_n one has to add the condition Im F(0) = 0; this changes nothing in the question whether
         the limit is 0.)  With f = tan(pi F/4) = i B h, B the Blaschke product of the points w_k in {Re w > 0}, h real on (0,oo), |h| <= 1,
         the values of h at w_alpha are tanh((u + iv)/2), |v| <= |arg w_alpha|; so
             d_n' = 8 max_{u, +-} Re arctan( i B(w_alpha) tanh((u +- i arg w_alpha)/2) ).
Lemma 7 says: one-sided (Y = [delta, 2 pi]) d_n -> 0 iff sum b_k^{1/2} = oo.  Two-sided (Y = [delta, 2 pi - delta]) always d_n -> 0.
"""
import numpy as np
import mpmath as mp
from scipy.optimize import linprog

mp.mp.dps = 40
ALPHA = 0.3 * np.exp(2.0j)


def wmap(lo, hi):
    """right half plane coordinate for the complement of the arc Y = T minus (lo, hi), positive on (lo, hi)"""
    a, b = mp.e ** (1j * mp.mpf(lo)), mp.e ** (1j * mp.mpf(hi))
    m = lambda z: (z - a) / (z - b)
    k = 1 / m(mp.e ** (1j * (mp.mpf(lo) + mp.mpf(hi)) / 2))
    return lambda z: mp.sqrt(k * m(z))


def dual(pts, lo, hi):
    w = wmap(lo, hi)
    wa = w(mp.mpc(ALPHA))
    B = mp.mpc(1)
    for b in pts:
        x = mp.re(w(mp.e ** (1j * mp.mpf(b))))
        B *= (wa - x) / (wa + x)
    v = abs(mp.arg(wa))
    fun = lambda u, s: mp.re(mp.atan(1j * B * mp.tanh((u + 1j * s * v) / 2)))
    best = mp.mpf(0)
    for s in (1, -1):
        us = [mp.mpf(j) / 4 for j in range(-80, 81)]
        u0 = max(us, key=lambda u: fun(u, s))
        h = mp.mpf(1) / 4
        for _ in range(40):
            u0 = max((u0 - h, u0, u0 + h), key=lambda u: fun(u, s))
            h /= 2
        best = max(best, fun(u0, s))
    return 8 * best


def grid(lo, hi, small):
    """graded Gauss grid on [hi, lo + 2 pi], refined at both ends down to the scale small/20"""
    G, W = np.polynomial.legendre.leggauss(8)
    L = lo + 2 * np.pi - hi
    d = [L / 2]
    while d[-1] > small / 20:
        d.append(d[-1] * 0.9)
    d = np.array(d[::-1])
    e = np.concatenate([[hi], hi + d, (lo + 2 * np.pi - d[:-1])[::-1], [lo + 2 * np.pi]])
    th = (e[:-1, None] + np.diff(e)[:, None] * (G + 1) / 2).ravel()
    return th, (np.diff(e)[:, None] * W / 2).ravel()


def lp(pts, lo, hi, zero_sum):
    pts = np.array(pts, float)
    th, wt = grid(lo, hi, pts.min() - lo if lo < 0 else pts.min())
    e = np.exp(1j * th)
    P = np.real((e + ALPHA) / (e - ALPHA))
    K = np.stack([1 / np.tan((b - th) / 2) for b in pts], axis=1)
    if zero_sum:
        K = K[:, 1:] - K[:, :1]
    if K.shape[1] == 0:
        return np.sum(wt * np.abs(P))
    K = K / np.sum(np.abs(K) * wt[:, None], axis=0)
    # better conditioned basis of the same span
    Q, _ = np.linalg.qr(K * np.sqrt(wt)[:, None])
    K = Q / np.sqrt(wt)[:, None]
    n, N = K.shape[1], len(th)
    c = np.concatenate([np.zeros(2 * n), np.ones(N)])
    A = np.block([[K, -K, -np.diag(1 / wt)], [-K, K, -np.diag(1 / wt)]]) * np.concatenate([wt, wt])[:, None]
    b = np.concatenate([P * wt, -P * wt])
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(0, None)] * (2 * n + N), method="highs")
    assert r.status == 0, r.message
    return r.fun


def table(name, f, lo, hi, small, large):
    print("  " + name)
    for n in small:
        pts = [f(k) for k in range(1, n + 1)]
        print("     n = %4d:  d_n = %.5f (LP);   d_n' = %.5f (LP), %.5f (dual formula)"
              % (n, lp(pts, lo, hi, False), lp(pts, lo, hi, True), float(dual(pts, lo, hi))), flush=True)
    for n in large:
        print("     n = %4d:                         d_n' = %s (dual formula)" % (n, mp.nstr(dual([f(k) for k in range(1, n + 1)], lo, hi), 6)), flush=True)


print("A4. L^1(Y)-distance of P_alpha, alpha = 0.3 e^{2i}, to the span of n kernels cot((b_k - .)/2)")
table("one-sided, delta = 1, b_k = (k+1)^(-2)  [sum of the square roots infinite]", lambda k: (k + 1.0) ** -2, 0.0, 1.0, (1, 2, 4, 6), (12, 50, 200, 1000, 4000))
table("one-sided, delta = 1, b_k = 2^(-k)      [sum finite]", lambda k: 2.0 ** -k, 0.0, 1.0, (1, 2, 4, 6, 10), (12, 50, 200))
table("one-sided, delta = 1, b_k = (k+1)^(-4)  [sum finite]", lambda k: (k + 1.0) ** -4, 0.0, 1.0, (1, 2, 4), (12, 50, 200, 1000, 4000))
table("two-sided, delta = 1, b_k = 2^(-k)", lambda k: 2.0 ** -k, -1.0, 1.0, (1, 2, 4, 6), (12, 20, 30))
