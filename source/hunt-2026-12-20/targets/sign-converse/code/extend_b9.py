"""One-element extensions B_9 u {x} of the shattered 9-set B_9 (sec. 8(b)), x chosen among the 400 most frequent
differences of Sigma(B_9) (maximal overlap of Sigma and Sigma + x); exact pattern counts (signs1d.patterns) and
exact |Sigma|. Looks for a shattered 10-set with log2|Sigma|/10 < 0.8279 (none found)."""
import sys
sys.path.insert(0, '.')
from signs1d import patterns, subset_sum_counts
from collections import Counter
B9 = [71, 88, 159, 247, 297, 368, 385, 439, 682]
S = sorted(subset_sum_counts(B9))
Sset = set(S)
cnt = Counter()
for a in S:
    for b in S:
        if b > a:
            cnt[b - a] += 1
best = []
for x, c in cnt.most_common(400):
    if x in B9:
        continue
    A = sorted(B9 + [x])
    sig = len(Sset | {s + x for s in S})
    best.append((sig, x))
best.sort()
found = 0
for sig, x in best[:400]:
    A = sorted(B9 + [x])
    if max(A) >= 10**6:
        continue
    if len(patterns(A)) == 1024:
        import math
        print("shattered", A, "|Sigma| =", sig, "log2|Sigma|/n = %.4f" % (math.log2(sig) / 10))
        found += 1
        if found >= 8:
            break
print("min |Sigma| among candidates:", best[0])
