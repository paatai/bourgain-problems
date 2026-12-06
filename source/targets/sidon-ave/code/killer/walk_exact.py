#!/usr/bin/env python3
"""KILLER check for sidon-ave claim C1: the explicit stopped-walk example of
targets/sidon-union/STATUS.md Sec. 6.1, computed exactly (rationals / interval arithmetic).

One block of length L: eps_1..eps_L i.i.d. uniform signs, S_0 = 0,
    A_{k-1} = {|S_{k-1}| <= theta*sqrt(L)},  theta^2 = 2 ln 4,
    f_k = eps_k 1_{A_{k-1}},  S_k = S_{k-1} + f_k,  p_k = P(A_{k-1}),  phi_k = f_k / sqrt(p_k).
m independent blocks (default m = 2^L) on {+-1}^{m L}; n = m L functions phi_{R,k}.
Test vectors in l_inf^m:  x_{R,k} = sqrt(p_k) e_R.  Then
    sum_{R,k} phi_{R,k} x_{R,k} = (S_L^R)_R          ->  RHS = E max_R |S_L^R|
    sum_{R,k} r_{R,k}  x_{R,k} = (sum_k sqrt(p_k) r_{R,k})_R  ->  LHS = E max_R |sum_k sqrt(p_k) r_k^R|
and the reverse constant of the n-element system is >= LHS / RHS.

Certified quantities: p_k, Gram matrix, max|S_L|, RHS (exact rational or interval), LHS crude bound
(1-(1-2^{1-L})^m) * sum_k sqrt(p_k) (interval).  The full LHS (exact distribution of sum_k c_k r_k) is
certified by interval arithmetic for L <= LCERT using integer lower bounds floor(2^B sqrt(p_k)) (the map
c -> E||sum c_k r_k x_k|| is even and convex in each c_k, hence nondecreasing in |c_k|), and is computed
in floating point (NUMERICAL) for larger L.
"""
import math
import sys
from fractions import Fraction

import mpmath
import numpy as np
from mpmath import iv

mpmath.mp.prec = 256
iv.prec = 256
LCERT = 16
B = 40  # scaling exponent for certified integer lower bounds of sqrt(p_k)


def _mpf_tuple_to_frac(t):
    sign, man, exp, _ = t
    v = Fraction(man) * (Fraction(2) ** exp)
    return -v if sign else v


def iv_lo(x):
    """Exact lower endpoint (Fraction) of an mpmath interval."""
    return _mpf_tuple_to_frac(x._mpi_[0])


def iv_hi(x):
    """Exact upper endpoint (Fraction) of an mpmath interval."""
    return _mpf_tuple_to_frac(x._mpi_[1])


def threshold(L):
    """Largest integer s >= 0 with s <= theta*sqrt(L), i.e. s^2 <= 2 L ln 4 (irrational, so no ties)."""
    val = 2 * L * mpmath.log(4)
    s = int(mpmath.floor(mpmath.sqrt(val)))
    assert s * s <= val < (s + 1) ** 2
    return s


def dp_walk(L, T):
    """Exact law of the stopped walk.  Returns ([p_1..p_L], law of S_L) with Fractions."""
    dist = {0: Fraction(1)}
    p = []
    for _ in range(L):
        p.append(sum(w for s, w in dist.items() if abs(s) <= T))
        new = {}
        for s, w in dist.items():
            if abs(s) <= T:
                new[s + 1] = new.get(s + 1, 0) + w / 2
                new[s - 1] = new.get(s - 1, 0) + w / 2
            else:
                new[s] = new.get(s, 0) + w
        dist = new
    return p, dist


def brute(L, T):
    """Enumerate all 2^L sign paths (integer arithmetic).  Returns counts N*p_k, Gram exactness,
    martingale-difference exactness, max|S_L|."""
    N = 1 << L
    idx = np.arange(N, dtype=np.int64)
    eps = (((idx[:, None] >> np.arange(L)[None, :]) & 1) * 2 - 1).astype(np.int64)
    S = np.zeros(N, dtype=np.int64)
    F = np.zeros((N, L), dtype=np.int64)
    mds_ok = True
    for k in range(L):
        act = np.abs(S) <= T
        F[:, k] = eps[:, k] * act
        # E[f_k | eps_1..eps_{k-1}] = 0: sum over the two values of eps_k for each prefix
        prefix = idx & ((1 << k) - 1)
        sums = np.bincount(prefix, weights=F[:, k], minlength=1 << k)
        mds_ok &= bool(np.all(sums == 0))
        S = S + F[:, k]
    G = F.T @ F
    counts = np.diag(G).copy()
    gram_ok = bool(np.all(G == np.diag(counts)))
    return counts, gram_ok, mds_ok, int(np.abs(S).max())


def abs_law(dist):
    out = {}
    for s, w in dist.items():
        out[abs(s)] = out.get(abs(s), 0) + w
    return out


def emax_exact(law_abs, m):
    """E max of m i.i.d. copies of a nonnegative integer r.v. with the given law (exact Fraction)."""
    vmax = max(law_abs)
    tot, cum = Fraction(0), Fraction(0)
    for s in range(vmax):
        cum += law_abs.get(s, 0)
        tot += 1 - cum ** m
    return tot


def ipow(x_frac, m):
    """Interval enclosure of x^m for a Fraction 0 <= x <= 1."""
    if x_frac == 0:
        return iv.mpf(0)
    if x_frac == 1:
        return iv.mpf(1)
    x = iv.mpf(x_frac.numerator) / x_frac.denominator
    return iv.exp(m * iv.log(x))


def emax_iv(law_abs, m):
    vmax = max(law_abs)
    tot, cum = iv.mpf(0), Fraction(0)
    for s in range(vmax):
        cum += law_abs.get(s, 0)
        tot += 1 - ipow(cum, m)
    return tot


def sqrt_iv(fr):
    return iv.sqrt(iv.mpf(fr.numerator) / fr.denominator)


def lhs_full_float(c, m):
    """E max_{R<=m} |sum_k c_k r_k^R|, exact law of sum c_k r_k by enumeration, float64."""
    vals = np.array([0.0])
    for ck in c[1:]:
        vals = np.concatenate([vals + ck, vals - ck])
    vals = np.abs(vals + c[0])  # first sign fixed to +1: |Z| has the same law
    vals.sort()
    M = len(vals)
    uniq = np.unique(vals)
    Gu = np.searchsorted(vals, uniq, side="right") / M  # P(|Z| <= u) for each distinct u
    prev = np.concatenate([[0.0], uniq[:-1]])
    Gprev = np.concatenate([[0.0], Gu[:-1]])
    # P(max > z) = 1 - P(|Z|<=z)^m for z in [prev_i, uniq_i)
    with np.errstate(divide="ignore"):
        powv = np.where(Gprev > 0, np.exp(m * np.log(np.where(Gprev > 0, Gprev, 1.0))), 0.0)
    return float(np.sum((uniq - prev) * (1.0 - powv)))


def lhs_full_certified(p, L, m):
    """Certified lower bound (interval lower endpoint) for E max_R |sum_k sqrt(p_k) r_k^R|."""
    C = []
    for pk in p:
        num = pk.numerator * (1 << (2 * B))
        assert num % pk.denominator == 0
        C.append(math.isqrt(num // pk.denominator))  # floor(2^B sqrt(p_k))
    vals = np.array([C[0]], dtype=np.int64)
    for ck in C[1:]:
        vals = np.concatenate([vals + ck, vals - ck])
    vals = np.abs(vals)
    uniq, counts = np.unique(vals, return_counts=True)
    M = len(vals)
    tot = iv.mpf(0)
    cum = 0
    prev = 0
    if uniq[0] == 0:
        cum = int(counts[0])
        prev = 0
        start = 1
    else:
        start = 0
    for i in range(start, len(uniq)):
        u = int(uniq[i])
        tot += (u - prev) * (1 - ipow(Fraction(cum, M), m))
        cum += int(counts[i])
        prev = u
    return tot / (1 << B)


def main():
    Ls = [int(a) for a in sys.argv[1:]] or list(range(4, 23, 2))
    theta = mpmath.sqrt(2 * mpmath.log(4))
    print("theta = sqrt(2 ln 4) = %.6f" % float(theta))
    hdr = ("L", "T", "minp", "phi_inf", "maxS", "th*sqL+1", "m", "n", "RHS", "LHScrude", "LHSfull",
           "ratio_lo", "ratio/sqL", "ratio/sqrt(ln n)", "STATUSbound")
    print("  ".join("%10s" % h for h in hdr))
    for L in Ls:
        iv.prec = mpmath.mp.prec = max(256, 2 * L + 128)  # resolve 1 - 2^{1-L} inside ipow
        T = threshold(L)
        p, dist = dp_walk(L, T)
        if L <= 18:
            counts, gram_ok, mds_ok, maxS_b = brute(L, T)
            assert gram_ok and mds_ok
            assert all(Fraction(int(c), 1 << L) == pk for c, pk in zip(counts, p))
        law = abs_law(dist)
        maxS = max(law)
        assert maxS <= T + 1
        if L <= 18:
            assert maxS == maxS_b
        m = 1 << L
        n = m * L
        minp = min(p)
        rhs = emax_exact(law, m) if L <= 10 else None
        rhs_iv = emax_iv(law, m)
        if rhs is not None:
            assert iv_lo(rhs_iv) <= rhs <= iv_hi(rhs_iv)
        rhs_hi = float(iv_hi(rhs_iv))
        csum_iv = sum((sqrt_iv(pk) for pk in p), iv.mpf(0))
        q = 1 - ipow(1 - Fraction(2, 1 << L), m)
        lhs_crude_lo = float(iv_lo(q * csum_iv))
        c = [math.sqrt(float(pk)) for pk in p]
        if L <= LCERT:
            lhs_full_lo = float(iv_lo(lhs_full_certified(p, L, m)))
            tag = "cert"
        elif L <= 24:
            lhs_full_lo = lhs_full_float(c, m)
            tag = "float"
        else:
            lhs_full_lo = float("nan")
            tag = "skip"
        ratio_lo = (lhs_crude_lo if tag == "skip" else max(lhs_full_lo, lhs_crude_lo)) / rhs_hi
        status_bound = (1 - math.exp(-1)) * (L / math.sqrt(2)) / (float(theta) * math.sqrt(L) + 1)
        row = (L, T, "%.4f" % float(minp), "%.4f" % (1 / math.sqrt(float(minp))), maxS,
               "%.3f" % (float(theta) * math.sqrt(L) + 1), "2^%d" % L, "%.3g" % n,
               "%.5f" % rhs_hi, "%.5f" % lhs_crude_lo, "%.5f(%s)" % (lhs_full_lo, tag),
               "%.4f" % ratio_lo, "%.4f" % (ratio_lo / math.sqrt(L)),
               "%.4f" % (ratio_lo / math.sqrt(math.log(n))), "%.4f" % status_bound)
        print("  ".join("%10s" % str(x) for x in row))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
