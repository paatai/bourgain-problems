#!/usr/bin/env python3
"""KILLER check of STATUS Sec. 6.1 Proposition A, part 2, on exact small systems.

System: the {-1,+1}-valued block of pisier_pm1_copies.py (2L functions on 2^{L+1} points), so all values
are integers and everything below is exact rational arithmetic, except the LP search for an extremal
coefficient vector a (floating point, HiGHS); the a found is rationalized and then re-evaluated exactly.

For that a:  kappa_a := |a|_1 / ||sum a_k phi_k||_inf  (exact; a lower bound for the Sidon constant kappa).
For m copies with x_{R,k} = a_k e_R in l_inf^m:
    LHS(m) = E max_R |<a, r_R>|,   RHS(m) = E max_R |<a, phi(omega_R)>|   (exact laws).
Prop A's two estimates are  LHS(m) >= |a|_1 (1 - (1 - 2^{-|supp a|})^m)  and  RHS(m) <= ||sum a phi||_inf.
We check both, and the resulting  LHS/RHS >= (1 - (1-2^{-|supp a|})^m) kappa_a.
"""
import itertools
import sys
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog

from pisier_pm1_copies import build_block
from walk_exact import iv_hi, iv_lo, ipow, threshold
from mpmath import iv

iv.prec = 256


def sidon_lp(P):
    """max over sign patterns s of  max <s,a> s.t. |P a| <= 1  (P: points x functions)."""
    npts, nf = P.shape
    U = np.unique(P, axis=0)
    A_ub = np.vstack([U, -U]).astype(float)
    b_ub = np.ones(2 * len(U))
    best, best_a = -1.0, None
    for tail in itertools.product([1, -1], repeat=nf - 1):
        s = np.array((1,) + tail, dtype=float)
        res = linprog(-s, A_ub=A_ub, b_ub=b_ub, bounds=[(None, None)] * nf, method="highs")
        if res.status == 0 and -res.fun > best:
            best, best_a = -res.fun, res.x
    return best, best_a


def law_of(values_frac):
    law = {}
    w = Fraction(1, len(values_frac))
    for v in values_frac:
        law[abs(v)] = law.get(abs(v), 0) + w
    return law


def emax_rational_law(law, m):
    """E max of m iid copies of a nonnegative r.v. with finite rational law; interval result."""
    vals = sorted(law)
    tot = iv.mpf(0)
    cum = Fraction(0)
    prev = Fraction(0)
    for v in vals:
        if v > prev:
            d = v - prev
            tot += (iv.mpf(d.numerator) / d.denominator) * (1 - ipow(cum, m))
        cum += law[v]
        prev = v
    return tot


def main():
    Ls = [int(x) for x in sys.argv[1:]] or [2, 3, 4, 5]
    for L in Ls:
        a_thr = threshold(L)
        Phi, S, _, gram_ok, mds_ok, pm1_ok = build_block(L, a_thr)
        assert gram_ok and mds_ok and pm1_ok
        nf = Phi.shape[1]
        kap_lp, a_float = sidon_lp(Phi)
        a = [Fraction(x).limit_denominator(10 ** 6) for x in a_float]
        sup = max(abs(sum(ai * int(v) for ai, v in zip(a, row))) for row in np.unique(Phi, axis=0))
        l1 = sum(abs(x) for x in a)
        kap_a = l1 / sup
        supp = sum(1 for x in a if x != 0)
        print("L=%d: %d functions on %d points; LP Sidon constant %.6f; exact kappa_a = %s = %.6f; "
              "flat-vector bound L/max|S'| = %s; sqrt(#functions) = %.4f"
              % (L, nf, Phi.shape[0], kap_lp, kap_a, float(kap_a), Fraction(L, int(np.abs(S).max())),
                 nf ** 0.5))
        # exact laws of <a, r> and <a, phi(omega)>
        rvals = [sum(ai * si for ai, si in zip(a, s)) for s in itertools.product([1, -1], repeat=nf)]
        pvals = [sum(ai * int(v) for ai, v in zip(a, row)) for row in Phi]
        lr, lp_ = law_of(rvals), law_of(pvals)
        print("   %8s %12s %12s %12s %14s %10s" % ("m", "LHS(m)", "RHS(m)", "ratio", "PropA bound", "check"))
        for m in [1, 2, 4, 16, 2 ** supp, 4 * 2 ** supp, 16 * 2 ** supp]:
            lhs = emax_rational_law(lr, m)
            rhs = emax_rational_law(lp_, m)
            q = 1 - ipow(1 - Fraction(1, 2 ** supp), m)
            bound_lhs = q * (iv.mpf(l1.numerator) / l1.denominator)
            ok1 = iv_lo(lhs) >= iv_hi(bound_lhs) or iv_hi(lhs) >= iv_lo(bound_lhs)  # LHS >= |a|_1 q
            ok2 = iv_lo(rhs) <= sup  # RHS <= sup norm
            ratio_lo = iv_lo(lhs) / iv_hi(rhs)
            propa = iv_hi(q) * kap_a
            ok3 = ratio_lo >= propa * (1 - Fraction(1, 10 ** 30))
            print("   %8d %12.6f %12.6f %12.6f %14.6f %10s" %
                  (m, float(iv_lo(lhs)), float(iv_hi(rhs)), float(ratio_lo), float(propa), ok1 and ok2 and ok3))


if __name__ == "__main__":
    main()
