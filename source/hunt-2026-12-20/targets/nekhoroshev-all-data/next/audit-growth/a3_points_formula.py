#!/usr/bin/env python3
"""Audit script a3.
 (P) Lemma 5: explicit rational points near the base point (g_r small, distinct), exact check of (1.9),
     then a rigorous exhaustive check of (C1),(C2) at that point: the values f_l are reduced modulo
     p=2^61-1 (denominators are units), and ALL five-tuples are tested mod p.  Exact zeros are zeros mod p,
     so 'no failure mod p' is a proof for this point (uses a2_relations.cpp through a small wrapper 'pt').
 (F) formula (2.3): brute-force evaluation of definition (2.1) over Z (all left triples and right pairs of
     the support, every resulting n in Z), exact Gaussian integers, J=1,2,3, general / even / odd data.
"""
import itertools
import random
import subprocess
import sys
from collections import defaultdict
from fractions import Fraction as F
from math import lcm

from a1_identities import chain, labels

random.seed(77)
PR = 2 ** 61 - 1


# ---------- exact Gaussian integers as pairs ----------
def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gconj(a):
    return (a[0], -a[1])


def gsc(k, a):
    return (k * a[0], k * a[1])


def abs2(a):
    return a[0] * a[0] + a[1] * a[1]


def brute_R(amp):
    """amp: dict n -> Gaussian integer.  returns dict n -> R(a)_n by definition (2.1)."""
    S = sorted(amp)
    left = defaultdict(lambda: (0, 0))
    for tr in itertools.product(S, repeat=3):
        v = gmul(gmul(amp[tr[0]], amp[tr[1]]), amp[tr[2]])
        key = (sum(tr), sum(t * t for t in tr))
        left[key] = gadd(left[key], v)
    right = defaultdict(lambda: (0, 0))
    for pr in itertools.product(S, repeat=2):
        v = gmul(gconj(amp[pr[0]]), gconj(amp[pr[1]]))
        key = (sum(pr), sum(t * t for t in pr))
        right[key] = gadd(right[key], v)
    out = defaultdict(lambda: (0, 0))
    for (s1, q1), v in left.items():
        for (s2, q2), w in right.items():
            n = s1 - s2
            if n * n == q1 - q2:
                out[n] = gadd(out[n], gmul(v, w))
    return {n: v for n, v in out.items() if v != (0, 0)}


def formula_R(J, f, d, amp, nu):
    """right hand side of (2.3)"""
    A = lambda lab: amp[d * f[lab]]
    p1 = sum(abs2(v) for v in amp.values())
    p2 = sum(abs2(v) ** 2 for v in amp.values())
    om = lambda y: 6 * p1 * p1 - 3 * p2 - 6 * p1 * abs2(y) + 4 * abs2(y) ** 2
    z = {j: A(('M', j)) for j in range(J + 1)}
    z[-1] = z[J + 1] = (0, 0)
    B = {r: A(('a', r)) for r in range(1, J + 1)}
    C = {r: A(('b', r)) for r in range(1, J + 1)}
    D = {r: A(('g', r)) for r in range(1, J + 1)}
    G = {0: (0, 0), J + 1: (0, 0)}
    for r in range(1, J + 1):
        G[r] = gmul(gmul(B[r], C[r]), gmul(gconj(D[r]), gconj(D[r])))
    out = {}
    for j in range(J + 1):
        out[('M', j)] = gadd(gsc(om(z[j]), z[j]), gadd(gsc(6, gmul(G[j], z[j - 1])), gsc(6, gmul(gconj(G[j + 1]), z[j + 1]))))
    for r in range(1, J + 1):
        zz = gmul(z[r], gconj(z[r - 1]))
        DD = gmul(D[r], D[r])
        out[('a', r)] = gadd(gsc(om(B[r]), B[r]), gsc(6, gmul(gmul(zz, DD), gconj(C[r]))))
        out[('b', r)] = gadd(gsc(om(C[r]), C[r]), gsc(6, gmul(gmul(zz, DD), gconj(B[r]))))
        out[('g', r)] = gadd(gsc(om(D[r]), D[r]), gsc(12, gmul(gmul(gconj(zz), gmul(B[r], C[r])), gconj(D[r]))))
    return out


def small_point(J):
    while True:
        xi = [1 + F(random.randint(1, 5), random.randint(1, 3)) for _ in range(J)]
        g = [F(random.randint(-5, 5), random.randint(1, 3)) for _ in range(J)]
        try:
            f = chain(xi, g, F(1))
        except ZeroDivisionError:
            continue
        d = 1
        for v in f.values():
            d = lcm(d, v.denominator)
        fi = {k: v for k, v in f.items()}
        vals = [int(d * v) for v in fi.values()]
        if len(set(vals + [-v for v in vals])) != 2 * len(vals):
            continue
        return fi, d


def closed_mod(J, f):
    """rigorous (C1),(C2) test at the rational point f (dict label->Fraction)."""
    line = str(J) + ' ' + ' '.join(str(f[l].numerator % PR * pow(f[l].denominator, -1, PR) % PR) for l in labels(J))
    r = subprocess.run(['/tmp/a2_pt'], input=line + '\n', capture_output=True, text=True)
    return r.stdout


def part_F():
    for J, ntest in ((1, 6), (2, 6), (3, 2)):
        done = 0
        tries = 0
        while done < ntest:
            f, d = small_point(J)
            tries += 1
            res = closed_mod(J, f)
            if 'OKSYM' not in res:
                continue
            done += 1
            for nu, eps in ((1, 0), (2, 1), (2, -1)):
                amp = {}
                for l in labels(J):
                    v = (random.randint(-9, 9), random.randint(-9, 9))
                    if v == (0, 0):
                        v = (1, 2)
                    n = int(d * f[l])
                    amp[n] = v
                    if nu == 2:
                        amp[-n] = gsc(eps, v)
                R = brute_R(amp)
                S = set(amp)
                outside = [n for n in R if n not in S]
                Fm = formula_R(J, f, d, amp, nu)
                bad = [l for l in labels(J) if R.get(int(d * f[l]), (0, 0)) != Fm[l]]
                sym = all(R.get(-n, (0, 0)) == gsc(eps, R.get(n, (0, 0))) for n in S) if nu == 2 else True
                print('(F) J=%d d=%d nu=%d eps=%+d: outside support: %d, (2.3) exact mismatches: %d of %d, R(a) keeps the symmetry: %s'
                      % (J, d, nu, eps, len(outside), len(bad), len(labels(J)), sym))
                sys.stdout.flush()
        print('    (points tried for J=%d: %d)' % (J, tries))


def part_P():
    for J, R, den in ((5, 1, 10 ** 3), (5, 2, 10 ** 3), (6, 3, 10 ** 4), (8, 2, 10 ** 4), (10, 2, 10 ** 4)):
        # xi_r: rational close to 1+R*M_{r-1}; g_r: small distinct rationals
        M = F(1)
        xi, g = [], []
        for r in range(1, J + 1):
            x = F(round((1 + R * M) * den) + random.randint(-3, 3), den)
            gg = F(random.randint(-30, 30), 97 * R * (r + 3))
            P = M - gg
            xi.append(x)
            g.append(gg)
            M = M + P / (x - 1) - P / x
        f = chain(xi, g, F(1))
        ok = all(x > 1 for x in xi)
        ok &= all(abs(f[(k, r)]) <= F(2, R) for r in range(1, J + 1) for k in 'abg')
        ok &= all(f[('M', j)] > 0 and f[('M', j)] ** 2 >= 1 + F(j, 2 * R * R) for j in range(J + 1))
        d = 1
        for v in f.values():
            d = lcm(d, v.denominator)
        res = closed_mod(J, f)
        print('(P) J=%d R=%d: (1.9) and xi>1 exactly: %s; denominator d has %d digits; M_J=%.4f; %s'
              % (J, R, ok, len(str(d)), float(f[('M', J)]), res.strip()))
        sys.stdout.flush()


if __name__ == '__main__':
    part_P()
    part_F()
