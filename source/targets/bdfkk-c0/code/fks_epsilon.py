#!/usr/bin/env python3
"""bdfkk-c0, side remark: the RIP exponent of Ford-Kutzarova-Shakan (Acta Math. Hungar. 168 (2022) 509-515,
arXiv:2108.01794) as a function of the Theorem C exponent c_0.  Exact rational arithmetic.

Their recipe (Lemma 3.1 = label "main", Theorem 2 = "thm2", Corollary 1 = "lem3", bounds (tau-bounds),
parameters of Section 2):
  alpha = 1/(2m), M = floor(2^(2.01 m - 1)), m even >= 100,
  (log 2 / log M)(1 - 1/log M) <= 2 tau - 1,
  gamma = 0.49 (2 tau - 1) / (c_1 + c_4 (2 tau - 1)),  c_1 = 7/2 + eta, c_4 = 3/4 + eta, eta = 10^-100,
  hypotheses gamma <= 1/(4m) and eps <= 1/(403 m),
  eps_1 = (c_0 gamma / 8 - (47 alpha - 23 gamma) / (2m)) / (1 + 93/m + c_0/2),   eps = 2 eps_1 - 2 eps_1^2.
Rigorous lower bound used for 2 tau - 1 (M <= 2^(2.01m-1) and M >= 2^(2.01m-2), log 2 > 0.6931):
  2 tau - 1 >= (1 / (2.01m - 1)) * (1 - 1 / (0.6931 (2.01m - 2))).
A smaller gamma is admissible in their Lemma 1 (the hypothesis E(S,S) <= c_5 p^(-gamma)|S|^3 weakens as gamma
decreases), and eps_1 is increasing in gamma, so the printed eps are valid lower bounds for their recipe.
"""
from fractions import Fraction as F

ETA = F(1, 10 ** 100)
C1 = F(7, 2) + ETA
C4 = F(3, 4) + ETA
LOG2_LOW = F(6931, 10000)


def eps_for(m, c0):
    alpha = F(1, 2 * m)
    a = F(201 * m - 100, 100)
    delta = (1 / a) * (1 - 1 / (LOG2_LOW * F(201 * m - 200, 100)))
    gamma = F(49, 100) * delta / (C1 + C4 * delta)
    eps1 = (c0 * gamma / 8 - (47 * alpha - 23 * gamma) / (2 * m)) / (1 + F(93, m) + c0 / 2)
    eps = 2 * eps1 - 2 * eps1 * eps1
    admissible = m >= 100 and m % 2 == 0 and 0 < gamma <= F(1, 4 * m) and 0 < eps <= F(1, 403 * m)
    return eps, gamma, eps1, admissible


def best(c0, lo=100, hi=20000):
    top = None
    for m in range(lo, hi + 1, 2):
        eps, gamma, eps1, adm = eps_for(m, c0)
        if adm and (top is None or eps > top[0]):
            top = (eps, m, gamma, eps1)
    return top


def main():
    eps, gamma, eps1, adm = eps_for(7586, F(1, 3))
    print(f"c0 = 1/3, m = 7586 (FKS choice): gamma >= {float(gamma):.6e}, eps1 >= {float(eps1):.6e}, "
          f"eps >= {float(eps):.6e}, admissible = {adm}, eps >= 3.26e-7: {eps >= F(326, 10 ** 9)}")
    for c0 in (F(1, 3), F(1, 2)):
        e, m, g, e1 = best(c0)
        print(f"c0 = {c0}: best admissible even m in [100, 20000] is m = {m}: gamma >= {float(g):.6e}, "
              f"eps1 >= {float(e1):.6e}, eps >= {float(e):.6e}")
    eps, gamma, eps1, adm = eps_for(3948, F(1, 2))
    print(f"c0 = 1/2, m = 3948: eps >= 6.28e-7: {eps >= F(628, 10 ** 9)}, admissible = {adm}, "
          f"1/(403 m) = {1 / (403 * 3948):.6e}")


if __name__ == "__main__":
    main()
