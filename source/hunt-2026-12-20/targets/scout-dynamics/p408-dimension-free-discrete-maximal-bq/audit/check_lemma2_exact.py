"""Auditor's exact check of Lemma 2 and of the counting in Theorem B (rational arithmetic only).

K = conv( U  u  U_{s=1..r} +- t_s^{-1} Delta_s ),  t_s = 1 + (s-1)/r,  U = {} or U = (1/2)[-1,1]^d.
Gauge ||z||_K = max { y.z : y.v <= 1 for all vertices v }, solved exactly (exactlp.py; every value is
certified there by a primal and a dual solution).

Why finitely many z suffice: every vertex of K lies in [-1,1]^d (asserted below), so t K is contained in
[-t,t]^d and for t <= t_r < 2 only z in {-1,0,1}^d can lie in t K.  Vectors with entries +-2, +-3 are run
as a control only.  K is invariant under permutations, so sorted z suffice.

Part A: full d-dimensional LP, no use of symmetry of y (d <= 6, all 1 <= r <= d); entries in {-3..3} for d <= 5, {-2..2} for d = 6.
Part B: LP reduced by averaging y over the stabiliser of z (3 variables), d <= 16, all 1 <= r <= d.
Part C: |t_s K cap Z^d| = 1 + 2 sum_{j<=s} C(d,j) <= 5 C(d,s) for s <= (d+1)/3, integers, d <= 600.
"""
import itertools
import sys
import time
from math import comb
from gmpy2 import mpq
from exactlp import maximize


def radii(r):
    return [None] + [1 + mpq(s - 1, r) for s in range(1, r + 1)]


def vertices(d, r, cube):
    t = radii(r)
    V = []
    for s in range(1, r + 1):
        for S in itertools.combinations(range(d), s):
            v = [mpq(0)] * d
            for i in S:
                v[i] = 1 / t[s]
            V.append(v)
            V.append([-x for x in v])
    if cube:
        for e in itertools.product((mpq(1, 2), mpq(-1, 2)), repeat=d):
            V.append(list(e))
    assert all(abs(x) <= 1 for v in V for x in v)
    return t, V


def expected(z, s):
    """is z in {0} u {+-1_S : 1 <= |S| <= s} ?"""
    st = set(z)
    return st <= {0} or ((st <= {0, 1} or st <= {0, -1}) and sum(map(abs, z)) <= s)


def partA(dmin, dmax, M):
    for d in range(dmin, dmax + 1):
        for r in range(1, d + 1):
            for cube in (False, True):
                t, V = vertices(d, r, cube)
                n = 0
                mingap = None
                for z in itertools.combinations_with_replacement(range(-M, M + 1), d):
                    if not any(z):
                        continue
                    g = maximize(V, [1] * len(V), z)[0]
                    n += 1
                    for s in range(1, r + 1):
                        assert (g <= t[s]) == expected(z, s), (d, r, cube, z, g)
                    if expected(z, r):
                        assert g == t[sum(map(abs, z))]
                    else:
                        gap = g / t[r]
                        mingap = gap if mingap is None else min(mingap, gap)
                print(f"A d={d} r={r} U={'cube/2' if cube else 'empty'}: {n} sorted vectors in "
                      f"{{-{M}..{M}}}^d, all as in Lemma 2; min gauge/t_r of excluded vectors = {mingap}", flush=True)


def red_gauge(d, r, cube, a, b):
    """z = (1^a, (-1)^b, 0^c); y = (alpha^a, beta^b, gamma^c)."""
    c = d - a - b
    t = radii(r)
    rows, rhs = set(), []
    for s in range(1, r + 1):
        for i in range(min(a, s) + 1):
            for j in range(min(b, s - i) + 1):
                k = s - i - j
                if k <= c:
                    for sg in (1, -1):
                        rows.add((sg * i / t[s] if i else mpq(0), sg * j / t[s] if j else mpq(0),
                                  sg * k / t[s] if k else mpq(0)))
    if cube:
        for e in itertools.product((1, -1), repeat=3):
            rows.add((mpq(e[0] * a, 2), mpq(e[1] * b, 2), mpq(e[2] * c, 2)))
    rows = sorted(rows)
    return maximize(rows, [1] * len(rows), (a, -b, 0))[0], t


def partB(dmax):
    for d in range(2, dmax + 1):
        n = 0
        for r in range(1, d + 1):
            for cube in (False, True):
                for a in range(0, d + 1):
                    for b in range(0, min(a, d - a) + 1):   # z -> -z symmetry
                        if a + b == 0:
                            continue
                        g, t = red_gauge(d, r, cube, a, b)
                        n += 1
                        if b == 0 and a <= r:
                            assert g == t[a]
                        else:
                            assert g > t[r], (d, r, cube, a, b, g)
                            if b > 0:
                                assert g >= 2
        print(f"B d={d}: {n} pairs (type of z, body), all 1<=r<=d, both U: as in Lemma 2", flush=True)


def partC(dmax):
    worst = mpq(1)
    beyond = []
    for d in range(2, dmax + 1):
        tot = 1
        first_fail = None
        for s in range(1, d + 1):
            tot += 2 * comb(d, s)
            ok = 5 * comb(d, s) >= tot
            if s <= (d + 1) // 3:
                assert ok, (d, s)
                worst = min(worst, mpq(comb(d, s), tot))
            elif not ok and first_fail is None:
                first_fail = s
        beyond.append((d, first_fail))
    print(f"C d<={dmax}: C(d,s)/|t_sK cap Z^d| >= 1/5 for all s <= (d+1)/3; worst ratio {float(worst):.6f}")
    print("C first s for which the ratio drops below 1/5:", [x for x in beyond if x[0] in (2, 5, 8, 11, 30, 100, 300, 600)])


if __name__ == "__main__":
    t0 = time.time()
    partC(600)
    partA(2, 5, 3)
    partA(6, 6, 2)
    partB(16)
    print(f"time {time.time()-t0:.0f}s")
