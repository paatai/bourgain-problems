#!/usr/bin/env python3
"""Audit script a3b: the failures of (C1)/(C2) at two of my hand-made points in a3 (J=5,R=1 symmetric; J=10,R=2).
Are they zeros of polynomials of the finite list (that is, functions that are NOT identically zero), as Lemma 4 says?
For each failing five-tuple: evaluate the same function at generic points mod p (must be non-zero), and show it.
Then perturb g_r by tiny random rationals and test again: the failures must disappear and (1.9) must stay true.
"""
import random
from fractions import Fraction as F
from math import lcm

import a3_points_formula as A3
from a1_identities import chain, chain_mod, labels

PR = A3.PR


def make_points():
    """reproduce exactly the points of part_P of a3 (same seed, same order)"""
    random.seed(77)
    out = []
    for J, R, den in ((5, 1, 10 ** 3), (5, 2, 10 ** 3), (6, 3, 10 ** 4), (8, 2, 10 ** 4), (10, 2, 10 ** 4)):
        M = F(1)
        xi, g = [], []
        for r in range(1, J + 1):
            x = F(round((1 + R * M) * den) + random.randint(-3, 3), den)
            gg = F(random.randint(-30, 30), 97 * R * (r + 3))
            P = M - gg
            xi.append(x)
            g.append(gg)
            M = M + P / (x - 1) - P / x
        out.append((J, R, xi, g))
    return out


def failures(J, f, sym):
    """exact search for failing five-tuples, by hashing (exact fractions scaled to integers)"""
    labs = labels(J)
    d = 1
    for v in f.values():
        d = lcm(d, v.denominator)
    v = [int(d * f[l]) for l in labs]
    names = [''.join(map(str, l)) for l in labs]
    if sym:
        v = v + [-x for x in v]
        names = names + ['-' + n for n in names]
    n = len(v)
    vm = [x % PR for x in v]
    q = [x * x % PR for x in vm]
    S = set(v)
    pairs = [(a, b) for a in range(n) for b in range(a, n)]
    psum = [(vm[a] + vm[b]) % PR for a, b in pairs]
    psq = [(q[a] + q[b]) % PR for a, b in pairs]
    import numpy as np
    bad = []
    # filter modulo a 31-bit prime with numpy, then exact test
    p2 = 2147483629
    w = np.array([x % p2 for x in v], dtype=np.int64)
    w2 = w * w % p2
    ia = np.array([a for a, b in pairs])
    ib = np.array([b for a, b in pairs])
    ps = (w[ia] + w[ib]) % p2
    pq = (w2[ia] + w2[ib]) % p2
    for i in range(n):
        for j in range(i, n):
            for k in range(j, n):
                m = (w[i] + w[j] + w[k] - ps) % p2
                mm = (w2[i] + w2[j] + w2[k] - pq) % p2
                idx = np.nonzero((m * m - mm) % p2 == 0)[0]
                for t in idx:
                    a, b = pairs[t]
                    m0 = v[i] + v[j] + v[k] - v[a] - v[b]
                    q0 = v[i] ** 2 + v[j] ** 2 + v[k] ** 2 - v[a] ** 2 - v[b] ** 2
                    if m0 * m0 == q0 and m0 not in S:
                        bad.append((i, j, k, a, b))
    return bad, names, n


def generic_nonzero(J, tup, n, sym):
    NL = 4 * J + 1
    labs = labels(J)
    res = []
    for _ in range(3):
        f = chain_mod([random.randrange(2, PR) for _ in range(J)], [random.randrange(PR) for _ in range(J)])
        val = [f[l] for l in labs]
        val = val + [(-x) % PR for x in val]
        i, j, k, a, b = tup
        m = (val[i] + val[j] + val[k] - val[a] - val[b]) % PR
        mm = (val[i] ** 2 + val[j] ** 2 + val[k] ** 2 - val[a] ** 2 - val[b] ** 2) % PR
        res.append((m * m - mm) % PR != 0)
    return all(res)


if __name__ == '__main__':
    pts = make_points()
    for (J, R, xi, g), syms in ((pts[0], (True,)), (pts[4], (False, True))):
        f = chain(xi, g, F(1))
        print('point J=%d R=%d, g_r = %s' % (J, R, [str(x) for x in g]))
        for sym in syms:
            bad, names, n = failures(J, f, sym)
            allgen = all(generic_nonzero(J, t, n, sym) for t in bad)
            print('   %s: %d failing five-tuples of (C1); every one of these functions is non-zero at generic points: %s'
                  % ('L u -L' if sym else 'L', len(bad), allgen))
            only_g = sum(all('g' in names[x] or 'a' in names[x] for x in t) for t in bad)
            for t in bad[:6]:
                print('      left %s | right %s' % ([names[x] for x in t[:3]], [names[x] for x in t[3:]]))
        # perturb
        for trial in range(3):
            random.seed(1000 + trial)
            g2 = [x + F(random.randint(-10 ** 6, 10 ** 6), 10 ** 9 + 7) for x in g]
            f2 = chain(xi, g2, F(1))
            ok = all(abs(f2[(k, r)]) <= F(2, R) for r in range(1, J + 1) for k in 'abg')
            ok &= all(f2[('M', j)] > 0 and f2[('M', j)] ** 2 >= 1 + F(j, 2 * R * R) for j in range(J + 1))
            print('   after a perturbation of size <= 10^-3 of g: (1.9) %s; %s' % (ok, A3.closed_mod(J, f2).strip()))
