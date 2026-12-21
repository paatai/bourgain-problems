"""Exploratory local search (random; values reported are exact): maximize log|V(A)| / log|Sigma(A)|
over n-sets A of positive integers < N, and also |V(A)| / |Sigma(A)|^2.
Usage: python3 ratio1d.py n N iters seed
"""
import random
import sys
from math import log

from signs1d import patterns, subset_sum_counts


def main():
    n, N, iters, seed = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    A = sorted(rng.sample(range(1, N), n))

    def ev(A):
        V = len(patterns(A))
        S = len(subset_sum_counts(A))
        return V, S, log(V) / log(S), V / S ** 2

    V, S, r, r2 = ev(A)
    best_r, best_r2 = (r, A), (r2, A)
    for it in range(iters):
        B = list(A)
        i = rng.randrange(n)
        mv = rng.random()
        if mv < 0.4:
            j, k = rng.sample([x for x in range(n) if x != i], 2)
            B[i] = rng.choice([B[j] + B[k], abs(B[j] - B[k]), 2 * B[j], B[j] + 1])
        elif mv < 0.7:
            B[i] = rng.randrange(1, N)
        else:
            B[i] = max(1, B[i] + rng.randrange(-20, 21))
        if len(set(B)) < n or min(B) < 1 or max(B) >= N:
            continue
        V2, S2, rr, rr2 = ev(B)
        if rr >= r or rng.random() < 0.03:
            A, V, S, r = sorted(B), V2, S2, rr
        if rr > best_r[0]:
            best_r = (rr, sorted(B))
            print(it, "log|V|/log|Sigma| = %.4f" % rr, "V", V2, "Sigma", S2, sorted(B), flush=True)
        if rr2 > best_r2[0]:
            best_r2 = (rr2, sorted(B))
    print("best ratio", best_r)
    print("best V/Sigma^2", best_r2, ev(best_r2[1]))


if __name__ == "__main__":
    main()
