"""T2. Section 4 of the note, step by step, with exact arithmetic (integers, Fractions).
For k-tuples x in several groups for which D = {x_1..x_k} (the smallest possible D) is a violation:
 (a) (4.1): x_eta != 0 for eta != 0, sigma = 0
 (b) sum of 2^{-|eta|} over sigma = 0, x_eta = 0 equals 1            (so ||P||_1 <= 2)
 (c) P^(x_j) = 1 for all j, and P^(y) != 0, y in D only for y = x_j;  nu*P = f for the LARGEST D too: D' = complement of {x_eta: sigma=1, |eta|>=3}
 (d) number of solutions of x_i + x_j = x_l + x_m, split as in the text: 2k^2-k trivial, three other classes at most k(k-1) each, nothing else
 (e) m is determined by i, l in the class i = j, l != m (count of (i,l) equals count of solutions)
 (f) Hoelder: ||f||_1 >= ||f||_2^3/||f||_4^2, and ||f||_1 >= sqrt(k/5) by the FFT on finite groups
"""
import itertools, random, math, sys, time
from fractions import Fraction
from collections import Counter
import numpy as np

random.seed(20261222)

def ops(mods):
    def add(a, b): return tuple((u + v) % m if m else u + v for u, v, m in zip(a, b, mods))
    def neg(a): return tuple((-u) % m if m else -u for u, m in zip(a, mods))
    zero = tuple(0 for _ in mods)
    return add, neg, zero

def combos(xs, mods):
    """dict: (sigma, value) -> Counter of |eta|; built coordinate by coordinate"""
    add, neg, zero = ops(mods)
    cur = Counter({(0, 0, zero): 1})
    for x in xs:
        nx = neg(x); new = Counter()
        for (s, w, v), c in cur.items():
            new[(s, w, v)] += c
            new[(s + 1, w + 1, add(v, x))] += c
            new[(s - 1, w + 1, add(v, nx))] += c
        cur = new
    return cur

def test(xs, mods):
    k = len(xs)
    add, neg, zero = ops(mods)
    cur = combos(xs, mods)
    bad = set(v for (s, w, v) in cur if s == 1 and w >= 3)
    if len(set(xs)) == k and not (bad & set(xs)):
        viol = True
    else:
        # is it still a violation for D = set(xs)?  repeated entries give x_i - x_m + x_j = x_j
        viol = not (bad & set(xs))
    if not viol: return None
    assert len(set(xs)) == k
    # (a)
    assert all(not (s == 0 and w > 0 and v == zero) for (s, w, v) in cur)
    # (b)
    tot = sum(Fraction(c, 2 ** w) for (s, w, v), c in cur.items() if s == 0 and v == zero)
    assert tot == 1
    # (c)
    P = {}
    for (s, w, v), c in cur.items():
        if s == 1: P[v] = P.get(v, 0) + 2 * Fraction(c, 2 ** w)
    for x in xs: assert P[x] == 1
    big = lambda y: y not in bad            # largest admissible D
    f = {y: c for y, c in P.items() if big(y)}
    assert f == {x: 1 for x in xs}
    # (d), (e)
    triv = a = b = c0 = other = 0; pairs = set()
    S = Counter(); lst = {}
    for i in range(k):
        for j in range(k):
            lst.setdefault(add(xs[i], xs[j]), []).append((i, j))
    n4 = 0
    for v, L in lst.items():
        for (i, j) in L:
            for (l, m) in L:
                n4 += 1
                if (i, j) == (l, m) or (i, j) == (m, l): triv += 1
                else:
                    assert not ({i, j} & {l, m})
                    if i == j and l != m: a += 1; assert (i, l) not in pairs; pairs.add((i, l))
                    elif i != j and l == m: b += 1
                    elif i == j and l == m: c0 += 1
                    else: other += 1
    assert triv == 2 * k * k - k and other == 0 and max(a, b, c0) <= k * (k - 1) and n4 <= 5 * k * k - 4 * k
    assert a == b == 0 and n4 <= 3 * k * k - 2 * k     # better: x_l + x_m - x_i = x_i is excluded in a violation
    # (f)
    l1 = None
    if all(mods):
        arr = np.zeros(mods)
        for x in xs: arr[x] = 1
        F = np.abs(np.fft.fftn(arr)); l1 = F.mean()
        assert abs((F ** 2).mean() - k) < 1e-7 and abs((F ** 4).mean() - n4) < 1e-5
        assert l1 >= k ** 1.5 / n4 ** 0.5 - 1e-9 >= math.sqrt(k / 5) - 1e-9
        arr = np.zeros(mods)
        for y, c in P.items(): arr[y] = float(c)
        l1P = np.abs(np.fft.fftn(arr)).mean(); assert l1P <= 2 + 1e-9
    return n4, a, c0, l1

t = time.time(); stats = {}
fam = [((2,) * 9, (3, 4, 5, 6, 7, 8, 9)), ((4, 4, 4, 4), (3, 4, 5, 6)), ((3, 3, 3, 3, 3), (3, 4, 5, 6)), ((2, 2, 2, 2, 3, 3), (3, 4, 5, 6)), ((2, 2, 2, 2, 2, 4), (3, 4, 5, 6, 7)), ((997,), (3, 4, 5, 6)), ((4096,), (3, 4, 5, 6, 7)), ((0,), (3, 4, 5, 6, 7, 8)), ((0, 2, 2, 2), (3, 4, 5, 6))]
for mods, ks in fam:
    for k in ks:
        n = tried = 0; best = 0; ba = bc = 0; lo = 9e9
        while tried < 4000 and n < 150 and time.time() - t < 900:
            tried += 1
            xs = [tuple(random.randrange(m) if m else random.choice((random.randrange(-60, 60), 3 ** random.randrange(9), random.randrange(10 ** 4))) for m in mods) for _ in range(k)]
            r = test(xs, mods)
            if r is None: continue
            n += 1; best = max(best, r[0]); ba = max(ba, r[1]); bc = max(bc, r[2])
            if r[3] is not None: lo = min(lo, r[3] / math.sqrt(k))
        print(mods, 'k', k, 'violating tuples', n, 'max n4', best, 'bound', 5 * k * k - 4 * k, 'max #(i=j,l!=m)', ba, 'max #(2x_i=2x_l)', bc, 'min ||f||_1/sqrt k %.3f' % lo if lo < 9e9 else '', flush=True)
# structured: a + (independent elements of order 2) in Z_4 x Z_2^r, all doubles coincide
for r in (5, 7, 9):
    mods = (4,) + (2,) * r
    xs = [(1,) + tuple(int(i == j) for i in range(r)) for j in range(r)]
    print('structured, all 2x_i equal: k', r, test(xs, mods), 'expected 3k^2-2k =', 3 * r * r - 2 * r)
print('ALL ASSERTIONS PASSED', round(time.time() - t, 1), 's')
