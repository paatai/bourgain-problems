"""Exact data used in CONSTRUCTOR.md sec. 7-8 (integers / Fractions only)."""
from fractions import Fraction
from math import log
from signs1d import patterns, subset_sum_counts, qi, Q

B = [1, 11, 12, 13, 85, 98, 99, 197]
VB = patterns(B)
SB = subset_sum_counts(B)
print("B =", B)
print("|V(B)| =", len(VB), "(2^8 = 256)  shattered:", len(VB) == 2 ** len(B))
print("|Sigma(B)| =", len(SB), " qi(B) =", qi(B), " Q(B) =", Q(B))
print("log|V|/log|Sigma| =", log(len(VB)) / log(len(SB)))

# m = 2 copies in independent coordinates: patterns and subset sums multiply (product structure);
# check the subset-sum product claim for a super-lacunary copy in Z: B u N*B with N large
N = 10 ** 4
BB = B + [N * b for b in B]
SBB = subset_sum_counts(BB)
print("|Sigma(B u 10^4 B)| =", len(SBB), " = |Sigma(B)|^2 =", len(SB) ** 2, len(SBB) == len(SB) ** 2)

A8 = list(range(1, 9))
print("A = {1..8}: |V| =", len(patterns(A8)), " 2*sum a =", 2 * sum(A8),
      " 2*sqrt(n*sum a^2) =", 2 * (8 * sum(a * a for a in A8)) ** 0.5)
