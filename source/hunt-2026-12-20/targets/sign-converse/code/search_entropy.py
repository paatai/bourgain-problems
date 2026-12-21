"""Local search (heuristic, exploratory only) for sign-shattered sets A of positive integers whose Haar
sign-pattern distribution has SMALL entropy.  The search uses floating-point cell lengths; every set
reported as "best" is recomputed exactly (Fractions) by entropy1d.pattern_measures.
Usage: python3 search_entropy.py n N iters seed
"""
import random
import sys
from math import gcd, log

from entropy1d import pattern_measures, entropy
from signs1d import subset_sum_counts, qi, Q


def float_measures(A):
    flips = {}
    for j, a in enumerate(A):
        q0 = 2 * a
        for k in range(1, q0):
            g = gcd(k, q0)
            key = (k // g, q0 // g)
            flips[key] = flips.get(key, 0) | (1 << j)
    pts = sorted((p / q, m) for (p, q), m in flips.items())
    meas = {}
    mask = 0
    prev = 0.0
    for x, m in pts:
        meas[mask] = meas.get(mask, 0.0) + (x - prev)
        mask ^= m
        prev = x
    meas[mask] = meas.get(mask, 0.0) + (1.0 - prev)
    return meas


def H(meas):
    return -sum(m * log(m) for m in meas.values() if m > 0)


def main():
    n, N, iters, seed = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    A = sorted(rng.sample(range(1, N), n))
    m = float_measures(A)
    V, h = len(m), H(m)
    best = None

    def obj(V, h):
        return (2 ** n - V) * 10.0 + h

    for it in range(iters):
        B = list(A)
        i = rng.randrange(n)
        mv = rng.random()
        if mv < 0.4:
            j, k = rng.sample([x for x in range(n) if x != i], 2)
            B[i] = rng.choice([B[j] + B[k], abs(B[j] - B[k]), 3 * B[j], B[j] + 2 * B[k]])
        elif mv < 0.6:
            B[i] = rng.randrange(1, N)
        else:
            B[i] = max(1, B[i] + rng.choice([-2, -1, 1, 2]) * rng.randrange(1, 50))
        if len(set(B)) < n or min(B) < 1 or max(B) >= N:
            continue
        m2 = float_measures(B)
        V2, h2 = len(m2), H(m2)
        if obj(V2, h2) <= obj(V, h) or rng.random() < 0.01:
            A, V, h = sorted(B), V2, h2
            if V == 2 ** n and (best is None or h < best[1] - 1e-9):
                best = (list(A), h)
                print(it, A, "H/(n log 2) = %.4f" % (h / (n * log(2))), flush=True)
    if best is not None:
        A = best[0]
        me = pattern_measures(A)
        print("best (exact):", A, "#patterns =", len(me), "H/(n log 2) = %.4f" % (entropy(me) / (n * log(2))),
              "|Sigma| =", len(subset_sum_counts(A)), "qi =", qi(A),
              "log(1/Q)/(n log 2) = %.4f" % (log(1 / float(Q(A))) / (n * log(2))))


if __name__ == "__main__":
    main()
