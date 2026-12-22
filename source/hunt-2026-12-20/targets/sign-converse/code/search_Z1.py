"""Adversarial search against the sign-free inequality Vol(A'') <= C_0^{d''} |Sigma(A)| (CONSTRUCTOR.md, sec. 7; refuted
by Proposition Z2). Numerical evidence only.

Hill climbing over sets A of n distinct positive integers, maximising log(Vol(A'') / |Sigma(A)|) where A'' is the
canonical lift (Proposition Z).  Everything is computed exactly: the {-1,0,1}-relations by meet in the middle,
|Sigma(A)| by a bitset, the lift from a rational basis of the orthogonal complement of the relations, and
Vol(A'') = sum_J |det P_J| / gcd_J |det P_J| with integer (Bareiss) determinants.
Usage: python3 search_Z1.py n iters seed [maxval]
"""
import sys
import random
from fractions import Fraction
from itertools import combinations, product
from math import gcd, log
from functools import reduce


def relations(A):
    n = len(A)
    h = n // 2
    left = {}
    for k in product((-1, 0, 1), repeat=h):
        left.setdefault(sum(c * a for c, a in zip(k, A[:h])), []).append(k)
    rels = []
    for k in product((-1, 0, 1), repeat=n - h):
        s = -sum(c * a for c, a in zip(k, A[h:]))
        for k1 in left.get(s, ()):
            if any(k1) or any(k):
                rels.append(k1 + k)
    return rels


def num_sums(A):
    s = 1
    for a in A:
        s |= s << a
    return bin(s).count("1")


def nullspace_int(rels, n):
    """Integer rows spanning (over Q) the orthogonal complement of span(rels)."""
    rows = []
    pivots = []
    for k in rels:
        v = [Fraction(x) for x in k]
        for p, b in zip(pivots, rows):
            if v[p]:
                c = v[p]
                v = [x - c * y for x, y in zip(v, b)]
        nz = [j for j in range(n) if v[j]]
        if not nz:
            continue
        p = nz[0]
        c = v[p]
        v = [x / c for x in v]
        for i, b in enumerate(rows):
            if b[p]:
                cb = b[p]
                rows[i] = [x - cb * y for x, y in zip(b, v)]
        rows.append(v)
        pivots.append(p)
        if len(rows) == n:
            break
    free = [j for j in range(n) if j not in pivots]
    out = []
    for f in free:
        w = [Fraction(0)] * n
        w[f] = Fraction(1)
        for p, b in zip(pivots, rows):
            w[p] = -b[f]
        den = reduce(lambda x, y: x * y // gcd(x, y), [x.denominator for x in w], 1)
        wi = [int(x * den) for x in w]
        g = reduce(gcd, [abs(x) for x in wi])
        out.append([x // g for x in wi])
    return out, len(rows)


def det_int(M):
    M = [row[:] for row in M]
    m = len(M)
    sign = 1
    prev = 1
    for k in range(m - 1):
        if M[k][k] == 0:
            for i in range(k + 1, m):
                if M[i][k]:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, m):
            for j in range(k + 1, m):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[m - 1][m - 1]


def lift_data(A):
    n = len(A)
    rels = relations(A)
    P, r = nullspace_int(rels, n)
    d = len(P)
    minors = [abs(det_int([[row[j] for j in J] for row in P])) for J in combinations(range(n), d)]
    g = reduce(gcd, [m for m in minors if m])
    return d, sum(minors) // g


def score(A):
    d, vol = lift_data(A)
    S = num_sums(A)
    return log(vol) - log(S), d, vol, S


def mutate(A, rng, maxval):
    A = list(A)
    i = rng.randrange(len(A))
    r = rng.random()
    others = [a for j, a in enumerate(A) if j != i]
    if r < 0.3:
        x, y = rng.sample(others, 2)
        A[i] = x + y
    elif r < 0.5:
        x, y = rng.sample(others, 2)
        A[i] = abs(x - y)
    elif r < 0.65:
        x, y, z = rng.sample(others, 3)
        A[i] = abs(x + y - z)
    elif r < 0.85:
        A[i] = A[i] + rng.randint(-5, 5)
    else:
        A[i] = rng.randint(1, maxval)
    return A


def valid(A, maxval):
    return len(set(A)) == len(A) and min(A) > 0 and max(A) <= maxval


def main():
    n, iters, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    maxval = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 5
    rng = random.Random(seed)
    cur = sorted(rng.sample(range(1, maxval + 1), n))
    cs = score(cur)
    best, bs = cur, cs
    best_by_d = {}
    for it in range(iters):
        B = mutate(cur, rng, maxval)
        if not valid(B, maxval):
            continue
        B = sorted(B)
        s = score(B)
        d = s[1]
        if d not in best_by_d or s[0] > best_by_d[d][0][0]:
            best_by_d[d] = (s, B)
        if s[0] >= cs[0] or rng.random() < 0.03:
            cur, cs = B, s
            if s[0] > bs[0]:
                best, bs = B, s
                print(it, B, "d'' = %d Vol = %d |Sigma| = %d Vol/|Sigma| = %.3f (Vol/|Sigma|)^(1/d'') = %.3f"
                      % (s[1], s[2], s[3], s[2] / s[3], (s[2] / s[3]) ** (1 / s[1])), flush=True)
    for d in sorted(best_by_d):
        s, B = best_by_d[d]
        print("best with d'' = %d:" % d, B, "Vol = %d |Sigma| = %d Vol/|Sigma| = %.3f root = %.3f"
              % (s[2], s[3], s[2] / s[3], (s[2] / s[3]) ** (1 / d)))
    print("best:", best, "d'' = %d Vol = %d |Sigma| = %d Vol/|Sigma| = %.3f" % (bs[1], bs[2], bs[3], bs[2] / bs[3]))


if __name__ == "__main__":
    main()
