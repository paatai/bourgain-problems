"""Search for sets A of positive integers with large Vol(A'')/|Sigma(A)| (canonical lift of Proposition Z).

Numerical exploration only. Families: random subsets of short intervals, of 2- and 3-dimensional progressions,
"recursive" sets (each new element a signed sum of 2 or 3 earlier ones), and random perturbations of those.
Usage: python3 test_Z.py trials seed
"""
import sys
import random
from math import log
from canonical_lift import relations, lift_volume, num_sums


def vector_family(rng):
    D = rng.randint(2, 5)
    n = rng.randint(D + 3, 10)
    ent = rng.choice(((-1, 0, 1), (0, 1), (0, 1, 2), (-2, -1, 0, 1, 2)))
    base = 2 * n * max(abs(e) for e in ent) + 1
    vecs = set()
    tries = 0
    while len(vecs) < n and tries < 10000:
        tries += 1
        v = tuple(rng.choice(ent) for _ in range(D))
        x = sum(c * base ** j for j, c in enumerate(v))
        if x > 0:
            vecs.add(x)
    return sorted(vecs)


def random_family(rng):
    if rng.random() < 0.4:
        return vector_family(rng)
    n = rng.randint(6, 10)
    kind = rng.randrange(4)
    if kind == 0:
        L = rng.randint(n, 4 * n)
        return sorted(rng.sample(range(1, L + 1), n))
    if kind == 1:
        N = rng.randint(50, 10 ** 4)
        pts = set()
        while len(pts) < n:
            pts.add(N * rng.randint(1, 4) + rng.randint(0, 3 * n))
        return sorted(pts)
    if kind == 2:
        N1, N2 = rng.randint(30, 300), rng.randint(10 ** 3, 10 ** 5)
        pts = set()
        while len(pts) < n:
            pts.add(rng.randint(0, 3) * N2 + rng.randint(0, 3) * N1 + rng.randint(1, 2 * n))
        return sorted(p for p in pts if p > 0)
    seeds = rng.sample(range(1, 400), rng.randint(2, 4))
    A = list(seeds)
    tries = 0
    while len(A) < n and tries < 1000:
        tries += 1
        k = rng.choice((2, 3))
        parts = rng.sample(A, min(k, len(A)))
        v = abs(sum(p * rng.choice((1, 1, -1)) for p in parts))
        if v > 0 and v not in A:
            A.append(v)
    return sorted(A)


def main():
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    best = best_root = 0.0
    for t in range(trials):
        A = random_family(rng)
        if len(A) < 4:
            continue
        rels = relations(A)
        r, d, vol = lift_volume(A, rels)
        S = num_sums(A)
        ratio = vol / S
        root = ratio ** (1.0 / d)
        if ratio > best or root > best_root:
            best, best_root = max(best, ratio), max(best_root, root)
            print(t, A, "n =", len(A), "|Sigma| =", S, "d'' =", d, "Vol(A'') =", vol,
                  "Vol/|Sigma| = %.3f" % ratio, "(Vol/|Sigma|)^(1/d'') = %.3f" % root,
                  "log Vol/log|Sigma| = %.3f" % (log(vol) / log(S)), flush=True)
    print("over", trials, "trials: max Vol/|Sigma| = %.3f, max (Vol/|Sigma|)^(1/d'') = %.3f" % (best, best_root))


if __name__ == "__main__":
    main()
