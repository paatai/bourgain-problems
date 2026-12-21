#!/usr/bin/env python3
"""Feasibility test, version 2 (heuristic exploration only).

Same as feasibility.py but
 * the 2-adic contribution is replaced by the Newton-polygon estimate sum_{i != 0} min(e2, nu_i),
   where nu_i are the 2-adic valuations of the roots w_i = 1 - y_i (from the Newton polygon of
   Q(1-w) = const * 2F1(-M, M+r+delta+1/2; r+1; w)), e2 = v_2(c-1);
 * prints the breakdown of L and U.
"""
import sys
from math import factorial, gcd, log
from fractions import Fraction
from functools import reduce
from feasibility import primes_upto, vp, vfact


def s2(n):
    return bin(n).count('1')


def newton_valuations(pts):
    """pts: list of (k, v) with v rational; returns list of root valuations (with multiplicity)
    for polynomial sum c_k w^k, v = v(c_k).  Root valuation = -slope."""
    pts = [(k, v) for k, v in pts if v is not None]
    hull = []
    for P in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (P[0] - x1) >= (P[1] - y1) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(P)
    vals = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        sl = Fraction(y2 - y1, x2 - x1)
        vals += [-sl] * (x2 - x1)
    return vals


def biglog(z):
    sz = str(z)
    if len(sz) < 300:
        return log(z)
    return (len(sz) - 1) * log(10) + log(int(sz[:15]) / 1e14)


def analyse(l, r, c, PR):
    n = l - r
    M, d = divmod(n, 2)
    if M < 2:
        return None
    x0sq = 1.0 / c
    T1num = l*(l+1)*(1 - x0sq) - r*r
    if T1num <= 0:
        return 'forbidden'
    a = [factorial(2*l-2*k) // (factorial(k)*factorial(l-k)*factorial(n-2*k)) for k in range(M+1)]
    kap = reduce(gcd, a)
    logaM = biglog(a[M]); logkap = biglog(kap)
    logT2 = 2*(-l*log(2) + logaM) - (log(l*(l+1) - r*r) if d == 1 else 0.0)
    logfp = 0.5*(log(T1num) - (r+2)*log(1 - x0sq) + logT2)
    L = (M-2)*log(c) + (l-1)*log(2) + 0.5*(d+1)*log(c) + logfp - logkap
    Lparts = dict(c_pow=(M-2+0.5*(d+1))*log(c), sonine=-0.5*(r+2)*log(1-x0sq), aM_over_kappa=logaM - logkap)
    # 2-adic: Newton polygon of 2F1(-M, M+r+d+1/2; r+1; w): v2(coef_k) = -2k + carries(k,M-k) + s(k) - carries(r,k)
    pts = []
    for k in range(M+1):
        v = -2*k + (s2(k) + s2(M-k) - s2(M)) + s2(k) - (s2(r) + s2(k) - s2(r+k))
        pts.append((k, v))
    nus = newton_valuations(pts)
    e2 = vp(c - 1, 2)
    nus_sorted = sorted(nus)
    # remove one root of valuation e2 (the root w0 itself) if present
    if Fraction(e2) in nus_sorted:
        nus_sorted.remove(Fraction(e2))
    U2 = float(sum(min(Fraction(e2), nu) for nu in nus_sorted)) * log(2)
    Uodd = 0.0
    a0k = a[0] // kap
    for p in PR[1:]:
        if p > max(M, c):
            break
        if c % p == 0:
            E = vp(a0k, p) - vp(c, p)
            Uodd += max(E, 0) * log(p)
            continue
        if p > M and (c - 1) % p != 0:
            continue
        vK = vfact(M, p)
        vK += sum(vp(2*d+1+2*i, p) for i in range(M))
        vK += sum(vp(r+1+i, p) for i in range(M))
        vK += sum(vp(2*r+2*d+3+2*i, p) for i in range(M-1))
        vK -= 2*sum(vp(2*r+2*d+3+2*i, p) for i in range(2*M-1))
        vC = 2*vp(a0k, p) + vK
        mv = 0; cur = 0
        for j in range(1, M):
            i = j - 1
            cur += vp(2*d+1+2*i, p) - vp(2*d+2*r+3+2*i, p)
            mv = min(mv, cur)
        E = vC - mv
        Uodd += max(E, 0) * log(p)
    return L, U2, Uodd, Lparts


if __name__ == '__main__':
    c = int(sys.argv[1]); ls = [int(z) for z in sys.argv[2].split(',')]
    PR = primes_upto(4*max(ls) + 10)
    for l in ls:
        for r in range(0, l - 3, max(1, l // 25)):
            res = analyse(l, r, c, PR)
            if res is None or res == 'forbidden':
                continue
            L, U2, Uodd, Lp = res
            print(f"c={c} l={l} r={r} r/l={r/l:.2f}  L={L:8.1f} [cpow {Lp['c_pow']:.1f} son {Lp['sonine']:.1f} aM/k {Lp['aM_over_kappa']:.1f}]  U2={U2:7.1f} Uodd={Uodd:8.1f}  L-U={L-U2-Uodd:8.1f}")
