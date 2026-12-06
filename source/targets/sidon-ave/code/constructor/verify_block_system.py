#!/usr/bin/env python3
"""
CONSTRUCTOR checks for the stopped-walk block system Phi_{L,m} (targets/sidon-ave/CONSTRUCTOR.md, Theorem A).

Block system (one block): omega in {-1,1}^L uniform, S_0 = 0,
    v_k = 1[|S_{k-1}| <= T],  f_k = omega_k v_k,  S_k = S_{k-1} + f_k,   T = theta sqrt(L), theta^2 = 2 ln 4 = 4 ln 2,
    p_k^2 = P(v_k = 1),  phi_k = f_k / p_k.
Since S is integer valued, v_k = 1[|S_{k-1}| <= floor(T)].

EXACT (rational arithmetic, fractions.Fraction):
  * floor(T) certified from rational bounds on ln 2;
  * p_k^2 for all k, and the check p_k^2 >= 1/2;
  * the Gram matrix E[f_i f_j] by full enumeration of {-1,1}^L (L <= 14): off-diagonal entries are exactly 0;
  * max over all paths of |S_k| <= floor(T) + 1;
  * the law of |S_L| (used for the exact phi-side value E max_R |S^R_L| up to float evaluation of F^m).
NUMERICAL (float64, tagged NUMERICAL in CONSTRUCTOR.md):
  * E max_R |sum_k p_k r_{R,k}| over m = 2^L independent blocks (Rademacher side);
  * the ratio Rademacher side / phi side, compared with the proven bound 0.1677 sqrt(L);
  * the psi_2 Orlicz norm of a few coefficient vectors (m = 1), compared with the proven 4/sqrt(3);
  * the mixture system of Proposition D.
"""
from fractions import Fraction
from math import isqrt, sqrt, log, exp, e
import itertools
import sys

import numpy as np

LN2_LO = Fraction(693147180559945, 10**15)
LN2_HI = Fraction(693147180559946, 10**15)


def floor_T(L):
    """floor(sqrt(4 L ln 2)), certified with rational enclosures of ln 2."""
    lo, hi = 4 * L * LN2_LO, 4 * L * LN2_HI
    k = isqrt(int(lo))
    while (k + 1) ** 2 <= lo:
        k += 1
    assert k * k <= lo and hi < (k + 1) ** 2, "floor(T) not certified"
    return k


def block_law(L):
    """Exact law of the stopped walk: returns (Tint, p2 list, law of S_L as dict, max |S_k| over support)."""
    Tint = floor_T(L)
    dist = {0: Fraction(1)}
    p2 = []
    maxabs = 0
    for _ in range(L):
        act = sum((q for s, q in dist.items() if abs(s) <= Tint), Fraction(0))
        p2.append(act)
        new = {}
        for s, q in dist.items():
            if abs(s) <= Tint:
                for d in (-1, 1):
                    new[s + d] = new.get(s + d, Fraction(0)) + q / 2
            else:
                new[s] = new.get(s, Fraction(0)) + q
        dist = new
        maxabs = max(maxabs, max(abs(s) for s in dist))
    return Tint, p2, dist, maxabs


def gram_exact(L, Tint):
    """Exact Gram matrix of (f_k) by enumeration; returns (max |off-diagonal| as Fraction, diagonal)."""
    paths = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=np.int64)
    N = paths.shape[0]
    F = np.zeros((N, L), dtype=np.int64)
    S = np.zeros(N, dtype=np.int64)
    for k in range(L):
        a = (np.abs(S) <= Tint).astype(np.int64)
        F[:, k] = paths[:, k] * a
        S = S + F[:, k]
    G = F.T @ F  # integer matrix = N * E[f_i f_j]
    off = G - np.diag(np.diag(G))
    return Fraction(int(np.max(np.abs(off))), N), [Fraction(int(x), N) for x in np.diag(G)], int(np.max(np.abs(S)))


def emax_abs_iid(values, probs, m):
    """E max of m iid copies of a nonnegative discrete r.v. with given (values, probs)."""
    order = np.argsort(values)
    u = np.asarray(values, dtype=float)[order]
    w = np.asarray(probs, dtype=float)[order]
    # merge equal values
    uu, idx = np.unique(np.round(u, 12), return_index=True)
    ww = np.add.reduceat(w, idx)
    G = np.cumsum(ww)
    G = np.minimum(G, 1.0)
    tot = uu[0]
    for i in range(len(uu) - 1):
        tot += (uu[i + 1] - uu[i]) * (1.0 - np.exp(m * np.log(G[i])) if G[i] > 0 else 1.0)
    return tot


def rademacher_side(pk, m):
    L = len(pk)
    signs = np.array(list(itertools.product([-1.0, 1.0], repeat=L)))
    W = np.abs(signs @ np.asarray(pk, dtype=float))
    probs = np.full(W.shape[0], 1.0 / W.shape[0])
    return emax_abs_iid(W, probs, m)


def psi2_norm(values, probs):
    """Luxemburg psi_2 norm: inf{t : E exp(X^2/t^2) <= 2}, by bisection (float)."""
    x2 = np.asarray(values, dtype=float) ** 2
    p = np.asarray(probs, dtype=float)
    lo, hi = 1e-9, 1e3
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        with np.errstate(over="ignore"):
            val = np.sum(p * np.exp(np.minimum(x2 / mid**2, 700.0)))
        if val <= 2.0:
            hi = mid
        else:
            lo = mid
    return hi


def main():
    theta = sqrt(4 * log(2))
    print("theta = sqrt(2 ln 4) = %.6f" % theta)
    print()
    print("== EXACT single-block checks ==")
    for L in [4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 30, 40]:
        Tint, p2, dist, maxabs = block_law(L)
        minp2 = min(p2)
        assert minp2 >= Fraction(1, 2), "p_k^2 < 1/2"
        assert maxabs <= Tint + 1
        line = "L=%2d floor(T)=%d  min_k p_k^2 = %s = %.6f  (>=1/2: %s)  max|S_k| = %d <= floor(T)+1 = %d" % (
            L, Tint, minp2, float(minp2), minp2 >= Fraction(1, 2), maxabs, Tint + 1)
        print(line)
        if L <= 14:
            off, diag, maxS = gram_exact(L, Tint)
            assert off == 0 and diag == p2 and maxS <= Tint + 1
            print("       Gram matrix E[f_i f_j]: max |off-diagonal| = %s (exact), diagonal = p_k^2 exactly: %s" % (
                off, diag == p2))
    print()
    print("== Ratio: Rademacher side / phi side, m = 2^L blocks, x_{R,k} = p_k e_R in l_inf^m ==")
    print(" L    m        phi-side E max|S_L|  bound floor(T)+1   Rad-side (NUMERICAL)  proven lower   ratio   ratio/sqrtL  proven 0.1677")
    for L in [6, 8, 10, 12, 14, 16, 18, 20]:
        Tint, p2, dist, _ = block_law(L)
        m = 2**L
        pk = [sqrt(float(q)) for q in p2]
        absvals = {}
        for s, q in dist.items():
            absvals[abs(s)] = absvals.get(abs(s), Fraction(0)) + q
        vals = sorted(absvals)
        phi_side = emax_abs_iid([float(v) for v in vals], [float(absvals[v]) for v in vals], m)
        rad = rademacher_side(pk, m)
        lower = (1 - (1 - 2.0**-L) ** m) * sum(pk)
        ratio = rad / phi_side
        print("%2d %8d   %10.5f          %3d              %10.5f          %8.5f   %7.4f   %7.4f      %7.4f" % (
            L, m, phi_side, Tint + 1, rad, lower, ratio, ratio / sqrt(L), 0.1677))
        assert rad >= lower - 1e-9 and phi_side <= Tint + 1 + 1e-12
    print()
    print("== psi_2 Orlicz norms (m = 1, real coefficients), proven bound 4/sqrt(3) = %.4f ==" % (4 / sqrt(3)))
    rng = np.random.default_rng(1)
    for L in [8, 12]:
        Tint, p2, _, _ = block_law(L)
        pk = np.sqrt(np.array([float(q) for q in p2]))
        paths = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=float)
        N = paths.shape[0]
        Phi = np.zeros((N, L))
        S = np.zeros(N)
        for k in range(L):
            a = (np.abs(S) <= Tint).astype(float)
            f = paths[:, k] * a
            Phi[:, k] = f / pk[k]
            S = S + f
        tests = {"all ones": np.ones(L), "e_last": np.eye(L)[-1]}
        for t in range(3):
            tests["gaussian %d" % t] = rng.standard_normal(L)
        for name, a in tests.items():
            a = a / np.linalg.norm(a)
            X = Phi @ a
            print("  L=%2d %-11s ||sum a_k phi_k||_psi2 / |a|_2 = %.4f" % (L, name, psi2_norm(X, np.full(N, 1.0 / N))))
    print()
    print("== Proposition D: mixture with prob delta of independent signs (Sidon constant <= 1 for real coefficients) ==")
    for L in [10, 14, 18, 20]:
        Tint, p2, dist, _ = block_law(L)
        m = 2**L
        pk = [sqrt(float(q)) for q in p2]
        A = rademacher_side(pk, m)
        B = Tint + 1
        delta = min(1.0, B / A)
        absvals = {}
        for s, q in dist.items():
            absvals[abs(s)] = absvals.get(abs(s), Fraction(0)) + q
        vals = sorted(absvals)
        Bex = emax_abs_iid([float(v) for v in vals], [float(absvals[v]) for v in vals], m)
        ratio = A / (delta * A + (1 - delta) * Bex)
        print("  L=%2d  A=%.4f  B=%d  delta=B/A=%.4f  ratio=%.4f  ratio/sqrtL=%.4f  (proven >= A/(2B) = %.4f)" % (
            L, A, B, delta, ratio, ratio / sqrt(L), A / (2 * B)))
    print()
    c = (1 - exp(-1)) / sqrt(2)
    print("constant check: (1-1/e)/sqrt2 = %.6f; /(theta+1) = %.6f; /theta = %.6f" % (c, c / (theta + 1), c / theta))
    print("psi2 constants: real 4/sqrt3 = %.6f ; complex sqrt(128/15) = %.6f" % (4 / sqrt(3), sqrt(128 / 15)))
    # Lemma P: E Y^{2k} <= k! s^{2k} and k!/(2k)! <= 2^{-k}/k!  (i.e. binom(2k,k) >= 2^k)  give E e^{lam Y} <= e^{lam^2 s^2/2}
    from math import comb
    assert all(comb(2 * k, k) >= 2**k for k in range(1, 2001))
    b = 0.5
    print("Lemma P: binom(2k,k) >= 2^k checked exactly for k <= 2000; b = 1/2")
    print("Prop A: C0 real/real = sqrt(8/3) = %.6f ; real system, complex coeff = sqrt(64/15) = %.6f ; complex system = 4/sqrt3 = %.6f" % (
        4 * sqrt(b / 3), sqrt(128 * b / 15), sqrt(32 * b / 3)))
    ys = np.linspace(0.05, 6.0, 120)
    worst = 0.0
    for y in ys:
        pr = min(1.0, 1.0 / (np.exp(y * y) - 1.0))
        for lam in np.linspace(0.01, 20.0, 400):
            val = (1 - pr) + pr * np.cosh(lam * y)
            worst = max(worst, np.log(val) / (lam * lam / 2))
    print("Lemma P sanity (NUMERICAL): symmetric 3-point laws {0, +-y} with E e^{Y^2} <= 2: max log E e^{lam Y}/(lam^2/2) = %.4f (<= 1)" % worst)
    assert worst <= 1.0 + 1e-12
    q = 2 * exp(-(theta - 0.25) ** 2 / 2)
    print("Thm B: 2 exp(-(theta-1/4)^2/2) = %.6f  (must be <= 3/4)" % q)
    return 0


if __name__ == "__main__":
    sys.exit(main())
