"""Exact recomputation of the examples quoted in CONSTRUCTOR.md sec. 9 (numerical evidence only)."""
from math import log
from signs1d import patterns, subset_sum_counts, qi, Q

examples = [
    [294, 299, 593, 892, 1191, 1203, 1502],
    [179, 247, 426, 673, 920, 1593, 2445],
    [1, 11, 12, 13, 85, 98, 99, 197],
    [1, 9, 10, 11, 222, 230, 231, 236, 237, 239],
]
for A in examples:
    V = patterns(A)
    S = subset_sum_counts(A)
    print(A, "n =", len(A), "|V| =", len(V), "shattered" if len(V) == 2 ** len(A) else "not shattered",
          "|Sigma| =", len(S), "qi =", qi(A), "Q =", Q(A), "log|V|/log|Sigma| = %.4f" % (log(len(V)) / log(len(S))))
