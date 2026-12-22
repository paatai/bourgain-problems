"""Exact recomputation (signs1d.py: breakpoints as Fractions) of the best sets found by search_minsums.py.

For each set: shattered or not, |Sigma|, qi, Q, log_2|Sigma|/n and log|V|/log|Sigma|. Used in CONSTRUCTOR.md
sec. 8(b) (lower bound for the exponent C in |V(A)| <= e^{o(n)} |Sigma(A)|^C) and sec. 9.
"""
from math import log
from signs1d import patterns, subset_sum_counts, qi, Q

best = [
    [48, 93, 265, 313, 406, 454, 502, 671],
    [71, 88, 159, 247, 297, 368, 385, 439, 682],
    [238, 334, 400, 572, 906, 972, 1210, 1372, 1448],
    [124, 198, 322, 446, 570, 1016, 1142, 1588, 2067, 2513],
    [638, 712, 1235, 1873, 2433, 2511, 2585, 3071, 3108, 3149],
    [467, 1591, 2715, 3177, 3182, 3184, 3644, 3649, 4116, 4775, 5897],
    [853, 3942, 4106, 4631, 4795, 8737, 13368, 15513, 17310, 28881, 30678],
    [252, 1555, 4195, 4994, 5012, 5264, 5750, 6002, 6254, 6506, 9189, 10276],
]
for A in best:
    n = len(A)
    V = patterns(A)
    S = len(subset_sum_counts(A))
    print(A, "n =", n, "|V| =", len(V), "shattered" if len(V) == 2 ** n else "NOT shattered", "|Sigma| =", S,
          "qi =", qi(A), "Q =", Q(A), "log2|Sigma|/n = %.4f" % (log(S, 2) / n),
          "log|V|/log|Sigma| = %.4f" % (log(len(V)) / log(S)), flush=True)
