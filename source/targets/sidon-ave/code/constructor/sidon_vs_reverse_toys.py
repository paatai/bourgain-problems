#!/usr/bin/env python3
"""
CONSTRUCTOR (CONSTRUCTOR.md, Lemma ST and Remark 3.6): on small single-block stopped-walk systems compare
  * K(Phi)       exact reverse constant (LP of Lemma R, imported from lp_exact_reverse.py),
  * 1/p_L^2      the single-stopping-time bound of Lemma ST,
  * kappa_R(Phi) the real Sidon constant  sup_{a real} sum|a_j| / ||sum a_j phi_j||_inf,
computed exactly as a maximum of 2^(n-1) small LPs (one per sign pattern, modulo a global sign).
Tag: NUMERICAL (floating-point LP, HiGHS).

The point: K(Phi) can be strictly smaller than kappa_R(Phi) (already for (L, T) = (6, 4)), so a positive kernel
need not be doubly stochastic, and the reverse constant is not monotone under independent copies (Prop A gives
K(Phi^(m)) -> at least kappa_R(Phi) as m -> infinity).
"""
import itertools
import sys

import numpy as np
from scipy.optimize import linprog

from lp_exact_reverse import block_system, solve_lp


def real_sidon_constant(Phi):
    A, n = Phi.shape
    best = 0.0
    for s in itertools.product([1.0, -1.0], repeat=n - 1):
        s = np.array((1.0,) + s)
        # maximize sum_j s_j a_j  s.t. |Phi a| <= 1 pointwise, s_j a_j >= 0
        c = -s
        Aub = np.vstack([Phi, -Phi])
        bub = np.ones(2 * A)
        bounds = [(0, None) if sj > 0 else (None, 0) for sj in s]
        res = linprog(c, A_ub=Aub, b_ub=bub, bounds=bounds, method="highs")
        assert res.status == 0, res.message
        best = max(best, -res.fun)
    return best


def main():
    configs = [(3, 1), (4, 1), (5, 1), (6, 1), (6, 4), (7, 2), (8, 3)]
    print(" L  T   p_L^2     K(Phi) LP   1/p_L^2 (Lemma ST)   kappa_R(Phi)   K < kappa_R ?")
    for (L, Tint) in configs:
        Phi, p, _ = block_system(L, Tint, 1)
        G = Phi.T @ Phi / Phi.shape[0]
        assert np.allclose(G, np.eye(L))
        K = solve_lp(Phi, positive=False)
        st = 1.0 / p[-1] ** 2
        kap = real_sidon_constant(Phi)
        print("%2d  %d   %.4f   %9.5f      %9.5f          %9.5f       %s" % (
            L, Tint, p[-1] ** 2, K, st, kap, K < kap - 1e-6), flush=True)
        assert K <= st + 1e-7
        assert K >= 1 - 1e-9
    return 0


if __name__ == "__main__":
    sys.exit(main())
