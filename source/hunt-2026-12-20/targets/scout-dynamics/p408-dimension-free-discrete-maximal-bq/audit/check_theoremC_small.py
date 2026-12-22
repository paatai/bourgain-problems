"""Auditor's exact tests of the geometric facts used in Theorem C and of remark (a) in Section 1.

Part 1. Random permutation-invariant symmetric polytopes G in R^d, d = 2, 3, 4 (rational vertices, exact gauges):
  t_0 = first radius with span(tG cap Z^d) != 0, t_1 = first radius with span = R^d, computed exactly;
  - span(tG cap Z^d) is one of 0, R1, 1^perp, R^d at every radius <= t_1;
  - if it is 1^perp on [t_0,t_1): e_i - e_j in 2 t_0 G and the fundamental parallelepiped of Z^d cap 1^perp lies in (d-1) t_0 G;
  - e_i - e_j in 2 t_1 G, (1/d)1 in t_1 G, [-1/2,1/2]^d in (3d/2) t_1 G   (convexity: corners suffice).
  Finiteness: t_1 <= ||e_1||_G, and z in tG => |z|_oo <= t max_v |v|_oo.
Part 2. Lattice-point comparison (ii): |R G cap Z^d| <= (2R/R'+1)^d |R' G cap Z^d| on the same bodies, for several R' <= R.
Part 3. Remark (a): the number of different sets t B^q cap Z^d, 0 < t <= T (q, T integers), is at most
  1 + prod_{k<=T} (T^q/k^q + 1), and it does not grow with d any more once d >= T^q.  It is not bounded uniformly in q:
  for 2^q > d the radii 1 <= t < 2 already give the d different sets {x in {-1,0,1}^d : |supp x| <= n}, n = 1..d.
"""
import itertools
import random
import sys
from fractions import Fraction as F
from gmpy2 import mpq
from exactlp import maximize


def rank(vs, d):
    M = [[F(x) for x in v] for v in vs]
    r = 0
    for c in range(d):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == d:
            break
    return r


def body(d, rng):
    kind = rng.randrange(4)
    gens = []
    if kind == 0:                                    # long in direction 1
        gens = [[mpq(rng.randint(3, 9), 2)] * d, [mpq(rng.randint(-3, 3), 7) for _ in range(d)], [mpq(1, 5)] + [mpq(0)] * (d - 1)]
    elif kind == 1:                                  # long in 1^perp
        v = [mpq(rng.randint(-6, 6), 3) for _ in range(d - 1)]
        gens = [v + [-sum(v)], [mpq(1, rng.randint(4, 9))] + [mpq(0)] * (d - 1), [mpq(1), mpq(-1)] + [mpq(0)] * (d - 2)]
    else:
        gens = [[mpq(rng.randint(-8, 8), rng.randint(2, 6)) for _ in range(d)] for _ in range(rng.randint(1, 3))]
        gens.append([mpq(1, 3)] + [mpq(0)] * (d - 1))
    V = set()
    for g in gens:
        for s in itertools.permutations(g):
            V.add(tuple(s))
            V.add(tuple(-x for x in s))
    return sorted(V)


def part1(nr, seed):
    rng = random.Random(seed)
    stats = {}
    for d in (2, 3, 4):
        for _ in range(nr[d]):
            V = body(d, rng)
            one = [1] * len(V)
            g = lambda z: maximize(V, one, list(z))[0]
            e1 = [1] + [0] * (d - 1)
            M0 = max(abs(x) for v in V for x in v)
            tmax = g(e1)
            B = int(tmax * M0)
            if (2 * B + 1) ** d > 40000:
                continue
            G = {}
            for z in itertools.combinations_with_replacement(range(-B, B + 1), d):
                if any(z):
                    neg = tuple(sorted(-x for x in z))
                    G[z] = G[neg] if neg in G else g(z)
            rad = sorted(set(v for v in G.values() if v <= tmax))
            t0 = rad[0]
            t1 = None
            low = None
            for t in rad:
                pts = [p for z, v in G.items() if v <= t for p in set(itertools.permutations(z))]
                rk = rank(pts, d)
                if rk == d:
                    t1 = t
                    break
                if all(len(set(p)) == 1 for p in pts):
                    now = "R1"
                else:
                    assert all(sum(p) == 0 for p in pts) and rk == d - 1, (d, t, rk)
                    now = "1perp"
                assert low in (None, now)
                low = now
            assert t1 is not None
            diff = g([1, -1] + [0] * (d - 2))
            if low == "1perp":
                assert diff <= 2 * t0
                for u in itertools.product((mpq(-1, 2), mpq(1, 2)), repeat=d - 1):
                    assert g(list(u) + [-sum(u)]) <= (d - 1) * t0
            assert diff <= 2 * t1
            assert g([mpq(1, d)] * d) <= t1
            for c in itertools.product((mpq(-1, 2), mpq(1, 2)), repeat=d):
                assert g(c) <= mpq(3 * d, 2) * t1
            # part 2
            for a in (mpq(1, 2), mpq(2, 3), mpq(1)):
                Rp = tmax * a
                cnt = lambda R: 1 + sum(len(set(itertools.permutations(z))) for z, v in G.items() if v <= R)
                for b in (mpq(1), mpq(3, 4), mpq(5, 8)):
                    R = tmax * b
                    if R >= Rp:
                        assert cnt(R) <= (2 * R / Rp + 1) ** d * cnt(Rp)
            stats[(d, low)] = stats.get((d, low), 0) + 1
    print("Theorem C, bodies tested, by (d, span on [t_0,t_1)):", stats, "- no violation")


def part3():
    for q in (1, 2, 3):
        for T in (1, 2, 3):
            bound = F(1)
            for k in range(1, T + 1):
                bound *= F(T ** q, k ** q) + 1
            bound += 1
            counts = []
            for d in (1, 2, 3, 5, 8, T ** q, 2 * T ** q, 5 * T ** q + 7):
                vals = {0}
                for _ in range(min(d, T ** q + 1)):
                    vals |= {v + k ** q for v in vals for k in range(1, T + 1) if v + k ** q <= T ** q}
                counts.append((d, len(vals)))
                assert len(vals) <= bound
            print(f"remark (a): q={q} T={T}: (d, number of different sets) = {counts}, bound {float(bound):.1f}")


def part3b():
    for d, q in ((4, 3), (5, 3), (6, 3), (7, 3)):
        assert 2 ** q > d
        gauge_q = {}
        for x in itertools.product((-1, 0, 1, 2), repeat=d):        # entries of size >= 2 have |x|_q >= 2
            gauge_q[x] = sum(abs(a) ** q for a in x)
        sets = set()
        for v in sorted(set(gauge_q.values())):
            if 1 <= v < 2 ** q:
                S = frozenset(x for x, w in gauge_q.items() if w <= v)
                assert all(max(map(abs, x)) <= 1 for x in S)
                sets.add(S)
        assert len(sets) == d
        print(f"remark (a), not uniform in q: d={d}, q={q}: {len(sets)} different sets t B^q cap Z^d for 1 <= t < 2")


if __name__ == "__main__":
    part1({2: 60, 3: 60, 4: 25}, 5)
    part3()
    part3b()
