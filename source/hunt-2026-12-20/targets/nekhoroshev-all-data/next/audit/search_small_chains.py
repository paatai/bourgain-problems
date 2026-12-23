#!/usr/bin/env python3
"""Smallest two-link chains (J=2) for which (R1) (lengths <= 2q) and (R2) hold, found by brute force."""
from fractions import Fraction as Fr
from relations_bruteforce import check, chain
import sys
def cands(dmax, ximax):
    s = set()
    for d in range(1, dmax + 1):
        for n in range(d + 1, ximax * d + 1): s.add(Fr(n, d))
    return sorted(s)
c = cands(4, 9)
L = []
for a in c:
    for b in c:
        D, x, m, L0 = chain([a, b])
        X = list(x.values())
        if len(set(X)) < 5 or set(X) & set(m): continue
        L.append((m[-1], a, b))
L.sort()
for q in (3, 4):
    found = 0
    for mm, a, b in L:
        if mm > 700: break
        res, bad, smat = check(q, [a, b])
        bad2 = [t for t in bad if t[0] != 'R0']
        if not bad2:
            print(f"q={q} xi=({a},{b}) X={res['X']} m={res['m']} (5.3):{res['ok53']} R0 ok: {not bad} matrix {smat}")
            found += 1
            if found >= 6: break
    sys.stdout.flush()
