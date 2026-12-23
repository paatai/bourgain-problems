"""Section 1.3, version of 16:43 UTC: rings {R/2 < |x| <= R} (sup norm) with R >= 2l are l-regular; unions of l-regular sets are l-regular.
Direct check of the definition for small cases (R in steps of 1/4), and the smallest R/l for which it can fail.
Also: for n = 2 "no permutation brings the centres within r" <=> "one centre is farther than r from both centres of the other group"
(random test and all small cases), and that this fails for n = 3.   usage: python3 r_rings.py"""
import itertools, random
from fractions import Fraction as Fr

def regular(S, l, d):
    S = set(S)
    good = set()
    for a in S:                                   # a = corner of the cube a + {0..l-1}^d
        q = [tuple(a[i] + t[i] for i in range(d)) for t in itertools.product(range(l), repeat=d)]
        if all(x in S for x in q): good.update(q)
    return good == S

def ring(R, d):
    n = int(R)
    return [x for x in itertools.product(range(-n, n + 1), repeat=d) if R / 2 < max(map(abs, x)) <= R]

cases = bad = 0
for d, lmax, extra in ((1, 9, 24), (2, 6, 16), (3, 3, 9)):
    for l in range(1, lmax + 1):
        for k in range(extra):
            R = Fr(2 * l) + Fr(k, 4)
            cases += 1; bad += not regular(ring(R, d), l, d)
print("rings with R >= 2l:", cases, "cases, not regular:", bad)
print("R = 2l - 1/4:", [(d, l, regular(ring(Fr(2 * l) - Fr(1, 4), d), l, d)) for d in (1, 2) for l in (2, 3, 4)], "(the bound 2l is not needed always, but it is enough)")
B1 = set(ring(Fr(12), 2)); B2 = set(ring(Fr(24), 2))
print("union of two consecutive rings, l = 6:", regular(B1 | B2, 6, 2), "| two far cubes:", regular([(x + s, y) for s in (0, 50) for x in range(4) for y in range(4)], 4, 2))

def dS(x, y): return min(max(max(abs(a - b) for a, b in zip(p, q)) for p, q in zip(x, pi)) for pi in itertools.permutations(y))
def one_far(x, y, r):
    D = lambda a, b: max(abs(s - t) for s, t in zip(a, b))
    return any(all(D(a, b) > r for b in y) for a in x) or any(all(D(b, a) > r for a in x) for b in y)
diff = {2: 0, 3: 0}; random.seed(1)
for n in (2, 3):
    for _ in range(60000):
        x, y = ([(random.randint(0, 12), random.randint(0, 3)) for _ in range(n)] for _ in range(2))
        r = random.randint(1, 5)
        diff[n] += (dS(x, y) > r) != one_far(x, y, r)
print("symmetrized distance > r  <=>  one centre far from the whole other group: exceptions n = 2:", diff[2], ", n = 3:", diff[3])
