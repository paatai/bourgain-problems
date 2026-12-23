#!/usr/bin/env python3
"""Audit of CONSTRUCTOR-frozen-1528.md, Lemma 9 and the matrix s_ji of section 6.1.

Exact integer arithmetic.  Differences to the constructor's script:
 * (R1) is tested for every length l = 1..2q through multisets, with the exceptional entry on either side;
 * the coefficients s_ji are obtained by enumerating ORDERED tuples (n_1..n_{q+1}; n'_1..n'_q) of the sum
       sum_{n_1+..+n_{q+1} = m_j + n'_1+..+n'_q} Z_{n_1}..Z_{n_{q+1}} conj(Z_{n'_1}..Z_{n'_q})
   with exactly one n outside X, and by sorting the result by monomials; only afterwards they are compared with
   (q+1) N_l(C) N_r(C) and with the monomials G_ji * prod I_x;
 * the outside entry is only required to be an integer outside X, nothing is assumed about it.
"""
import itertools, math, random, sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr

def chain(xis):
    M = [Fr(1)]; f = {(0, 0): Fr(0)}
    for j, xi in enumerate(xis, 1):
        a = M[-1] / (xi - 1); b = -M[-1] / xi
        f[(j, 1)] = a; f[(j, 2)] = b
        M.append(M[-1] + a + b)
    D = 1
    for v in list(f.values()) + M:
        D = D * v.denominator // math.gcd(D, v.denominator)
    return D, {l: int(v * D) for l, v in f.items()}, [int(v * D) for v in M], max(abs(v) for v in f.values())

def norderings(c):
    n = math.factorial(sum(c.values()))
    for v in c.values():
        n //= math.factorial(v)
    return n

def check(q, xis, verbose=True):
    D, x, m, L0 = chain(xis)
    lab = sorted(x); J = len(xis)
    X = [x[l] for l in lab]; SX = set(X)
    res = dict(q=q, J=J, D=D, X=X, m=m, L0=L0, ok53=(q + 1) * L0 ** 2 < 1)
    bad = []
    if len(SX) != len(X): bad.append('coincidence in X')
    if any(mm in SX for mm in m): bad.append('m_j in X')
    # (R0)
    for tot in range(1, 2 * q + 2, 2):
        p = (tot + 1) // 2
        sums_r = Counter(sum(c) for c in itertools.combinations_with_replacement(X, p - 1))
        for c in itertools.combinations_with_replacement(X, p):
            if (sum(c) - m[-1]) in sums_r: bad.append(('R0', c)); break
    # (R1)
    nr1 = 0
    for l in range(1, 2 * q + 1):
        left = defaultdict(list)
        for c in itertools.combinations_with_replacement(X, l):
            left[(sum(c), sum(t * t for t in c))].append(c)
        for r in itertools.combinations_with_replacement(X, l - 1):
            sr = sum(r); s2 = sum(t * t for t in r)
            # entry n outside or inside: n = S - sr, n^2 = S2 - s2 ; run over all left multisets
            for (S, S2), cs in left.items():
                n = S - sr
                if n * n == S2 - s2:
                    for c in cs:
                        nr1 += 1
                        if n not in SX or Counter(c) != Counter(r + (n,)):
                            bad.append(('R1', l, c, r, n))
                            if len(bad) > 5: return res, bad, None
    # (R2) and s_ji by ordered tuples
    smat = [[None] * (J + 1) for _ in range(J + 1)]
    for j in range(J + 1):
        table = defaultdict(Counter)   # outside value -> Counter of monomials (left multiset, right multiset)
        two_right = 0
        rights = defaultdict(int)
        for r in itertools.product(X, repeat=q):
            rights[tuple(sorted(r))] += 1
        lefts = defaultdict(int)
        for c in itertools.product(X, repeat=q):
            lefts[tuple(sorted(c))] += 1
        for r, mr in rights.items():
            sr = sum(r) + m[j]; s2 = sum(t * t for t in r) + m[j] ** 2
            for c, mc in lefts.items():
                n = sr - sum(c)
                if n in SX: continue
                if n * n == s2 - sum(t * t for t in c):
                    table[n][(c, r)] += (q + 1) * mr * mc     # q+1 places for the outside entry
        # second outside entry on the right: q+1 left entries in X, q-1 right entries in X
        for c in itertools.combinations_with_replacement(X, q + 1):
            sc = sum(c); s2c = sum(t * t for t in c)
            for r in itertools.combinations_with_replacement(X, q - 1):
                n = sc - m[j] - sum(r)
                if n in SX: continue
                if n * n == s2c - m[j] ** 2 - sum(t * t for t in r): two_right += 1
        if two_right: bad.append(('R2 right', j, two_right))
        for n in table:
            if n not in m: bad.append(('R2 other mode', j, n, list(table[n])[:1]))
        for i in range(J + 1):
            got = table.get(m[i], Counter())
            want = Counter()
            if 2 * abs(i - j) <= q:
                for C in itertools.combinations_with_replacement(X, q - 2 * abs(i - j)):
                    lo, hi = min(i, j), max(i, j)
                    up = []
                    for r in range(lo + 1, hi + 1): up += [x[(r, 1)], x[(r, 2)]]
                    zero = [x[(0, 0)]] * (2 * (hi - lo))
                    lft, rgt = (up, zero) if i < j else (zero, up)
                    a = tuple(sorted(lft + list(C))); b = tuple(sorted(rgt + list(C)))
                    want[(a, b)] += (q + 1) * norderings(Counter(a)) * norderings(Counter(b))
            if got != want: bad.append(('R2/s_ji', j, i, sum(got.values()), sum(want.values())))
            smat[j][i] = sum(got.values())
    res['nR1'] = nr1
    return res, bad, smat

def rational_points(q, J, n, rng, dmax=9):
    out = []
    while len(out) < n:
        xis = []; M = Fr(1); ok = True
        for j in range(J):
            # alpha_j = M/(xi-1) < 1/sqrt(q+1)
            d = rng.randint(1, dmax)
            lo = 1 + float(M) * math.sqrt(q + 1)
            num = rng.randint(int(lo * d) + 1, int(lo * d) + 1 + 6 * d)
            xi = Fr(num, d)
            a = M / (xi - 1); b = -M / xi
            xis.append(xi); M = M + a + b
        D, x, m, L0 = chain(xis)
        if (q + 1) * L0 ** 2 < 1: out.append(xis)
    return out

if __name__ == '__main__':
    rng = random.Random(20261222)
    plan = [(2, 1, 12), (2, 2, 8), (2, 3, 3), (3, 1, 12), (3, 2, 4), (4, 1, 8), (4, 2, 1), (5, 1, 4)]
    if len(sys.argv) > 1: plan = [tuple(map(int, a.split(','))) for a in sys.argv[1:]]
    for q, J, n in plan:
        mats = set(); nbad = 0; ex = []
        for xis in rational_points(q, J, n, rng):
            res, bad, smat = check(q, xis)
            if bad:
                nbad += 1; ex.append((['%s' % t for t in xis], res['X'], res['m'], bad[:3]))
            else:
                mats.add(tuple(map(tuple, smat)))
        print(f'q={q} J={J}: {n} points, exceptional {nbad}, matrices (a_ji): {[list(map(list, a)) for a in mats]}')
        for e in ex: print('   exceptional:', e)
        sys.stdout.flush()
