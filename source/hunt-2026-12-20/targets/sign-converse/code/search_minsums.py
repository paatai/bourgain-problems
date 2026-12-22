"""Local search for sign-shattered sets of positive integers with few distinct subset sums.

Numerical exploration only (not used in any proof). Shattering is decided exactly: the breakpoints of
x -> (sign sin(2 pi a x))_a on (0,1) are the reduced fractions p/q with q | 2a, and distinct reduced fractions with
denominators <= 2*10^6 are separated by floats. |Sigma(A)| is computed exactly with a bitset.
Usage: python3 search_minsums.py n iters seed [maxval]
"""
import sys
import random
from math import gcd, log


def num_patterns(A):
    flips = {}
    for j, a in enumerate(A):
        q0 = 2 * a
        for k in range(1, q0):
            g = gcd(k, q0)
            key = (k // g, q0 // g)
            flips[key] = flips.get(key, 0) | (1 << j)
    assert 2 * max(A) <= 2 * 10 ** 6
    seen = {0}
    mask = 0
    for key in sorted(flips, key=lambda pq: pq[0] / pq[1]):
        mask ^= flips[key]
        seen.add(mask)
    return len(seen)


def num_sums(A):
    s = 1
    for a in A:
        s |= s << a
    return bin(s).count("1")


def shattered(A):
    return len(set(A)) == len(A) and min(A) > 0 and num_patterns(A) == 1 << len(A)


def mutate(A, rng, maxval):
    B = list(A)
    i = rng.randrange(len(B))
    others = [B[j] for j in range(len(B)) if j != i]
    r = rng.random()
    if r < 0.3:
        x, y = rng.sample(others, 2)
        v = x + y
    elif r < 0.5:
        x, y = rng.sample(others, 2)
        v = abs(x - y)
    elif r < 0.65 and len(others) >= 3:
        x, y, z = rng.sample(others, 3)
        v = abs(x + y - z)
    elif r < 0.85:
        v = B[i] + rng.randint(-5, 5)
    else:
        v = rng.randint(1, maxval)
    if v <= 0 or v > maxval or v in others:
        return None
    B[i] = v
    return sorted(B)


def main():
    n, iters, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    maxval = int(sys.argv[4]) if len(sys.argv) > 4 else 20 * 2 ** n
    rng = random.Random(seed)
    while True:
        A = sorted(rng.sample(range(1, maxval + 1), n))
        if shattered(A):
            break
    cur = num_sums(A)
    best, best_A = cur, A
    for it in range(iters):
        B = mutate(A, rng, maxval)
        if B is None or not shattered(B):
            continue
        s = num_sums(B)
        if s <= cur or rng.random() < 0.02:
            A, cur = B, s
            if s < best:
                best, best_A = s, B
                print(it, best_A, "|Sigma| =", best, "log2|Sigma|/n = %.4f" % (log(best, 2) / n), flush=True)
    assert shattered(best_A) and num_sums(best_A) == best
    print("best:", best_A, "n =", n, "|Sigma| =", best, "log2|Sigma|/n = %.4f" % (log(best, 2) / n))


if __name__ == "__main__":
    main()
