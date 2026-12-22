#!/usr/bin/env python3
"""Audit 2: smallest INTEGER chains with J = 1, 2, 3 (own search, not from the claim), closed in the
sense (C1), and with only the wanted relations (C2).  They are used in the direct PDE test.

One step: M' + 2g = M + al + be and M'^2 + 2 g^2 = M^2 + al^2 + be^2.  With a = al-g, b = be-g,
p = M-g this is (a+p)(b+p) = p^2, so all integer solutions come from the divisors of p^2.
"""
import itertools, sys

def steps(M, bound):
    out = []
    for g in range(-bound, bound + 1):
        p = M - g
        if p == 0: continue
        q = p * p
        for e in range(1, q + 1):
            if q % e: continue
            for s in (1, -1):
                a = -p + s * e; b = -p + s * (q // e)
                if a < b: continue
                al, be, M2 = g + a, g + b, M + a + b
                if max(abs(al), abs(be), abs(M2)) <= bound and len({M, M2, al, be, g}) == 5:
                    out.append((M2, al, be, g))
    return out

def closed(modes, rels, sym):
    L = sorted(set(modes) | (set(-m for m in modes) if sym else set()))
    if sym and (0 in L or len(L) != 2 * len(modes)): return False
    S = set(L)
    pairs = [(x + y, x * x + y * y) for i, x in enumerate(L) for y in L[i:]]
    byk = {}
    for i, x in enumerate(L):
        for j in range(i, len(L)):
            y = L[j]
            for z in L[j:]:
                s, q = x + y + z, x * x + y * y + z * z
                byk.setdefault((s, q), []).append((x, y, z))
    for (s, q) in byk:
        for s2, q2 in pairs:
            n = s - s2
            if n * n == q - q2 and n not in S: return False
    exp = set()
    for (M0, M1, al, be, g) in rels:
        for th in ((1, -1) if sym else (1,)):
            exp.add(frozenset((tuple(sorted((th * M1, th * g, th * g))), tuple(sorted((th * M0, th * al, th * be))))))
    got = set()
    for lst in byk.values():
        for A, B in itertools.combinations(lst, 2): got.add(frozenset((A, B)))
    return got == exp

def search(J, bound, sym, increasing=True, lowmax=None):
    res = []
    for M0 in range(1, bound + 1):
        def rec(M, modes, rels, r):
            if r == J:
                if closed(modes, rels, sym): res.append((max(abs(m) for m in modes), M0, rels))
                return
            for M2, al, be, g in steps(M, bound):
                if increasing and M2 <= M: continue
                if lowmax is not None and max(abs(al), abs(be), abs(g)) > lowmax * M0: continue
                new = [M2, al, be, g]
                if set(new) & set(modes): continue
                if sym and set(-x for x in new) & set(modes + new): continue
                rec(M2, modes + new, rels + [(M, M2, al, be, g)], r + 1)
        rec(M0, [M0], [], 0)
    res.sort(key=lambda t: (t[0], -max(r[1] for r in t[2]) / t[1]))
    return res

if __name__ == '__main__':
    for J, sym, b, low in ((1, False, 9, 1), (1, True, 12, 1), (2, False, 16, 1), (2, True, 22, 1), (3, False, 26, 1)):
        r = search(J, b, sym, True, low)
        print('J=%d sym=%s bound %d: %d chains' % (J, sym, b, len(r)))
        for t in r[:4]: print('   max |mode| %d, (M_{r-1}, M_r, alpha_r, beta_r, g_r):' % t[0], t[2])
        sys.stdout.flush()
