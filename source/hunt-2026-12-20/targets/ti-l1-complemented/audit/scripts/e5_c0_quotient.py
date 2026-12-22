"""Finite check of Lemma 3.4 (c_0 in the quotient) on {-1,1}^N by linear programming.

For D' finite and d' in D', S_j = {1,..,d'-1} u {j}, the norm of sum_{j=d'}^N y_j in L^1/L^1_{Lambda_D} is, by duality,
    max { sum_j g^(S_j) : ||g||_inf <= 1, spectrum of g in {|S| in D'} }.
Lemma 3.4: it is <= ||nu||, uniformly in N (all sign patterns reduce to this one by flipping coordinates).
By contrast the norm of sum_j w_{S_j} in L^1 itself grows like N^(1/2).
"""
from itertools import combinations, product
from math import comb

import numpy as np
from scipy.optimize import linprog


def quotient_norm(N, Dp, dp):
    X = np.array(list(product((1, -1), repeat=N)), float)
    S = [s for k in sorted(Dp) for s in combinations(range(N), k)]
    W = np.array([X[:, list(s)].prod(axis=1) if s else np.ones(len(X)) for s in S]).T
    head = tuple(range(dp - 1))
    c = np.array([-1.0 if len(s) == dp and s[:dp - 1] == head else 0.0 for s in S])
    r = linprog(c, A_ub=np.vstack([W, -W]), b_ub=np.ones(2 * len(X)), bounds=(None, None), method="highs")
    assert r.status == 0
    return -r.fun


def l1_norm(N, dp):
    n = N - dp + 1
    return sum(comb(n, i) * abs(n - 2 * i) for i in range(n + 1)) / 2 ** n


for Dp, dp, nu in [({2}, 2, "1"), ({1}, 1, "1"), ({0, 1}, 1, "1"), ({2, 4}, 2, "17/3"), ({2, 4}, 4, "20/3"), ({1, 3}, 3, "4")]:
    vals = [quotient_norm(N, Dp, dp) for N in range(dp + 1, 10)]
    print(f"D'={sorted(Dp)}, d'={dp}: quotient norm of sum y_j for N={dp + 1}..9: " + " ".join(f"{v:.3f}" for v in vals)
          + f"   (||nu|| <= {nu}; L^1 norm at N=9: {l1_norm(9, dp):.3f})")
