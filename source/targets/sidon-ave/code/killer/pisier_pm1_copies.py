#!/usr/bin/env python3
"""KILLER check for sidon-ave claim C1, robustness in M: a {-1,+1}-valued (|phi| = 1, so M = 1)
orthonormal subgaussian martingale-difference system with the same independent-copies failure.

Block (Pisier, JFAA 2019 / arXiv:1704.02969, Corollary 5): Omega = {+-1}^{L+1} with coordinates
eps_0..eps_L, A_k = sigma(eps_0..eps_k).  S'_0 = 0; for k = 1..L choose B_{k-1} in A_{k-1} with
B_{k-1} subset {|S'_{k-1}| <= a} and P(B_{k-1}) = 1/2 (greedy: atoms of A_{k-1} with smallest |S'_{k-1}|),
S'_k = S'_{k-1} + eps_k 1_{B_{k-1}},
    phi+_k = eps_k,   phi-_k = eps_k (1_{B_{k-1}} - 1_{B_{k-1}^c}),   k = 1..L   (2L functions).
Then (phi+_k + phi-_k)/2 = eps_k 1_{B_{k-1}} and |S'_L| <= a + 1 everywhere.
Copies: m independent blocks, x^{+-}_{R,k} = e_R / 2 in l_inf^m:
    RHS = E max_R |S'^R_L|,   LHS = E max_R |(1/2) sum_{k,+-} r^{+-}_{R,k}| = E max_R |Bin(2L,1/2) - L|.
Everything is exact (Fractions; interval arithmetic for the m-th powers when m is huge).
"""
import math
import sys
from fractions import Fraction

import mpmath
import numpy as np
from mpmath import iv

from walk_exact import emax_iv, iv_hi, iv_lo, threshold

iv.prec = 256


def build_block(L, a):
    N = 1 << (L + 1)
    idx = np.arange(N, dtype=np.int64)
    eps = (((idx[:, None] >> np.arange(L + 1)[None, :]) & 1) * 2 - 1).astype(np.int64)
    S = np.zeros(N, dtype=np.int64)
    php = np.zeros((N, L), dtype=np.int64)
    phm = np.zeros((N, L), dtype=np.int64)
    mds_ok = True
    for k in range(1, L + 1):
        atom = idx & ((1 << k) - 1)  # atoms of A_{k-1} = sigma(eps_0..eps_{k-1})
        natoms = 1 << k
        Satom = np.zeros(natoms, dtype=np.int64)
        Satom[atom] = S  # S'_{k-1} is A_{k-1}-measurable
        order = sorted(range(natoms), key=lambda t: (abs(int(Satom[t])), t))
        chosen = order[: natoms // 2]
        if max(abs(int(Satom[t])) for t in chosen) > a:
            raise RuntimeError("infeasible: P(|S'_{k-1}| <= a) < 1/2 at k=%d" % k)
        inB = np.isin(atom, chosen)
        php[:, k - 1] = eps[:, k]
        phm[:, k - 1] = eps[:, k] * (2 * inB.astype(np.int64) - 1)
        for col in (php[:, k - 1], phm[:, k - 1]):
            mds_ok &= bool(np.all(np.bincount(atom, weights=col, minlength=natoms) == 0))
        S = S + eps[:, k] * inB
    Phi = np.concatenate([php, phm], axis=1)
    G = Phi.T @ Phi
    gram_ok = bool(np.all(G == N * np.eye(2 * L, dtype=np.int64)))
    pm1_ok = bool(np.all(np.abs(Phi) == 1))
    half_ok = bool(np.all((php + phm) % 2 == 0) and np.all(((php + phm) // 2).sum(axis=1) == S))
    law = {}
    for s in np.abs(S):
        law[int(s)] = law.get(int(s), 0) + 1
    law = {s: Fraction(c, N) for s, c in law.items()}
    return Phi, S, law, gram_ok, mds_ok, pm1_ok and half_ok


def binom_abs_law(L):
    """Law of |Bin(2L,1/2) - L| (exact)."""
    law = {}
    for j in range(2 * L + 1):
        v = abs(j - L)
        law[v] = law.get(v, 0) + Fraction(math.comb(2 * L, j), 1 << (2 * L))
    return law


def main():
    Ls = [int(x) for x in sys.argv[1:]] or [4, 6, 8, 10, 12, 14]
    print("%4s %3s %6s %6s %5s %5s %10s %10s %12s %10s %10s %12s" %
          ("L", "a", "gram", "mds", "pm1", "maxS", "m", "n", "RHS(E max)", "LHS", "ratio>=", "ratio/sqrt(ln n)"))
    for L in Ls:
        a = threshold(L)
        Phi, S, law, gram_ok, mds_ok, pm1_ok = build_block(L, a)
        maxS = int(np.abs(S).max())
        assert maxS <= a + 1
        m = 4 ** L
        n = 2 * L * m
        rhs = emax_iv(law, m)
        lhs = emax_iv(binom_abs_law(L), m)
        ratio_lo = float(iv_lo(lhs)) / float(iv_hi(rhs))
        print("%4d %3d %6s %6s %5s %5d %10s %10.3g %12.5f %10.5f %10.4f %12.4f" %
              (L, a, gram_ok, mds_ok, pm1_ok, maxS, "4^%d" % L, n, float(iv_hi(rhs)), float(iv_lo(lhs)),
               ratio_lo, ratio_lo / math.sqrt(math.log(n))))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
