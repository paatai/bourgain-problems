#!/usr/bin/env python3
"""Audit 2: exact check of Lemma 4 and Lemma 5 at actual rational points NEAR the base point
g_r = 0, xi_r = 1 + R M_{r-1}  (the points used in section 4 of the claim).

Everything in exact integers (python big ints).  (1.3), (1.9), closedness (C1) and the list of
relations (C2) are tested by brute force over all multisets.
"""
import itertools, random, sys, time
from fractions import Fraction as F
from math import lcm, isqrt

def chain_fine(J, R, rng, den):
    """base point plus a random rational perturbation of relative size about 1/20,
    with numerators and denominators of size den (never exactly the base point)"""
    M = [F(1)]; al = [None]; be = [None]; g = [None]
    for r in range(1, J + 1):
        gr = F(rng.choice([-1, 1]) * rng.randint(1, den), rng.randint(den, 4 * den) * 4 * R)
        xi = F(1) + R * M[-1] * (1 + F(rng.choice([-1, 1]) * rng.randint(1, den), 20 * rng.randint(den, 2 * den)))
        xi = xi.limit_denominator(20 * den)
        assert xi > 1
        P = M[-1] - gr
        a = P / (xi - 1); b = -P / xi
        al.append(gr + a); be.append(gr + b); g.append(gr); M.append(M[-1] + a + b)
    return M, al, be, g

def chain(J, R, rng, den):
    """random rational perturbation of the base point, denominators at most den"""
    M = [F(1)]; al = [None]; be = [None]; g = [None]
    for r in range(1, J + 1):
        gr = F(rng.randint(-den, den), rng.randint(den, 4 * den) * 4 * R)
        xi0 = 1 + R * M[-1]
        # a rational close to xi0
        q = rng.randint(den // 2, den)
        xi = F(round(xi0 * q) + rng.choice([-1, 0, 1]), q)
        assert xi > 1
        P = M[-1] - gr
        a = P / (xi - 1); b = -P / xi
        al.append(gr + a); be.append(gr + b); g.append(gr); M.append(M[-1] + a + b)
    return M, al, be, g

def check(J, R, M, al, be, g, sym):
    ok19 = all(abs(x) <= F(2, R) for x in al[1:] + be[1:] + g[1:]) and all(M[j] > 0 and M[j] ** 2 >= 1 + F(j, 2 * R * R) for j in range(J + 1))
    for r in range(1, J + 1):
        assert M[r] + 2 * g[r] == M[r - 1] + al[r] + be[r]
        assert M[r] ** 2 + 2 * g[r] ** 2 == M[r - 1] ** 2 + al[r] ** 2 + be[r] ** 2
    d = 1
    for x in M + al[1:] + be[1:] + g[1:]:
        d = lcm(d, x.denominator)
    names = {}
    vals = []
    for j in range(J + 1): vals.append((int(M[j] * d), ('M', j)))
    for r in range(1, J + 1):
        vals += [(int(al[r] * d), ('a', r)), (int(be[r] * d), ('b', r)), (int(g[r] * d), ('g', r))]
    base = [v for v, _ in vals]
    if len(set(base + [-v for v in base])) != 2 * len(base):
        return ok19, d, 'degenerate point (two modes coincide up to sign, or a mode is 0)'
    lam = {v: (nm, 1) for v, nm in vals}
    if sym:
        for v, nm in vals: lam[-v] = (nm, -1)
    L = sorted(lam)
    n = len(L)
    pairs = [(x + y, x * x + y * y, x, y) for i, x in enumerate(L) for y in L[i:]]
    triples = [(x + y + z, x * x + y * y + z * z, x, y, z) for i, x in enumerate(L) for j, y in enumerate(L[i:], i) for z in L[j:]]
    hits = 0
    for s, q, x, y, z in triples:
        for s2, q2, u, v in pairs:
            S = s - s2
            if S * S == q - q2:
                hits += 1
                if S not in lam:
                    return ok19, d, 'C1 violated: %s %s' % ([lam[t] for t in (x, y, z)], [lam[t] for t in (u, v)])
    byk = {}
    for t in triples: byk.setdefault(t[:2], []).append(t[2:])
    nontriv = []
    for k, lst in byk.items():
        for A, B in itertools.combinations(lst, 2): nontriv.append((A, B))
    exp = set()
    for r in range(1, J + 1):
        for th in ((1, -1) if sym else (1,)):
            A = tuple(sorted(th * int(x * d) for x in (M[r], g[r], g[r]))); B = tuple(sorted(th * int(x * d) for x in (M[r - 1], al[r], be[r])))
            exp.add(frozenset((A, B)))
    got = set(frozenset((tuple(sorted(A)), tuple(sorted(B)))) for A, B in nontriv)
    if got != exp:
        return ok19, d, 'C2 violated: %s' % [[lam[t] for t in A] + ['='] + [lam[t] for t in B] for A, B in nontriv if frozenset((tuple(sorted(A)), tuple(sorted(B)))) not in exp][:3]
    assert hits == n * n * (n + 1) // 2 + 5 * len(exp)
    return ok19, d, 'ok'

if __name__ == '__main__':
    fine = len(sys.argv) > 1 and sys.argv[1] == 'fine'
    if fine: chain = chain_fine
    rng = random.Random(20261222)
    t0 = time.time()
    summary = {}
    for J, tries in ((1, 60), (2, 60), (3, 40), (4, 12), (5, 4)):
        for R in (1, 2, 3, 5):
            for den in (6, 40, 1000):
                for _ in range(max(1, tries // 12)):
                    pt = chain(J, R, rng, den)
                    for sym in (False, True):
                        if J == 5 and sym and den != 40: continue
                        ok19, d, res = check(J, R, *pt, sym)
                        key = (J, R, den, sym)
                        s = summary.setdefault(key, [0, 0, 0, []])
                        s[0] += 1; s[1] += ok19; s[2] += (res == 'ok')
                        if res != 'ok': s[3].append(res)
        print('J=%d done, %.0f s' % (J, time.time() - t0), flush=True)
    tot = [0, 0, 0]
    for key, s in summary.items():
        for i in range(3): tot[i] += s[i]
        if s[3] or s[1] < s[0]:
            print('J=%d R=%d den=%d sym=%s: points %d, (1.9) holds %d, (C1)+(C2) hold %d' % (*key, *s[:3]), s[3][:2])
    print('total: points %d, (1.9) holds at %d, (C1)+(C2) hold at %d' % tuple(tot))
