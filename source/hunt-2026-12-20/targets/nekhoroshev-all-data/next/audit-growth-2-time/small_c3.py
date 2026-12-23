#!/usr/bin/env python3
"""Audit of GROWTH-2: small integer chains (nu = 1; the conditions depend only on differences, so M_0 = 0) with (C1), (C2) and with or
without (C3); the relations that create a pair are listed.  Then the effect of such a relation in the resonant system (linear analysis)."""
import itertools, math
from collections import defaultdict
def chain(us, ts, M0=0):
    M = M0; f = [('M0', M0)]
    for r, (u, t) in enumerate(zip(us, ts), 1):
        f += [('M%d' % r, M + u*u), ('a%d' % r, M + u*u - t*t), ('b%d' % r, M - t*t - 2*u*t), ('g%d' % r, M - t*t - u*t)]; M += u*u
    return f
def analyse(f):
    A = sorted(v for _, v in f); name = {v: k for k, v in f}
    if len(set(A)) < len(A): return None
    S = set(A); trip = defaultdict(list)
    for t in itertools.combinations_with_replacement(A, 3): trip[(sum(t), sum(x*x for x in t))].append(t)
    c2 = sum(len(l)*(len(l) - 1)//2 for l in trip.values()); c1 = []; c3 = []
    for (s, q), l in trip.items():
        for x in A:
            S_, Q_ = s - x, q - x*x; F = 2*Q_ - S_*S_
            if F < 0: continue
            h = math.isqrt(F)
            if h*h != F: continue
            n, m = (S_ + h)//2, (S_ - h)//2
            for t in l:
                if x in t: continue
                if n not in S and m not in S: c3.append((x, n, m, t))
                elif (n in S) != (m in S): c1.append((x, n, m, t))
    return c1, c2, c3, name
if __name__ == '__main__':
    for J in (1, 2):
        rows = []
        for us in itertools.product(range(1, 7), repeat=J):
            for ts in itertools.product(range(1, 8), repeat=J):
                f = chain(us, ts); r = analyse(f)
                if r is None or r[0] or r[1] != J: continue
                v = [x for _, x in f]; rows.append((max(v) - min(v), us, ts, r[2], r[3], v))
        rows.sort(key=lambda z: z[0]); good = [r for r in rows if not r[3]]; bad = [r for r in rows if r[3]]
        print('J=%d: %d points with (C1), (C2), all values different; of these (C3) holds for %d, fails for %d' % (J, len(rows), len(good), len(bad)))
        for lab, l in (('good', good[:4]), ('bad', bad[:6])):
            for w, us, ts, c3, name, v in l: print('  %s width %d u=%s t=%s modes %s' % (lab, w, us, ts, v), '; '.join('%s + %d + %d <-> %s' % (name[x], n, m, '+'.join(name[y] for y in t)) for x, n, m, t in c3[:3]))
