#!/usr/bin/env python3
"""Executable test of Sections 1-3 of PROOF-frozen-1350.md (Lemma 1, Lemma 2, Proposition 3, Proposition 4).

Independent of the constructor's text: S is computed from its definition for a class of sets B in infinite groups.

Groups.  Gamma = direct sum over "sorts" i of  (Z/m_i)^(N).
Cells.   For x in (Z/m)^(N) and K>=1 let cell(x) = (sigma(x), (trunc. pattern of x mod V)_V), V running over the
         subgroups V of Z/m; the pattern of x mod V counts how often each nonzero value of (Z/m)/V occurs; it is
         replaced by None if the support of x mod V has >= K elements; sigma(x) is the sum of the coordinates.
         If x, y have disjoint supports, cell(x+y) is determined by cell(x), cell(y): the cells form a finite commutative
         monoid M with an involution.
Sets.    B = {x : cell(x) in D}, D an arbitrary subset of M.  All these B satisfy 1_B in the closure of B(Gamma)
         (finite Boolean combinations of cosets and of pull-backs of {supp of size k with given values}).
Points.  The points of S are x+u, x in Gamma, u in M (u = limit of elements with cell u and support moving to infinity):
             (x+u)(T_y 1_{+-B}) = 1_{+-D}(cell(x+y)+u).
Everything below is decided exactly by finite enumeration.
"""
import itertools, random, sys, time
from functools import lru_cache


def subgroups(m):
    return [d for d in range(1, m + 1) if m % d == 0]      # V = d*(Z/m); quotient Z/d; d=1: V=everything, d=m: V=0


class Sort:
    def __init__(self, m, K):
        self.m, self.K = m, K
        self.divs = [d for d in subgroups(m) if d > 1]      # quotients Z/d, d>1
        self.zero = self.cell({})
        cells = {self.zero: {}}
        # enumerate all cells by adding one coordinate at a time
        frontier = [{}]
        seen = {self.zero}
        while frontier:
            new = []
            for x in frontier:
                for v in range(1, m):
                    y = dict(x)
                    y[len(x)] = v
                    c = self.cell(y)
                    if c not in seen:
                        seen.add(c)
                        cells[c] = y
                        new.append(y)
            frontier = new
        self.cells = cells                                  # cell -> representative (support {0,..,k-1})

    def cell(self, x):
        out = [sum(x.values()) % self.m]
        for d in self.divs:
            cnt = [0] * (d - 1)
            for v in x.values():
                if v % d:
                    cnt[v % d - 1] += 1
            out.append(tuple(cnt) if sum(cnt) < self.K else None)
        return tuple(out)

    def add(self, c1, c2):
        out = [(c1[0] + c2[0]) % self.m]
        for a, b in zip(c1[1:], c2[1:]):
            if a is None or b is None:
                out.append(None)
            else:
                s = tuple(i + j for i, j in zip(a, b))
                out.append(s if sum(s) < self.K else None)
        return tuple(out)

    def neg(self, c):
        return tuple([(-c[0]) % self.m] + [None if a is None else tuple(reversed(a)) for a in c[1:]])


class Model:
    def __init__(self, spec):
        self.sorts = [Sort(m, K) for m, K in spec]
        self.elems = [tuple(t) for t in itertools.product(*[list(s.cells) for s in self.sorts])]
        self.idx = {e: i for i, e in enumerate(self.elems)}
        n = self.n = len(self.elems)
        self.zero = self.idx[tuple(s.zero for s in self.sorts)]
        self.addt = [[self.idx[tuple(s.add(a, b) for s, a, b in zip(self.sorts, x, y))] for y in self.elems]
                     for x in self.elems]
        self.negt = [self.idx[tuple(s.neg(a) for s, a in zip(self.sorts, x))] for x in self.elems]
        # small elements of Gamma:  v = (v_1,...,v_t)  stands for v_1 e_0 (sort 1) + ... ; also "difference" elements
        self.vs = list(itertools.product(*[range(s.m) for s in self.sorts]))
        self.R1 = {v: self._pairs([{0: a} if a else {} for a in v]) for v in self.vs}
        self.diffs = []
        for i, s in enumerate(self.sorts):
            for a in range(1, s.m):
                d = [{} for _ in self.sorts]
                d[i] = {0: a, 1: (-a) % s.m}
                self.diffs.append(((i, a), self._pairs(d)))
        self.cellv = {v: self.idx[tuple(s.cell({0: a} if a else {}) for s, a in zip(self.sorts, v))] for v in self.vs}

    def _pairs(self, d):
        """all pairs (cell(z), cell(z+d)), z in Gamma, as pairs of local cells; the part of z off supp d is an arbitrary
        cell and is added later"""
        per = []
        for s, di in zip(self.sorts, d):
            L = set()
            for vals in itertools.product(range(s.m), repeat=len(di)):
                z = {k: v for k, v in zip(di, vals) if v}
                w = {k: (v + di[k]) % s.m for k, v in zip(di, vals)}
                w = {k: v for k, v in w.items() if v}
                L.add((s.cell(z), s.cell(w)))
            per.append(L)
        out = set()
        for combo in itertools.product(*per):
            out.add((self.idx[tuple(c[0] for c in combo)], self.idx[tuple(c[1] for c in combo)]))
        return sorted(out)

    # ---- the space S of the set B given by D (list of 0/1 of length n)
    def analyse(self, D):
        n, addt, negt = self.n, self.addt, self.negt
        Dm = [D[negt[c]] for c in range(n)]                 # -B
        # function of the point u on the cell c:  (D(c+u), D(-(c+u)))
        F = [[(D[addt[c][u]], Dm[addt[c][u]]) for c in range(n)] for u in range(n)]

        def same(pairs, u1, u2):
            """0+u1 == d+u2 in S ?   i.e.  F_u1(cell z) = F_u2(cell(z+d)) for all z"""
            f, g = F[u1], F[u2]
            for a, b in pairs:
                ra, rb = addt[a], addt[b]
                for m in range(n):
                    if f[ra[m]] != g[rb[m]]:
                        return False
            return True
        self.same = same
        # classes of M modulo translation
        cls = [-1] * n
        reps = []
        shift = {}                                          # u -> v with   u = v e + rep(u)
        for u in range(n):
            for k, r in enumerate(reps):
                hit = None
                for v in self.vs:
                    if same(self.R1[v], u, r):
                        hit = v
                        break
                if hit is not None:
                    cls[u] = k
                    shift[u] = hit
                    break
            else:
                cls[u] = len(reps)
                shift[u] = tuple([0] * len(self.sorts))
                reps.append(u)
        N = len(reps)
        le = [[False] * N for _ in range(N)]                # le[k][l]: orbit l is in the closure of orbit k
        for k in range(N):
            for v in range(n):
                le[k][cls[addt[reps[k]][v]]] = True
        # the closure relation must be a partial order (S scattered, Section 1.4)
        for k in range(N):
            for l in range(N):
                if k != l and le[k][l] and le[l][k]:
                    raise AssertionError("closure relation is not antisymmetric: S not scattered?")

        @lru_cache(None)
        def rank(l):
            return max([rank(k) + 1 for k in range(N) if k != l and le[k][l]], default=0)
        rk = [rank(k) for k in range(N)]
        return dict(cls=cls, reps=reps, rk=rk, F=F, le=le)

    def stab(self, u):
        """Sigma(u): set of v with v e_0 in Sigma, and set of (i,a) with a(e_0-e_1) of sort i in Sigma"""
        return ({v for v in self.vs if self.same(self.R1[v], u, u)},
                {key for key, pairs in self.diffs if self.same(pairs, u, u)})

    def coset_cells(self, u, v0):
        """cells of the coset H = v0 e + Sigma(u) (Sym-invariant); returns 0/1 list or None if H is not a union of cells"""
        W, diff = self.stab(u)
        V = [{0} | {a for a in range(1, s.m) if (i, a) in diff} for i, s in enumerate(self.sorts)]
        out = []
        for e in self.elems:
            xs = [s.cells[c] for s, c in zip(self.sorts, e)]
            # x - v0 e in Sigma ?   coordinates in V and sum in W (as an element v e_0)
            ok = True
            for i, (s, x) in enumerate(zip(self.sorts, xs)):
                y = dict(x)
                y[0] = (y.get(0, 0) - v0[i]) % s.m
                if any(val not in V[i] for val in y.values() if val) and any(val for val in y.values()):
                    # maybe the element itself is v e_0 with v in W although v(e_0-e_1) not in Sigma: cannot happen
                    ok = False
            if ok:
                tot = tuple((sum(x.values()) - v0[i]) % s.m for i, (s, x) in enumerate(zip(self.sorts, xs)))
                ok = tot in W
            out.append(1 if ok else 0)
        return out

    def run(self, D, checks=True, nseq=4):
        """returns dictionary with the outcome of Prop. 3 (list of corrections, final p) and checks everything"""
        info = self.analyse(D)
        cls, reps, rk = info['cls'], info['reps'], info['rk']
        n, addt, negt = self.n, self.addt, self.negt
        R = lambda u: rk[cls[u]]
        if checks:                                          # Lemma 1 (a), (b); invariance of the rank under -
            for u in range(n):
                assert R(negt[u]) == R(u)
                for w in range(n):
                    s = addt[u][w]
                    assert R(s) >= max(R(u), R(w)), "Lemma 1(a)"
                    if R(s) == R(w):
                        # y + w = u + w for all y in Gamma near u:  y = far-out element with cell u.
                        # difference of two far-out copies of u must stabilise w: check on u - u'
                        assert cls[s] == cls[w], "Lemma 1(b), orbit"
        E = list(D)
        steps = 0
        hist = []
        while True:
            if not any(E):
                return dict(ring=True, steps=steps, orbits=len(reps), maxrank=max(rk), hist=hist)
            # rho(E) and the points of maximal rank in [E]
            top = max(R(u) for u in range(n) for c in range(n) if E[addt[c][u]])
            hist.append(top)
            pts = []                                        # points v e + rep
            for k, r in enumerate(reps):
                if rk[k] != top:
                    continue
                W, diff = self.stab(r)
                done = []
                for v in self.vs:
                    if E[addt[self.cellv[v]][r]]:
                        # equality of v e + r and v' e + r
                        if not any(tuple((a - b) % s.m for a, b, s in zip(v, v2, self.sorts)) in W for v2 in done):
                            done.append(v)
                pts += [(v, r) for v in done]
                # finiteness: every x + r in [E] is one of these points
                for c in range(n):
                    if E[addt[c][r]]:
                        xs = [s.cells[cc] for s, cc in zip(self.sorts, self.elems[c])]
                        V = [{0} | {a for a in range(1, s.m) if (i, a) in diff} for i, s in enumerate(self.sorts)]
                        good = False
                        for v in done:
                            ys = []
                            for i, (s, x) in enumerate(zip(self.sorts, xs)):
                                y = dict(x); y[0] = (y.get(0, 0) - v[i]) % s.m
                                ys.append(y)
                            if all(val in V[i] or val == 0 for i, y in enumerate(ys) for val in y.values()) and \
                               tuple(sum(y.values()) % s.m for s, y in zip(self.sorts, ys)) in W:
                                good = True
                        assert good, "number of points of maximal rank not finite"
            assert pts, "no point of maximal rank"
            # (2.2) for each of them
            winner = None
            Hs = []
            for v, r in pts:
                ok = True
                for e1 in (1, -1):
                    for e2 in (1, -1):
                        # x + e1 p + e2 p, x arbitrary in Gamma: x + (e1+e2) v e is arbitrary, so test all cells
                        s = addt[r if e1 == 1 else negt[r]][r if e2 == 1 else negt[r]]
                        if any(E[addt[c][s]] for c in range(n)):
                            ok = False
                if ok:
                    winner = winner or (v, r)
                else:
                    # Lemma 2 (ii):  p = v e + r;  find the coset H of Sigma(r) with p in [H]
                    found = None
                    for v0 in self.vs:
                        H = self.coset_cells(r, v0)
                        if H[addt[self.cellv[v]][r]]:
                            found = H
                            break
                    assert found is not None, "Lemma 2: p is in the closure of no coset of its stabiliser"
                    H = found
                    # ranks in [H]
                    for u in range(n):
                        for c in range(n):
                            if H[addt[c][u]]:
                                assert R(u) <= top, "Lemma 2: point of [H] of larger rank"
                                if R(u) == top:
                                    assert cls[u] == cls[r], "Lemma 2: second orbit of maximal rank in [H]"
                    # uniqueness of p inside its orbit
                    W, diff = self.stab(r)
                    for v2 in self.vs:
                        if H[addt[self.cellv[v2]][r]]:
                            assert tuple((a - b) % s.m for a, b, s in zip(v2, v, self.sorts)) in W, "Lemma 2: p not unique"
                    Hs.append(H)
            if winner is not None:
                v, r = winner
                # Proposition 4: x_j = v e + (far-out copy of r), j=1..nseq.   (I.2)/(W_n): signed sums with >=2 terms avoid E
                for eps in itertools.product((-1, 0, 1), repeat=nseq):
                    if sum(1 for e in eps if e) >= 2:
                        s = self.zero
                        for e in eps:
                            if e:
                                s = addt[s][r if e == 1 else negt[r]]
                        tot = tuple((sum(eps) * a) % so.m for a, so in zip(v, self.sorts))
                        assert not E[addt[self.cellv[tot]][s]], "Prop. 4: signed sum in E"
                # Case II form: x_0 + sum_{j in J} (x_j - x_0), |J|>=2, if 2p is constant (all signs coincide)
                assert E[addt[self.cellv[v]][r]]
                inB = D[addt[self.cellv[v]][r]]
                return dict(ring=False, steps=steps, orbits=len(reps), maxrank=max(rk), hist=hist, p=(v, self.elems[r]),
                            side='B\\C' if inB else 'C\\B', prank=top, E=E)
            # correction by the union of the cosets
            U = [0] * n
            for H in Hs:
                U = [a | b for a, b in zip(U, H)]
            E2 = [a ^ b for a, b in zip(E, U)]
            if any(E2):
                newtop = max(R(u) for u in range(n) for c in range(n) if E2[addt[c][u]])
                assert newtop < top, "Prop. 3: rank did not decrease"
            E = E2
            steps += 1
            assert steps < 50

    def ring_atoms(self):
        """atoms of the Boolean algebra generated by all Sym-invariant cosets that are unions of cells:
        {x in +V_i : sigma(x) in v+W}.  Two cells are equivalent if no such coset separates them."""
        keys = []
        for e in self.elems:
            xs = [s.cells[c] for s, c in zip(self.sorts, e)]
            # for each sort and each quotient Z/d: is x mod d = 0 ?    and sigma.
            z = tuple(tuple(all(val % d == 0 for val in x.values()) for d in s.divs) for s, x in zip(self.sorts, xs))
            keys.append((z, tuple(sum(x.values()) % s.m for s, x in zip(self.sorts, xs))))
        return keys


def in_ring(keys, D):
    """is D a union of classes of 'keys' restricted to what cosets can separate?  (used as an independent test)"""
    d = {}
    for k, v in zip(keys, D):
        if d.setdefault(k, v) != v:
            return False
    return True


def main():
    random.seed(20261222)
    tests = [("Z2, K=3, exhaustive", [(2, 3)], None),
             ("Z2, K=5, exhaustive", [(2, 5)], None),
             ("Z3, K=2, exhaustive", [(3, 2)], None),
             ("Z3, K=3, exhaustive", [(3, 3)], None),
             ("Z4, K=2, exhaustive", [(4, 2)], None),
             ("Z2 x Z2, K=(2,1), exhaustive", [(2, 2), (2, 1)], None),
             ("Z2 x Z2, K=2,2, random", [(2, 2), (2, 2)], 3000),
             ("Z2 x Z3, K=(2,2), random", [(2, 2), (3, 2)], 800),
             ("Z4, K=3, random", [(4, 3)], 1500),
             ("Z5, K=3, random", [(5, 3)], 600),
             ("Z2 x Z2, K=3,3, random", [(2, 3), (2, 3)], 500),
             ("Z6, K=2, random", [(6, 2)], 500)]
    if len(sys.argv) > 1:
        tests = [tests[int(i)] for i in sys.argv[1:]]
    for name, spec, cnt in tests:
        t0 = time.time()
        M = Model(spec)
        keys = M.ring_atoms()
        n = M.n
        it = (tuple((k >> i) & 1 for i in range(n)) for k in range(1, 2 ** n)) if cnt is None else None
        if it is None:
            def gen():
                for _ in range(cnt):
                    q = random.choice((0.1, 0.25, 0.5))
                    yield tuple(1 if random.random() < q else 0 for _ in range(n))
            it = gen()
        tot = ring = 0
        stat = {}
        mism = 0
        for D in it:
            if not any(D):
                continue
            tot += 1
            r = M.run(list(D))
            if r['ring']:
                ring += 1
            if r['ring'] and not in_ring(keys, D):
                mism += 1
            key = (r['ring'], r['steps'], None if r['ring'] else r['side'])
            stat[key] = stat.get(key, 0) + 1
        print(f"{name}: |M|={n}, sets tested {tot}, in the coset ring {ring}, 'ring' but not a union of ring atoms {mism}, "
              f"{time.time()-t0:.1f} s")
        for k in sorted(stat, key=str):
            print("     (in ring, number of corrections, side of p) =", k, ":", stat[k])
        sys.stdout.flush()


if __name__ == "__main__":
    main()
