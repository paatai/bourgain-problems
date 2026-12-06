#!/usr/bin/env python3
"""
CONSTRUCTOR check of the controlled Riesz-product kernel (CONSTRUCTOR.md, Theorem B).

One block of the stopped walk of length L, threshold T = theta sqrt(L), theta^2 = 4 ln 2 (integer walk, so the
active condition is |S_{i-1}| <= floor(T)).  For a sign vector eps in {-1,1}^L the tilted law Q_eps makes omega_i
have conditional mean eps_i c_i v_i, where
        c_i(eps_{<i}) = p_i / (K * Q_eps(v_i = 1)).
The kernel k = K prod_i (1 + eps_i c_i omega_i v_i) is a valid (positive) kernel iff c_i <= 1 for all i and eps;
then the reverse domination constant of the block system (and of any number m of independent blocks) is <= K.

Theorem B (proved analytically): K = 16 sqrt(L) is feasible, with Q_eps(v_i = 1) >= 1/4 for all eps, i.
This script (NUMERICAL, float64):
  (a) for L <= LMAX_ALL, runs the recursion over ALL 2^(L-1) sign prefixes, checks the Theorem B invariant at
      K = 16 sqrt(L), and finds by bisection the smallest feasible K*(L) of this kernel family;
  (b) checks that the worst sign vector is the constant one (eps = +1,...,+1) for those L;
  (c) for larger L, computes K*_const(L) with the constant sign vector only (this equals K*(L) if the constant
      sign vector is the worst one, which (b) confirms for small L only).
"""
import sys
from math import sqrt, log, isqrt
from fractions import Fraction

import numpy as np

LN2_LO = Fraction(693147180559945, 10**15)
LN2_HI = Fraction(693147180559946, 10**15)


def floor_T(L):
    lo, hi = 4 * L * LN2_LO, 4 * L * LN2_HI
    k = isqrt(int(lo))
    while (k + 1) ** 2 <= lo:
        k += 1
    assert k * k <= lo and hi < (k + 1) ** 2
    return k


def p_squared(L, Tint):
    n = 2 * Tint + 3
    off = Tint + 1
    P = np.zeros(n)
    P[off] = 1.0
    act = np.abs(np.arange(n) - off) <= Tint
    out = []
    for _ in range(L):
        out.append(P[act].sum())
        new = np.zeros(n)
        new[~act] += P[~act]
        new[1:][act[:-1]] += 0.5 * P[:-1][act[:-1]]
        new[:-1][act[1:]] += 0.5 * P[1:][act[1:]]
        P = new
    return np.array(out)


def run_all(L, K, Tint, p, record=False):
    """Recursion over all sign prefixes. Returns (feasible, min Q(v=1), max c, argmax prefix of c)."""
    n = 2 * Tint + 3
    off = Tint + 1
    act = np.abs(np.arange(n) - off) <= Tint
    Q = np.zeros((1, n))
    Q[0, off] = 1.0
    signs = np.zeros((1, 0), dtype=np.int8)
    minQ, maxc, arg = 1.0, 0.0, None
    for i in range(L):
        Qv = Q[:, act].sum(axis=1)
        c = p[i] / (K * Qv)
        j = int(np.argmax(c))
        if c[j] > maxc:
            maxc, arg = float(c[j]), (i, signs[j].copy())
        minQ = min(minQ, float(Qv.min()))
        if maxc > 1.0:
            return False, minQ, maxc, arg
        if i == L - 1:
            break
        newQ = np.empty((2 * Q.shape[0], n))
        for t, s in enumerate((1.0, -1.0)):
            A = np.zeros_like(Q)
            A[:, ~act] = Q[:, ~act]
            up = 0.5 * (1.0 + s * c)[:, None]
            dn = 0.5 * (1.0 - s * c)[:, None]
            Qa = np.where(act[None, :], Q, 0.0)
            A[:, 1:] += (up * Qa)[:, :-1]
            A[:, :-1] += (dn * Qa)[:, 1:]
            newQ[t::2] = A
        Q = newQ
        signs = np.repeat(signs, 2, axis=0)
        signs = np.concatenate([signs, np.tile(np.array([[1], [-1]], dtype=np.int8), (signs.shape[0] // 2, 1))], axis=1)
    return True, minQ, maxc, arg


def run_const(L, K, Tint, p, s=1.0):
    n = 2 * Tint + 3
    off = Tint + 1
    act = np.abs(np.arange(n) - off) <= Tint
    Q = np.zeros(n)
    Q[off] = 1.0
    minQ, maxc = 1.0, 0.0
    for i in range(L):
        Qv = Q[act].sum()
        c = p[i] / (K * Qv)
        maxc = max(maxc, c)
        minQ = min(minQ, Qv)
        if maxc > 1.0:
            return False, minQ, maxc
        new = np.zeros(n)
        new[~act] += Q[~act]
        Qa = np.where(act, Q, 0.0)
        new[1:] += 0.5 * (1 + s * c) * Qa[:-1]
        new[:-1] += 0.5 * (1 - s * c) * Qa[1:]
        Q = new
    return True, minQ, maxc


def bisect(fe, lo, hi, it=60):
    assert fe(hi) and not fe(lo)
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        if fe(mid):
            hi = mid
        else:
            lo = mid
    return hi


def main():
    LMAX_ALL = 20
    print("(a)+(b) all sign prefixes")
    print(" L  floor(T)  K=16sqrtL: feasible  minQ(v=1)  max c*sqrtL |  K*(L)     K*/sqrtL  K*_const  worst prefix const?")
    for L in range(2, LMAX_ALL + 1, 2):
        Tint = floor_T(L)
        p = np.sqrt(p_squared(L, Tint))
        K = 16 * sqrt(L)
        ok, minQ, maxc, _ = run_all(L, K, Tint, p)
        assert ok and minQ >= 0.25
        Kstar = bisect(lambda k: run_all(L, k, Tint, p)[0], 1e-3, K, it=40)
        Kc = bisect(lambda k: run_const(L, k, Tint, p)[0], 1e-3, K, it=40)
        _, _, _, arg = run_all(L, Kstar * 1.000001, Tint, p)
        i, pref = arg
        const = bool(len(pref) == 0 or np.all(pref == pref[0]))
        print("%2d   %2d          %s        %.4f     %.4f     |  %.5f   %.4f   %.5f   %s (step %d)" % (
            L, Tint, ok, minQ, maxc * sqrt(L), Kstar, Kstar / sqrt(L), Kc, const, i + 1))
    print()
    print("(c) constant sign vector only (NUMERICAL; equals K*(L) if the constant sign vector is worst)")
    print("     L   floor(T)   K*_const(L)   K*_const/sqrtL   minQ at K=16sqrtL")
    for L in [16, 32, 64, 128, 256, 512, 1024, 2048, 4096]:
        Tint = floor_T(L)
        p = np.sqrt(p_squared(L, Tint))
        K = 16 * sqrt(L)
        ok, minQ, _ = run_const(L, K, Tint, p)
        assert ok and minQ >= 0.25
        Kc = bisect(lambda k: run_const(L, k, Tint, p)[0], 1e-3, K, it=50)
        print("  %5d   %4d      %9.4f       %7.4f          %.4f" % (L, Tint, Kc, Kc / sqrt(L), minQ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
