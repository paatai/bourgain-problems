"""The five end points of minimize_L2.py with L < 0.02, coefficients rounded to 0, +-1: exact prediction of (c) (crit.py)."""
from fractions import Fraction as Fr
from crit import Aut, zeros, cond_b, extremes
T = [((-3, -1, -2, -1), {(0, -1): 1, (-2, 3): 1}), ((-2, -3, -1, -2), {(-2, -2): -1, (-2, 2): -1}), ((3, 1, 2, 1), {(3, 0): -1, (3, -3): -1}),
     ((2, 1, 3, 2), {(1, 1): 1, (1, -1): 1}), ((2, 1, 3, 2), {(3, 2): 1, (0, 1): 1})]
for m, g in T:
    A = Aut(*m)
    f = {}
    for k, c in g.items():
        f[k] = Fr(c); f[(-k[0], -k[1])] = Fr(c)
    print(m, g, "extremes", extremes(A, f), "(b):", cond_b(A, f), "zeros of (c):", zeros(A, f))
