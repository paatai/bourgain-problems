"""Sanity check (exact integers, not used in the proofs) for the lemma on pair creation in GROWTH-2.md.
For every configuration (x; y1,y2,y3) of signed labels, x not among the y's, F = 2Q - S^2 with S = y1+y2+y3-x,
Q = y1^2+y2^2+y3^2-x^2 is evaluated at random points with very large independent variables D, u_r, t_r.
If F is a perfect square at all points, it is (almost surely) a square identically; then both roots (S +- h)/2 must be in Lambda_*.
Also tested: with opposite signs F is never a perfect square at any of the points."""
import random, math, sys, time
from itertools import combinations_with_replacement as cwr
rnd = random.Random(11)
def chain(J, B):
    D = rnd.randrange(B, 2 * B)
    lab = {('M', 0): D}; m = D
    for r in range(1, J + 1):
        u, t = rnd.randrange(B, 2 * B), rnd.randrange(B, 2 * B)
        lab[('a', r)] = m + u * u - t * t; lab[('b', r)] = m - t * t - 2 * u * t; lab[('g', r)] = m - t * t - u * t
        m += u * u; lab[('M', r)] = m
    return lab
def root(n):
    if n < 0: return None
    h = math.isqrt(n)
    return h if h * h == n else None
NP = 3
for J in (1, 2, 3, 4):
    for sym in (False, True):
        t0 = time.time()
        pts = [chain(J, 10 ** 15) for _ in range(NP)]
        labs = list(pts[0]); signs = (1, -1) if sym else (1,)
        keys = [(l, s) for l in labs for s in signs]
        vals = [{(l, s): s * p[l] for (l, s) in keys} for p in pts]
        sets = [set(v.values()) for v in vals]
        nconf = ident = once = bad = mixed = 0
        for x in keys:
            for ys in cwr(keys, 3):
                if x in ys: continue
                nconf += 1; hit = 0; inside = True
                for v, L in zip(vals, sets):
                    S = v[ys[0]] + v[ys[1]] + v[ys[2]] - v[x]
                    Q = v[ys[0]] ** 2 + v[ys[1]] ** 2 + v[ys[2]] ** 2 - v[x] ** 2
                    h = root(2 * Q - S * S)
                    if h is None: break
                    hit += 1
                    n, n2 = (S + h) / 2 if (S + h) % 2 else (S + h) // 2, (S - h) / 2 if (S - h) % 2 else (S - h) // 2
                    inside &= (n in L) and (n2 in L)
                same = len({s for (_, s) in ys} | {x[1]}) == 1
                if hit == NP:
                    ident += 1; bad += not inside; mixed += not same
                elif hit: once += 1
        print(f"J={J} {'sym' if sym else 'gen'}: configurations {nconf}, F a square at all {NP} points: {ident}"
              f" (with a root outside: {bad}, with mixed signs: {mixed}), at some but not all points: {once}   [{time.time()-t0:.0f} s]", flush=True)
