#!/usr/bin/env python3
"""Small exact checks for Section 5 of CONSTRUCTOR.md (Theorem B).  Rational arithmetic, one core, a few seconds.

A  the telescoping identities of Lemma 5 (h_i, and the Abel summation that gives U + V);
B  the counting step in Lemma 6 (B): if every q-average of v_1,...,v_R has norm < p and R = 2kq, then k functionals of norm <= 1
   cannot have max_j |f_j(v_t)| >= p for all t.  Exhaustive in a small l_infty example, plus an example which shows that
   R = 2k(q-1) is not enough;
C  the budgets: Lemma 9 (e = 2 w_{j+1} < a_j, 0 < b_{j+1} < a_j, nested balls) and 5.5 (c_p < b_n - b_0/2, (5.3), (5.5));
D  (N2) for one family in l_1^5, functionals on a grid: every splitting of a (2,e)-null family has a (1,e)-null part.
"""
import itertools
import random
from fractions import Fraction as Fr

random.seed(7)
rf = lambda a, b, n=1000: Fr(random.randint(int(a * n), int(b * n)), n)


def part_A(trials=300):
    for _ in range(trials):
        n, q, N = random.randint(1, 3), random.randint(1, 5), 6
        vec = lambda: [rf(-3, 3) for _ in range(N)]
        u = [[vec() for _ in range(q + 1)] for _ in range(n)]          # u[i][t], t = 1..q
        z = [[[Fr(0)] * N] + [vec() for _ in range(q)] for _ in range(n)]
        g = [[None] + [[(u[i][t][c] + z[i][t][c] - z[i][t - 1][c]) / q for c in range(N)] for t in range(1, q + 1)] for i in range(n)]
        for i in range(n):
            for c in range(N):
                assert sum(g[i][t][c] for t in range(1, q + 1)) == sum(u[i][t][c] for t in range(1, q + 1)) / q + z[i][q][c] / q
        b = [[rf(-2, 2) for _ in range(q + 1)] + [Fr(0)] for _ in range(n)]
        for c in range(N):
            x = sum(b[i][t] * g[i][t][c] for i in range(n) for t in range(1, q + 1))
            U = sum(b[i][t] * u[i][t][c] for i in range(n) for t in range(1, q + 1))
            V = sum((b[i][t] - b[i][t + 1]) * z[i][t][c] for i in range(n) for t in range(1, q + 1))
            assert q * x == U + V
        for i in range(n):                                             # variation of a truncated sequence is <= v_i
            var = sum(abs(b[i][t] - b[i][t + 1]) for t in range(1, q + 1))
            for m in range(0, q + 1):
                tr = [b[i][t] if 1 <= t <= m else Fr(0) for t in range(q + 2)]
                assert sum(abs(tr[t] - tr[t + 1]) for t in range(1, q + 1)) <= var
                assert all(abs(b[i][t]) <= var for t in range(1, q + 1))
    print("A  identities of Lemma 5: correct in", trials, "random cases")


def part_B():
    # X = l_infty^2, extreme functionals of the dual ball: +-e_1, +-e_2 (enough for |f(v)| >= p by convexity only in one
    # direction, so all functionals on a grid of the l_1 ball are used as well)
    grid = [(Fr(a, 4), Fr(b, 4)) for a in range(-4, 5) for b in range(-4, 5) if abs(a) + abs(b) <= 4]
    cases = 0
    for q, k in [(1, 1), (2, 1), (2, 2), (3, 1)]:
        R = 2 * k * q
        for _ in range(150 if R <= 6 else 60):
            v = [(rf(-1, 1, 8), rf(-1, 1, 8)) for _ in range(R)]
            m = max(max(abs(sum(v[t][c] for t in S)) for c in (0, 1)) / q for S in itertools.combinations(range(R), q))
            p = m + Fr(1, 10 ** 6)
            sets = {frozenset(t for t in range(R) if abs(f[0] * v[t][0] + f[1] * v[t][1]) >= p) for f in grid}
            assert max(len(s) for s in sets) <= 2 * (q - 1)
            for ch in itertools.combinations_with_replacement(list(sets), k):
                assert len(frozenset().union(*ch)) < R
            cases += 1
    # sharpness: k directions, q-1 copies of each sign, p = 1
    for q, k in [(2, 1), (3, 1), (3, 2), (4, 2)]:
        v = [(j, s) for j in range(k) for s in (1, -1) for _ in range(q - 1)]
        assert len(v) == 2 * k * (q - 1)
        worst = max(max(abs(Fr(sum(v[t][1] for t in S if v[t][0] == j), q)) for j in range(k)) for S in itertools.combinations(range(len(v)), q))
        assert worst < 1 and all(any(j == a for j in range(k)) for a, _ in v)
    print("B  counting step of Lemma 6 (B): correct in", cases, "cases; R = 2k(q-1) is not enough (examples)")


def part_C(trials=2000):
    for _ in range(trials):
        w, b = Fr(1), Fr(1)
        xs, ws = [], [w]
        for j in range(12):
            w1 = min(w, b) / 8
            a = b / 2 + b * rf(0.001, 5)
            b1 = (a - b / 2) * rf(0.001, 0.999)
            e = 2 * w1
            assert 0 < b1 < a and 0 < e <= b / 4 < a and w1 <= w / 8
            w, b = w1, b1
            ws.append(w)
        assert all(ws[j] <= Fr(1, 8 ** j) for j in range(len(ws)))
        # 5.5: errors along the trees
        b0, w = rf(0.01, 1), rf(0.01, 1)
        cc = min(b0 / 4, w / 16)
        nodes = [(b0, Fr(0))]                                          # (b_n, bound for ||z_n - x_n||)
        used = Fr(0)
        for p in range(1, 9):
            cp = cc / 2 ** p
            new = []
            for (bn, dn) in nodes[-6:]:
                assert bn >= b0 - used and dn <= b0 - bn
                assert cp < bn - b0 / 2                                 # Lemma 9 may be used with c = c_p
                steps = [rf(0.01, 1) for _ in range(random.randint(1, 5))]
                tot = cp * rf(0.01, 0.999)
                es = [s * tot / sum(steps) for s in steps]
                bb, dd = bn, dn
                for e in es:
                    assert 0 < e < bb
                    bb, dd = bb - e, dd + e
                assert bb > bn - cp and dd <= b0 - bb and sum(es) == bn - bb < cp
                new.append((bb, dd))
            used += cp
            nodes += new
        assert all(d <= cc <= w / 16 for _, d in nodes) and w - 2 * cc >= w * Fr(7, 8)
    print("C  budgets of Lemma 9 and of 5.5: correct in", trials, "random runs")


def part_D():
    # family {(e_i - e_j)/2 : i < j} in l_1^m, functionals f in {-1,0,1}^m (a grid, not all functionals)
    cnt, m, e = 0, 5, Fr(1, 2)
    fam = []
    for i, j in itertools.combinations(range(m), 2):
        v = [Fr(0)] * m
        v[i], v[j] = Fr(1, 2), Fr(-1, 2)
        fam.append(v)
    bad = {frozenset(t for t, u in enumerate(fam) if abs(sum(a * b for a, b in zip(f, u))) > e)
           for f in itertools.product((-1, 0, 1), repeat=m)}
    assert all(len(a | b) < len(fam) for a in bad for b in bad)        # the family is (2,e)-null on the grid
    full = frozenset(range(len(fam)))
    for r in range(len(fam) + 1):
        for I1 in map(frozenset, itertools.combinations(full, r)):
            I2 = full - I1
            assert (I1 and not any(I1 <= s for s in bad)) or (I2 and not any(I2 <= s for s in bad))
            cnt += 1
    print("D  (N2), k_1 = k_2 = 1, all", cnt, "splittings of a (2,1/2)-null family in l_1^5: correct (functionals on a grid)")


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()
