"""Lemma A, case (a), steps (iii)-(v), and the auditor's second derivation of (2.7).

General statement S(l): let y_1..y_m be elements of an abelian group for which s -> sum s_i y_i is injective on
{0,..,l}^m, let S be a finite set and V a family of j-element subsets J with y(J) = sum_{i in J} y_i in S. Then
   (text)     |V|^l <= C(l j, j)^l |l S| <= (e l)^(j l) |l S|,
   (second)   |V|^l <= l^(j l) |l S|          (Nikolskii + hypercontractivity),
where l S is the l-fold sumset. Checked exactly (integers) for random and for structured families.
Also: sum_s N(s)^2 <= r^(j r) |V|^r, N(s) = number of r-tuples of members of V with multiplicity vector s.
"""
import itertools, random
from collections import Counter
from math import comb
random.seed(7)


def tuples_sum(V, r, m):
    cur = Counter({(0,) * m: 1})
    for _ in range(r):
        nxt = Counter()
        for s, c in cur.items():
            for J in V:
                t = list(s)
                for i in J:
                    t[i] += 1
                nxt[tuple(t)] += c
        cur = nxt
    return cur


def test(V, m, j, l, extra=0):
    base = l + 1
    y = [base ** i for i in range(m)]            # injective on {0..l}^m
    S = {sum(y[i] for i in J) for J in V}
    S |= {random.randrange(base ** m) for _ in range(extra)}
    cur = {0}
    for _ in range(l):
        cur = {a + b for a in cur for b in S}
    lhs = len(V) ** l
    assert lhs <= comb(l * j, j) ** l * len(cur)
    assert lhs <= l ** (j * l) * len(cur)
    N = tuples_sum(V, l, m)
    # injectivity: the number of different multiplicity vectors is the number of sums of members of y(V)
    assert len(N) <= len(cur)
    assert max(N.values()) <= comb(l * j, j) ** l
    en = sum(c * c for c in N.values())
    assert en <= l ** (j * l) * len(V) ** l, (en, l, j, len(V))
    return en / (l ** (j * l) * len(V) ** l), lhs / (l ** (j * l) * len(cur))


worst = [0, 0]
for l in (2, 3):
    for m, j in [(4, 1), (6, 1), (4, 2), (5, 2), (6, 2), (6, 3), (5, 3), (7, 2)]:
        allJ = list(itertools.combinations(range(m), j))
        fams = [allJ] + [random.sample(allJ, random.randint(1, min(len(allJ), 14))) for _ in range(12)]
        if j == 2 and m % 2 == 0:
            fams.append([(2 * i + a, ) + () for i in range(0) for a in (0, 1)] or allJ)
        # product families: one element of each of j blocks
        if m % j == 0 and j > 1:
            b = m // j
            fams.append([tuple(sorted(i * b + c[i] for i in range(j))) for c in itertools.product(range(b), repeat=j)])
        for V in fams:
            if l == 3 and len(V) > 16:
                continue
            a, b = test(V, m, j, l, extra=random.choice((0, 0, 3)))
            worst[0], worst[1] = max(worst[0], a), max(worst[1], b)
print('largest ratio energy/(l^{jl}|V|^l):', worst[0], ' largest ratio |V|^l/(l^{jl}|lS|):', worst[1])
print('ALL OK')
