"""Local search (heuristic, exploratory only) for sign-shattered sets A of positive integers
with few distinct subset sums.  All quantities reported are computed exactly by signs1d.py;
the search itself is random.  Usage: python3 search1d.py n N iters seed
"""
import random
import sys
from math import log

from signs1d import patterns, subset_sum_counts, qi, Q


def score(A):
    V = len(patterns(A))
    S = len(subset_sum_counts(A))
    return V, S


def valid(A):
    return len(set(A)) == len(A) and all(a > 0 for a in A)


def main():
    n, N, iters, seed = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    best = None
    A = sorted(rng.sample(range(1, N), n))
    V, S = score(A)
    for it in range(iters):
        B = list(A)
        i = rng.randrange(n)
        mv = rng.random()
        if mv < 0.4:
            j, k = rng.sample([x for x in range(n) if x != i], 2)
            cand = [B[j] + B[k], abs(B[j] - B[k])]
            B[i] = rng.choice(cand)
        elif mv < 0.7:
            B[i] = rng.randrange(1, N)
        else:
            B[i] = max(1, B[i] + rng.choice([-2, -1, 1, 2]) * rng.randrange(1, 50))
        if not valid(B) or max(B) >= N:
            continue
        V2, S2 = score(B)
        # objective: shattered first, then few subset sums
        def obj(V, S):
            return (0 if V == 2 ** n else 1) * 10 ** 9 + (2 ** n - V) * 1000 + S
        if obj(V2, S2) <= obj(V, S) or rng.random() < 0.02:
            A, V, S = sorted(B), V2, S2
            if V == 2 ** n and (best is None or S < best[1]):
                best = (list(A), S)
                print(it, "shattered", A, "|Sigma| =", S, "qi =", qi(A),
                      "log|V|/log|Sigma| = %.3f" % (n * log(2) / log(S)), flush=True)
    print("best", best)


if __name__ == "__main__":
    main()
