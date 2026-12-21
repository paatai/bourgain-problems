#!/usr/bin/env python3
"""Rigorous local bounds and archimedean bound for a hypothetical root y0 = 1/c of Q_{l,r}.

Notation (see CONSTRUCTOR.md):
  n = l - r = 2M + d,  a_k = (2l-2k)!/(k!(l-k)!(n-2k)!),  Q(y) = sum_k (-1)^k a_k y^{M-k},
  P_l^{(r)}(x) = 2^{-l} x^d Q(x^2),  kappa = gcd(a_k),  Qt = Q/kappa,
  N = c^{M-2} Qt'(1/c)  (a nonzero integer if Q(1/c) = 0 and M >= 2).
Functions return logs (floats) for exploration, and exact integer valuations.
"""
from math import factorial, gcd, log
from fractions import Fraction
from functools import reduce


def primes_upto(N):
    s = bytearray([1]) * (N + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(N**0.5) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N + 1) if s[i]]


def vp(n, p):
    if n == 0:
        raise ValueError
    n = abs(n); v = 0
    while n % p == 0:
        n //= p; v += 1
    return v


def vpfrac(fr, p):
    return vp(fr.numerator, p) - vp(fr.denominator, p)


def s2(n):
    return bin(n).count('1')


def biglog(z):
    z = abs(z)
    sz = str(z)
    if len(sz) < 300:
        return log(z)
    return (len(sz) - 1) * log(10) + log(int(sz[:17]) / 1e16)


def coeffs(l, r):
    n = l - r
    M, d = divmod(n, 2)
    a = [factorial(2*l-2*k) // (factorial(k)*factorial(l-k)*factorial(n-2*k)) for k in range(M+1)]
    return n, M, d, a


def newton_root_valuations(pts):
    """pts: list of (k, v) (v Fraction or int), polynomial sum c_k w^k with v = v(c_k).
    Returns the multiset of root valuations (-slopes), len = deg."""
    hull = []
    for P in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            # remove middle point if it is not strictly below the chord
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


def two_adic_bound(l, r, c):
    """Rigorous upper bound B2 for v_2(N) (N as above), or None if the 2-adic Newton polygon
    of W(w) = Qt(1-w) has no root of valuation e2 = v_2(c-1) (then 1/c is not a root)."""
    n = l - r; M, d = divmod(n, 2)
    e2 = vp(c - 1, 2)
    # v_2 of c_j = (-M)_j (M+r+d+1/2)_j / ((r+1)_j j!)
    vc = [-2*j + s2(j) + s2(M-j) - s2(M) + s2(r+j) - s2(r) for j in range(M+1)]
    nus = newton_root_valuations([(j, vc[j]) for j in range(M+1)])
    if Fraction(e2) not in nus:
        return None
    mc = min(vc)
    g = min(2*j + vc[j] for j in range(M+1)) - mc
    vK = 4*M - 1 - s2(M) - s2(r+M) + s2(r)
    min_mu_s = min(s2(r) - s2(r+j) for j in range(2*M))
    ES = vK + 2 - 2*g - min_mu_s
    nus2 = list(nus); nus2.remove(Fraction(e2))
    B2 = ES + (M-1)*(2 + min(e2-2, 0)) + sum(min(nu - 2, 0) for nu in nus2)
    return B2


def Ep_odd(l, r, c, p, a0k_vp):
    """E_p = v_p(C_Qt) - eta_p for odd p (C_Qt = (a0/kappa)^2 K); for p | c subtract v_p(c).
    a0k_vp = v_p(a_0/kappa)."""
    n = l - r; M, d = divmod(n, 2)
    vK = 0
    m = M
    while m:
        m //= p; vK += m            # v_p(M!)
    vK += sum(vp(2*d+1+2*i, p) for i in range(M))
    vK += sum(vp(r+1+i, p) for i in range(M))
    vK += sum(vp(2*r+2*d+3+2*i, p) for i in range(M-1))
    vK -= 2*sum(vp(2*r+2*d+3+2*i, p) for i in range(2*M-1))
    eta = 0; cur = 0
    for j in range(1, 2*M):
        i = j - 1
        cur += vp(2*d+1+2*i, p) - vp(2*d+2*r+3+2*i, p)
        eta = min(eta, cur)
    E = 2*a0k_vp + vK - eta
    if c % p == 0:
        E -= vp(c, p)
    return E


def analyse(l, r, c, PR, want_detail=False):
    """Returns ('M<=1'|'forbidden'|'2adic'|'local'|None) or dict with A (lower bound for log|N| + log kappa),
    exact upper bound for log|N|, etc."""
    n, M, d, a = coeffs(l, r)
    if M <= 1:
        return 'M<=1'
    T1num = l*(l+1)*(c-1) - c*r*r
    if T1num <= 0:
        return 'forbidden'
    B2 = two_adic_bound(l, r, c)
    if B2 is None:
        return '2adic'
    kap = reduce(gcd, a)
    a0k = a[0] // kap
    # archimedean lower bound for log|N|
    lowN = ((M - 2 + d/2) * log(c) - log(2) + 0.5*log(T1num) + 0.5*(r+2)*log(c/(c-1))
            + biglog(a[M]) - (d/2)*log(l*(l+1) - r*r) - biglog(kap))
    # p-adic upper bound for log|N|
    up = B2 * log(2)
    detail = {}
    for p in PR[1:]:
        if p > M and (c*(c-1)) % p != 0:
            if p > max(M, c):
                break
            continue
        E = Ep_odd(l, r, c, p, vp(a0k, p) if a0k % p == 0 else 0)
        if E < 0:
            return 'local'  # cannot happen for an actual root (row sums are >= 0)
        up += E * log(p)
        if want_detail:
            detail[p] = E
    return dict(lowN=lowN, upN=up, B2=B2, margin=lowN - up, detail=detail, kappa=kap)


def exact_N(l, r, c):
    """N = c^{M-2} Qt'(1/c) as an exact Fraction (integer iff ... ), and Q(1/c)."""
    n, M, d, a = coeffs(l, r)
    kap = reduce(gcd, a)
    Qval = sum((-1)**k * Fraction(a[k], kap) * Fraction(1, c)**(M-k) for k in range(M+1))
    Qd = sum((-1)**k * (M-k) * Fraction(a[k], kap) * Fraction(1, c)**(M-k-1) for k in range(M))
    return Qval, Fraction(c)**(M-2) * Qd
