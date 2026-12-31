"""Auditor's second derivation, key inequality, for families of sets J of DIFFERENT sizes <= a, with a genuine set of
letters H (so that the freeness is used with an error term):

  Gamma = Z^h x Z,  letters h_1..h_h (unit vectors), x_i = (word g_i, base^i), y_i = tau_i x_i + r_i, r_i in D H_0;
  s -> sum s_i y_i is injective on {0..l}^m;  S = a finite set that contains all u_J = sum_{i in J} y_i, J in the family.
  Claim:  |J|^l <= l^(a l) |l S|,  fibre over s: prod_x C(l, s_x) at most, and
          sum_s N(s)^2 = int |F|^(2l) dg  (counted directly in the group), F = sum_J u_J.
"""
import itertools, random
from collections import Counter
from math import comb
random.seed(2026)


def vec_add(u, v):
    return tuple(a + b for a, b in zip(u, v))


cases = 0
worst = 0.0
for rep in range(400):
    l = random.choice((2, 2, 3))
    m = random.randint(3, 7 if l == 2 else 5)
    h = random.randint(1, 4)
    D = random.randint(1, 2)
    base = l + 1
    ys = []
    for i in range(m):
        tau = random.choice((1, -1))
        g = [random.randint(-2, 2) for _ in range(h)]
        r = [0] * h
        for _ in range(D):
            j = random.randrange(h)
            r[j] += random.choice((-1, 0, 1))
        ys.append(tuple(tau * a + b for a, b in zip(g, r)) + (tau * base ** i,))
    # injectivity on {0..l}^m (true because of the last coordinate if all signs agree, so test it)
    seen = {}
    inj = True
    for s in itertools.product(range(l + 1), repeat=m):
        v = tuple(sum(si * y[c] for si, y in zip(s, ys)) for c in range(h + 1))
        if v in seen:
            inj = False
            break
        seen[v] = s
    if not inj:
        continue
    a = random.randint(1, 3)
    allJ = [J for k in range(0, a + 1) for J in itertools.combinations(range(m), k)]
    fam = random.sample(allJ, random.randint(1, min(len(allJ), 20 if l == 2 else 12)))
    zero = (0,) * (h + 1)

    def u(J):
        v = zero
        for i in J:
            v = vec_add(v, ys[i])
        return v
    S = {u(J) for J in fam}
    cur = {zero}
    N = Counter({(0,) * m: 1})
    G = Counter({zero: 1})                     # coefficients of F^l, computed in the group
    for _ in range(l):
        cur = {vec_add(p, q) for p in cur for q in S}
        N2, G2 = Counter(), Counter()
        for s, c in N.items():
            for J in fam:
                t = list(s)
                for i in J:
                    t[i] += 1
                N2[tuple(t)] += c
        for g0, c in G.items():
            for J in fam:
                G2[vec_add(g0, u(J))] += c
        N, G = N2, G2
    for s, c in N.items():
        b = 1
        for si in s:
            b *= comb(l, si)
        assert c <= b <= l ** sum(s) <= l ** (a * l)
    assert sum(c * c for c in N.values()) == sum(c * c for c in G.values())
    assert sum(c * c for c in N.values()) <= l ** (a * l) * len(fam) ** l
    assert len(fam) ** l <= l ** (a * l) * len(cur)
    assert set(G) <= cur
    worst = max(worst, len(fam) ** l / (l ** (a * l) * len(cur)))
    cases += 1
print(cases, 'cases, largest |J|^l / (l^(a l) |l S|) =', round(worst, 4))
# constants of the second derivation
import math
assert math.sqrt(16 / 15) / 150 < 1 / 120
assert 2.7 / 4 < math.log(2)
print('ALL OK')
