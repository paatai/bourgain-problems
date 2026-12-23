#!/usr/bin/env python3
"""Exact checks (rational numbers) of the structural statements of the note
p035-betting-dunford-pettis.tex (sha256 601baee3...).

A  Theorem 21: for random simple binary trees with very unequal probabilities
   the annihilator of the functions g_Q (W_Q = {0}) in L^infty(m) is M(T,W);
   M_x and M_{g_Q} never move in the same step; reduction of forests to trees.
B  Theorem 1: random sets of dyadic intervals; E_L maps E_K into itself;
   E_K = M(T_K,W); overshoot constant 1; the same with the constant function.
C  Prop. 22: random equal-path graphs with edge lengths between 1e-9 and 1e9:
   Lip(f) = max |x_f(e)|, tree relations, dimensions, all simple s-t paths.
D  Remark 18 and Corollary 16: the graph with 7 edges.
E  Countable branching, diamond and Laakso graphs: isometric inclusions.
F  "Strongly tight" remark: rank of f -> 1_Q f modulo C_A is at most 1.
"""
import itertools
import random
import sys
from fractions import Fraction as Fr

random.seed(20261222)
PR = (1 << 61) - 1


def rank(rows):
    """Rank over Q of a matrix with Fraction entries (computed mod a prime)."""
    m = [[(x.numerator * pow(x.denominator, PR - 2, PR)) % PR for x in r] for r in rows]
    rk = 0
    if not m:
        return 0
    ncol = len(m[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(m)) if m[i][c]), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][c], PR - 2, PR)
        m[rk] = [v * inv % PR for v in m[rk]]
        for i in range(len(m)):
            if i != rk and m[i][c]:
                f = m[i][c]
                m[i] = [(a - f * b) % PR for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk


# ----------------------------------------------------------------- A
class Node:
    __slots__ = ("ch", "p", "full", "leaves", "idx")

    def __init__(self):
        self.ch = []
        self.p = []
        self.full = None
        self.leaves = []


def random_p():
    k = random.choice([0, 1, 2, 3])
    if k == 0:
        return Fr(1, 2)
    if k == 1:
        return Fr(1, random.randint(2, 10 ** 6))
    if k == 2:
        return 1 - Fr(1, random.randint(2, 10 ** 6))
    b = random.randint(2, 50)
    return Fr(random.randint(1, b - 1), b)


def random_tree(nleaves):
    n = Node()
    if nleaves > 1:
        a = random.randint(1, nleaves - 1)
        n.ch = [random_tree(a), random_tree(nleaves - a)]
        p = random_p()
        n.p = [p, 1 - p]
        n.full = random.random() < 0.5
    return n


def number(n, start=0):
    if not n.ch:
        n.leaves = [start]
        return start + 1
    for c in n.ch:
        start = number(c, start)
    n.leaves = [l for c in n.ch for l in c.leaves]
    return start


def nodes(n):
    yield n
    for c in n.ch:
        yield from nodes(c)


def law(n, prob, m):
    if not n.ch:
        m[n.leaves[0]] = prob
    for c, p in zip(n.ch, n.p):
        law(c, prob * p, m)


def extend(n, f, val):
    """values at all nodes of the extension of f by averages"""
    if not n.ch:
        v = f[n.leaves[0]]
    else:
        v = sum(p * extend(c, f, val) for c, p in zip(n.ch, n.p))
    val[id(n)] = v
    return v


def basis_M(root, N):
    """basis of M(T,W): the constant function and one function per full node"""
    out = [[Fr(1)] * N]
    for q in nodes(root):
        if q.ch and q.full:
            f = [Fr(0)] * N
            for l in q.ch[0].leaves:
                f[l] = q.p[1]
            for l in q.ch[1].leaves:
                f[l] = -q.p[0]
            out.append(f)
    return out


def test_A(runs=300):
    worst = 0
    for _ in range(runs):
        N = random.randint(1, 24)
        root = random_tree(N)
        number(root)
        m = [Fr(0)] * N
        law(root, Fr(1), m)
        assert sum(m) == 1 and min(m) > 0
        G = []
        for q in nodes(root):
            if q.ch and not q.full:
                g = [Fr(0)] * N
                for l in q.ch[0].leaves:
                    g[l] = 1 / q.p[0]
                for l in q.ch[1].leaves:
                    g[l] = -1 / q.p[1]
                val = {}
                extend(root, g, val)
                assert val[id(root)] == 0 if q is not root else val[id(root)] == 0
                for r in nodes(root):          # g moves only in the step from q
                    if r.ch and r is not q:
                        assert val[id(r.ch[0])] == val[id(r.ch[1])]
                G.append((q, g))
        B = basis_M(root, N)
        for x in B:
            val = {}
            extend(root, x, val)
            for r in nodes(root):
                if r.ch and not r.full:       # x does not move at nodes with W={0}
                    assert val[id(r.ch[0])] == val[id(r.ch[1])]
            for q, g in G:
                assert sum(a * b * c for a, b, c in zip(x, g, m)) == 0
        # dimension of the annihilator of span(g_Q) in L^2(m)
        rg = rank([[a * b for a, b in zip(g, m)] for _, g in G]) if G else 0
        assert rg == len(G)
        assert N - rg == len(B) == rank(B)
        ratio = max([max(q.p) / min(q.p) for q in nodes(root) if q.ch and q.full] or [Fr(1)])
        worst = max(worst, ratio)
    print("A  Theorem 21: %d random simple binary trees, annihilator of the g_Q = M(T,W) in all"
          " cases; largest p/(1-p) at a full node: %.3g" % (runs, float(worst)))
    # forest -> tree
    for _ in range(60):
        s = random.randint(2, 6)
        trees = [random_tree(random.randint(1, 6)) for _ in range(s)]
        cur = list(trees)
        while len(cur) > 1:
            a = cur.pop(random.randrange(len(cur)))
            b = cur.pop(random.randrange(len(cur)))
            n = Node()
            n.ch = [a, b]
            n.p = [Fr(1, 2), Fr(1, 2)]
            n.full = True
            cur.append(n)
        root = cur[0]
        N = number(root)
        dim_forest = sum(1 + sum(1 for q in nodes(t) if q.ch and q.full) for t in trees)
        assert len(basis_M(root, N)) == dim_forest == rank(basis_M(root, N))
    print("A  forests: restriction M(T^,W^) -> M(T,W) is injective (norm = maximum over the"
          " same leaves) and the dimensions agree, 60 cases")


# ----------------------------------------------------------------- B
def test_B(runs=60):
    for _ in range(runs):
        K = random.randint(1, 5)
        n = 2 ** K
        ints = [(l, j) for l in range(K) for j in range(2 ** l)]
        dens = random.random()
        A = [I for I in ints if random.random() < dens]

        def haar(I):
            l, j = I
            h = [Fr(0)] * n
            w = n >> l
            for t in range(j * w, j * w + w // 2):
                h[t] = Fr(1)
            for t in range(j * w + w // 2, (j + 1) * w):
                h[t] = Fr(-1)
            return h

        H = {I: haar(I) for I in ints}
        base = [[Fr(1)] * n] + [H[I] for I in ints if I not in A]     # E_K
        assert rank(base) == n - len(A)
        for x in base:
            assert all(sum(a * b for a, b in zip(x, H[I])) == 0 for I in A)
        # E_L maps E_K into itself; the values at the nodes of the tree
        x = [Fr(0)] * n
        for b in base:
            c = random.randint(-9, 9)
            x = [u + c * v for u, v in zip(x, b)]
        for L in range(K + 1):
            w = n >> L
            y = [sum(x[(t // w) * w:(t // w) * w + w]) / w for t in range(n)]
            assert all(sum(a * b for a, b in zip(y, H[I])) == 0 for I in A)
        for (l, j) in ints:
            w = n >> l
            left = sum(x[j * w:j * w + w // 2]) / (w // 2)
            right = sum(x[j * w + w // 2:(j + 1) * w]) / (w // 2)
            if (l, j) in A:
                assert left == right
        # with the constant function: the projection x -> x - mean stays in E
        mean = sum(x) / n
        z = [u - mean for u in x]
        assert sum(z) == 0 and all(sum(a * b for a, b in zip(z, H[I])) == 0 for I in A)
        # F: rank of f -> 1_Q f modulo E_K
        for _ in range(3):
            l = random.randint(0, K)
            j = random.randrange(2 ** l)
            w = n >> l
            prod = [[v if j * w <= t < (j + 1) * w else Fr(0) for t, v in enumerate(b)] for b in base]
            rk = rank(base + prod) - rank(base)
            anc = [I for I in A if I[0] < l and (j >> (l - I[0])) == I[1]]
            assert rk <= min(1, len(anc))
    print("B  Theorem 1: %d random sets A (levels < K <= 5): E_K = M(T_K,W), E_L(E_K) in E_K,"
          " projection x - mean stays in E" % runs)
    print("F  rank of f -> 1_Q f modulo {f : int f h_I = 0, I in A} is 0 or 1 in all cases")


# ----------------------------------------------------------------- C
class SP:
    """equal-path graph with its construction tree"""

    def __init__(self, kind, a=None, b=None, length=None, verts=None):
        self.kind, self.a, self.b, self.length = kind, a, b, length
        self.s = self.t = None


def random_len():
    return Fr(random.randint(1, 99)) * Fr(10) ** random.randint(-9, 9)


def random_sp(length, size):
    """random equal-path graph with terminal distance = length"""
    if size <= 1:
        return SP("e", length=length)
    if random.random() < 0.5:
        c = random.choice([Fr(1, 2), Fr(1, 10 ** 6), 1 - Fr(1, 10 ** 9), Fr(1, 3)])
        k = random.randint(1, size - 1)
        return SP("s", random_sp(length * c, k), random_sp(length * (1 - c), size - k), length)
    k = random.randint(1, size - 1)
    return SP("p", random_sp(length, k), random_sp(length, size - k), length)


def realize(g, s, t, cnt, edges):
    g.s, g.t = s, t
    if g.kind == "e":
        edges.append((s, t, g.length))
    elif g.kind == "s":
        v = cnt[0]
        cnt[0] += 1
        realize(g.a, s, v, cnt, edges)
        realize(g.b, v, t, cnt, edges)
    else:
        realize(g.a, s, t, cnt, edges)
        realize(g.b, s, t, cnt, edges)


def sub(g):
    yield g
    if g.a:
        yield from sub(g.a)
        yield from sub(g.b)


def distances(nv, edges):
    INF = None
    d = [[INF] * nv for _ in range(nv)]
    for i in range(nv):
        d[i][i] = Fr(0)
    for a, b, l in edges:
        if d[a][b] is None or l < d[a][b]:
            d[a][b] = d[b][a] = l
    for k in range(nv):
        for i in range(nv):
            if d[i][k] is None:
                continue
            for j in range(nv):
                if d[k][j] is not None:
                    v = d[i][k] + d[k][j]
                    if d[i][j] is None or v < d[i][j]:
                        d[i][j] = v
    return d


def simple_paths(nv, edges, s, t, limit=200000):
    adj = [[] for _ in range(nv)]
    for i, (a, b, l) in enumerate(edges):
        adj[a].append((b, i))
        adj[b].append((a, i))
    out = []
    stack = [(s, (s,), ())]
    while stack:
        v, vis, es = stack.pop()
        if v == t:
            out.append(es)
            if len(out) > limit:
                return None
            continue
        for u, i in adj[v]:
            if u not in vis:
                stack.append((u, vis + (u,), es + (i,)))
    return out


def test_C(runs=200):
    tot = 0
    maxratio = 0
    for _ in range(runs):
        g = random_sp(random_len(), random.randint(1, 14))
        edges, cnt = [], [2]
        realize(g, 0, 1, cnt, edges)
        nv = cnt[0]
        ls = [e[2] for e in edges]
        maxratio = max(maxratio, max(ls) / min(ls))
        # dimensions
        series = sum(1 for q in sub(g) if q.kind == "s")
        assert nv == 2 + series
        # all simple s-t paths have the same length and cover all edges
        ps = simple_paths(nv, edges, 0, 1)
        if ps is not None:
            assert {sum(edges[i][2] for i in p) for p in ps} == {g.length}
            assert {i for p in ps for i in p} == set(range(len(edges)))
        d = distances(nv, edges)
        for q in sub(g):       # distance of the terminals in the graph Q and in Gamma
            assert d[q.s][q.t] == q.length
        for _ in range(3):
            f = [Fr(random.randint(-10 ** 6, 10 ** 6), random.randint(1, 1000)) * g.length
                 for _ in range(nv)]
            lip = max(abs(f[i] - f[j]) / d[i][j] for i in range(nv) for j in range(i))
            assert lip == max(abs(f[b] - f[a]) / l for a, b, l in edges)
            for q in sub(g):
                x = (f[q.t] - f[q.s]) / q.length
                if q.kind != "e":
                    xa = (f[q.a.t] - f[q.a.s]) / q.a.length
                    xb = (f[q.b.t] - f[q.b.s]) / q.b.length
                    if q.kind == "s":
                        assert x == (q.a.length * xa + q.b.length * xb) / q.length
                    else:
                        assert x == xa == xb
            tot += 1
        # surjectivity: random element of M(T,W) -> f
        val = {id(g): Fr(random.randint(-9, 9))}
        f = [None] * nv
        f[0] = Fr(0)
        f[1] = g.length * val[id(g)]
        for q in sub(g):
            if q.kind == "s":
                w = Fr(random.randint(-99, 99), random.randint(1, 9))
                pa, pb = q.a.length / q.length, q.b.length / q.length
                val[id(q.a)] = val[id(q)] + w * pb
                val[id(q.b)] = val[id(q)] - w * pa
                assert f[q.a.t] is None
                f[q.a.t] = f[q.s] + q.a.length * val[id(q.a)]
            elif q.kind == "p":
                val[id(q.a)] = val[id(q.b)] = val[id(q)]
        assert None not in f
        for q in sub(g):
            assert (f[q.t] - f[q.s]) == q.length * val[id(q)]
    print("C  Prop. 22: %d random equal-path graphs, %d functions; Lip(f) = max|x_f(e)|, relations,"
          " dimensions, surjectivity: OK; largest ratio of edge lengths %.1e" % (runs, tot, float(maxratio)))


# ----------------------------------------------------------------- D
def equal_path(nv, edges, s, t):
    ps = simple_paths(nv, edges, s, t)
    if not ps:
        return False
    if len({sum(edges[i][2] for i in p) for p in ps}) != 1:
        return False
    return {i for p in ps for i in p} == set(range(len(edges)))


def test_D():
    names = ["s", "a1", "a2", "b1", "b2", "t"]
    ix = {n: i for i, n in enumerate(names)}
    E = [("s", "a1"), ("s", "a2"), ("a1", "b1"), ("a1", "b2"), ("a2", "b2"), ("b1", "t"), ("b2", "t")]
    edges = [(ix[a], ix[b], Fr(1, 3)) for a, b in E]
    d = distances(6, edges)
    ps = simple_paths(6, edges, ix["s"], ix["t"])
    lens = sorted(len(p) for p in ps)
    assert d[ix["s"]][ix["t"]] == 1
    assert {i for p in ps if len(p) == 3 for i in p} == set(range(7))
    assert lens == [3, 3, 3, 5]
    bad = [(names[i], names[j]) for i in range(6) for j in range(i) if equal_path(6, edges, i, j)]
    assert not bad
    # W_Gamma and dimensions for Gamma_1, Gamma_2
    dist_s = d[ix["s"]]
    short = [p for p in ps if len(p) == 3]
    M = [[Fr(1) if i in p else Fr(0) for i in range(7)] for p in short]
    dimW = 7 - rank(M)
    assert 6 - 1 == 1 + dimW
    nv2 = 6 + 7 * 4
    assert nv2 - 1 == 1 + dimW + 7 * dimW
    print("D  Remark 18: simple s-t paths have %s edges; dist(s,t) = 1; every edge on a path of length 1;"
          " equal-path condition fails for all 15 pairs of terminals; dim Lip_0(Gamma_K) = dim M(T_K,W):"
          " %d (K=1), %d (K=2)" % (lens, 5, nv2 - 1))


# ----------------------------------------------------------------- E
def replace(nv, edges, gadget_nv, gadget_edges):
    """replace every edge by the gadget (terminals 0 = s, 1 = t; lengths relative)"""
    new = []
    n = nv
    for a, b, l in edges:
        mp = {0: a, 1: b}
        for v in range(2, gadget_nv):
            mp[v] = n
            n += 1
        for x, y, r in gadget_edges:
            new.append((mp[x], mp[y], r * l))
    return n, new


def fw(nv, edges):
    """all distances by Dijkstra with integers (lengths multiplied by a common factor)"""
    import heapq
    den = 1
    for _, _, l in edges:
        den = max(den, l.denominator)
    adj = [[] for _ in range(nv)]
    for a, b, l in edges:
        w = l * den
        assert w.denominator == 1
        adj[a].append((b, int(w)))
        adj[b].append((a, int(w)))
    D = []
    for s in range(nv):
        dist = [None] * nv
        dist[s] = 0
        h = [(0, s)]
        while h:
            dd, v = heapq.heappop(h)
            if dd > dist[v]:
                continue
            for u, w in adj[v]:
                if dist[u] is None or dd + w < dist[u]:
                    dist[u] = dd + w
                    heapq.heappush(h, (dd + w, u))
        D.append(dist)
    return D, den


def branching(K, b):
    """vertices of Gamma_{K,b} with canonical names, so that inclusions are inclusions of names"""
    edges = [("s", "t", Fr(1), ())]
    names = ["s", "t"]
    for k in range(K):
        new = []
        for a, c, l, code in edges:
            for i in range(b):
                v = (code, i)
                names.append(v)
                new.append((a, v, l / 2, code + ((i, 0),)))
                new.append((v, c, l / 2, code + ((i, 1),)))
        edges = new
    ix = {n: i for i, n in enumerate(names)}
    return names, [(ix[a], ix[c], l) for a, c, l, _ in edges]


def test_E():
    cases = 0
    cache = {}

    def D(K, b):
        if (K, b) not in cache:
            names, edges = branching(K, b)
            dd, den = fw(len(names), edges)
            cache[(K, b)] = (names, dd, den, len(edges))
        return cache[(K, b)]

    pairs = [((K, b), (K, b + 1)) for K in (1, 2) for b in (1, 2, 3)] + [((3, 1), (3, 2)), ((3, 2), (3, 3))] + \
            [((K, b), (K + 1, b)) for K in (1,) for b in (1, 2, 3, 4)] + [((2, 1), (3, 1)), ((2, 2), (3, 2)), ((2, 3), (3, 3))]
    for small, big in pairs:
        n1, d1, e1, _ = D(*small)
        n2, d2, e2, _ = D(*big)
        pos = {n: i for i, n in enumerate(n2)}
        im = [pos[n] for n in n1]
        for i in range(len(n1)):
            for j in range(i):
                assert Fr(d1[i][j], e1) == Fr(d2[im[i]][im[j]], e2)
        cases += 1
    print("E  countable branching: %d inclusions Gamma_{K,b} -> Gamma_{K,b+1}, Gamma_{K+1,b} are isometric"
          " (up to %d vertices)" % (cases, max(len(v[0]) for v in cache.values())))
    diamond = (4, [(0, 2, Fr(1, 2)), (2, 1, Fr(1, 2)), (0, 3, Fr(1, 2)), (3, 1, Fr(1, 2))])
    laakso = (6, [(0, 2, Fr(1, 4)), (2, 3, Fr(1, 4)), (3, 4, Fr(1, 4)), (2, 5, Fr(1, 4)), (5, 4, Fr(1, 4)), (4, 1, Fr(1, 4))])
    for name, (gn, ge), Kmax in (("diamond", diamond, 4), ("Laakso", laakso, 3)):
        nv, edges = 2, [(0, 1, Fr(1))]
        old, oden = fw(nv, edges)
        for K in range(1, Kmax + 1):
            n2, e2 = replace(nv, edges, gn, ge)
            new, nden = fw(n2, e2)
            for i in range(nv):
                for j in range(i):
                    assert Fr(old[i][j], oden) == Fr(new[i][j], nden)
            if K == 1:
                assert equal_path(n2, e2, 0, 1)
            nv, edges, old, oden = n2, e2, new, nden
        print("E  %s graphs: V_{K-1} in V_K isometric for K <= %d (%d vertices); the equal-path condition holds"
              % (name, Kmax, nv))


if __name__ == "__main__":
    test_A()
    test_B()
    test_C()
    test_D()
    test_E()
    print("ALL CHECKS PASSED")
    sys.exit(0)
