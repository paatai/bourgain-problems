#!/usr/bin/env python3
"""Audit 2: exact check of formula (2.3) (Gaussian integers, no floating point).

R(a)_n is evaluated from the definition (2.1): all (n1,n2,n3,n1',n2') in Lambda_*^5, n is the
completion by the sum condition, the condition on the squares is tested, n may be ANY integer.
Compared with (2.3), and with my own derivation from the Hamiltonian
   H = 2 p1^3 - 3 p1 p2 + (4/3) p3 + 12 sum_r Re(Gamma_r z_{r-1} conj z_r) (nu = 1).
Cases: general (nu=1), even and odd (nu=2).
"""
import random, sys, time
from fractions import Fraction as F
from rational_points import chain_fine, check
from math import lcm

class G:  # Gaussian integers
    __slots__ = ('x', 'y')
    def __init__(s, x, y=0): s.x, s.y = x, y
    def __add__(s, o): return G(s.x + o.x, s.y + o.y)
    def __mul__(s, o):
        if isinstance(o, int): return G(s.x * o, s.y * o)
        return G(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x)
    __rmul__ = lambda s, o: s * o
    def c(s): return G(s.x, -s.y)
    def n2(s): return s.x * s.x + s.y * s.y
    def __eq__(s, o): return s.x == o.x and s.y == o.y
    def __repr__(s): return '(%d%+di)' % (s.x, s.y)

def brute(a):
    keys = sorted(a)
    out = {}
    # group left triples (ordered) by (sum, squares) with their amplitude
    left = {}
    for n1 in keys:
        for n2 in keys:
            w = a[n1] * a[n2]
            for n3 in keys:
                k = (n1 + n2 + n3, n1 * n1 + n2 * n2 + n3 * n3)
                v = w * a[n3]
                left[k] = left[k] + v if k in left else v
    right = [(m1 + m2, m1 * m1 + m2 * m2, a[m1].c() * a[m2].c()) for m1 in keys for m2 in keys]
    for (s, q), v in left.items():
        for s2, q2, w in right:
            n = s - s2
            if n * n == q - q2:
                t = v * w
                out[n] = out[n] + t if n in out else t
    return out

def formula(J, z, B, C, D, a):
    p1 = sum(v.n2() for v in a.values()); p2 = sum(v.n2() ** 2 for v in a.values())
    om = lambda y: 6 * p1 * p1 - 3 * p2 - 6 * p1 * y.n2() + 4 * y.n2() ** 2
    Gam = lambda r: B[r] * C[r] * D[r].c() * D[r].c()
    R = {}
    for j in range(J + 1):
        v = z[j] * om(z[j])
        if j >= 1: v = v + 6 * (Gam(j) * z[j - 1])
        if j < J: v = v + 6 * (Gam(j + 1).c() * z[j + 1])
        R['M', j] = v
    for r in range(1, J + 1):
        com = z[r] * z[r - 1].c() * D[r] * D[r]
        R['a', r] = B[r] * om(B[r]) + 6 * (com * C[r].c())
        R['b', r] = C[r] * om(C[r]) + 6 * (com * B[r].c())
        R['g', r] = D[r] * om(D[r]) + 12 * (z[r].c() * z[r - 1] * B[r] * C[r] * D[r].c())
    return R

if __name__ == '__main__':
    rng = random.Random(5)
    rnd = lambda: G(rng.randint(-9, 9), rng.randint(-9, 9))
    for J, eps_list, reps in ((1, (0, 1, -1), 3), (2, (0, 1, -1), 2), (3, (0, 1), 1)):
        for eps in eps_list:
            for rep in range(reps):
                while True:
                    M, al, be, g = chain_fine(J, 2, rng, 1000)
                    ok19, d, res = check(J, 2, M, al, be, g, eps != 0)
                    if res == 'ok': break
                z = [rnd() for _ in range(J + 1)]
                B = [None] + [rnd() for _ in range(J)]; C = [None] + [rnd() for _ in range(J)]; D = [None] + [rnd() for _ in range(J)]
                idx = {('M', j): int(d * M[j]) for j in range(J + 1)}
                for r in range(1, J + 1):
                    idx['a', r] = int(d * al[r]); idx['b', r] = int(d * be[r]); idx['g', r] = int(d * g[r])
                val = {('M', j): z[j] for j in range(J + 1)}
                for r in range(1, J + 1): val['a', r], val['b', r], val['g', r] = B[r], C[r], D[r]
                a = {idx[k]: val[k] for k in idx}
                if eps:
                    a.update({-idx[k]: val[k] * eps for k in idx})
                R1 = brute(a); R2 = formula(J, z, B, C, D, a)
                good = all(R1[idx[k]] == R2[k] for k in idx)
                if eps: good = good and all(R1[-idx[k]] == R2[k] * eps for k in idx)
                outside = [n for n in R1 if n not in a and not R1[n] == G(0)]
                print('J=%d eps=%+d d has %d digits: formula (2.3) exact: %s, outside Lambda_*: %d' % (J, eps, len(str(d)), good, len(outside)), flush=True)
                assert good and not outside
    print('all exact checks of (2.3) passed')
