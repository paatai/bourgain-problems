#!/usr/bin/env python3
"""Test of the NEW proof in the paper of 14:35 UTC (sha256 5195edb7...): Lemma 4(a), Lemma 5(b), Lemma 6, (3.1),
Proposition 7 (lexicographic minimum) and the words of Proposition 8.

Uses the class of sets B of t1_types.py (S and the ranks are computed exactly from the definition).
Points of S are x+u, x in Gamma, u in the finite monoid M of cells.
Note: for the sets B used here 1_B is only known to be in the closure of B(Gamma) (Lambda need not be quasi-Cohen), so in
Proposition 7 the point p may be on either side; the paper excludes p not in [B] with the measure mu.  Both sides are counted.
"""
import itertools, random, sys, time
from t1_types import Model


class M2(Model):
    def is_clopen(self, H):
        """does membership in the union of cells H factor through S ?"""
        zero = tuple([0] * len(self.sorts))
        n, addt = self.n, self.addt
        for u in range(n):
            r, v = self.info['reps'][self.info['cls'][u]], None
            for v in self.vs:
                if self.same(self.R1[v], u, r):
                    for a, b in self.R1[v]:
                        for m in range(n):
                            if H[addt[addt[a][m]][u]] != H[addt[addt[b][m]][r]]:
                                return False
        return True

    def test(self, D, deep):
        n, addt, negt = self.n, self.addt, self.negt
        info = self.info = self.analyse(D)
        cls, reps, rk = info['cls'], info['reps'], info['rk']
        R = lambda u: rk[cls[u]]
        zero = tuple([0] * len(self.sorts))
        eq = lambda u, w: self.same(self.R1[zero], u, w)

        def mult(u, k):
            """u + k(u-u)"""
            e = addt[u][negt[u]]
            for _ in range(k):
                u = addt[u][e]
            return u

        def coset(u):
            """Lemma 6 for the point p=u (as a point 0+u of S); returns (v, cells of H)"""
            e = addt[u][negt[u]]
            assert eq(addt[e][e], e), "Lemma 6: e+e != e"
            assert eq(addt[u][e], u), "Lemma 6: p+e != p"
            assert R(e) == R(u), "Lemma 6: rho(e) != rho(p)"
            for v in self.vs:
                if self.same(self.R1[v], u, e):
                    break
            else:
                raise AssertionError("Lemma 6: p is not a translate of e")
            return e, v

        def coset_ok(e, v, H, point):
            """p = v e_0 + e is the only point of rank >= rho(p) in [H]"""
            top = R(e)
            W, diff = self.stab(e)
            for u in range(n):
                for c in range(n):
                    if H[addt[c][u]]:
                        assert R(u) <= top, "Lemma 6: larger rank in [H]"
                        if R(u) == top:
                            assert cls[u] == cls[e], "Lemma 6: second orbit of top rank"
            for v2 in self.vs:
                if H[addt[self.cellv[v2]][e]]:
                    assert tuple((a - b) % s.m for a, b, s in zip(v2, v, self.sorts)) in W, "Lemma 6: p not unique"

        cosets = []
        if deep:
            for u in range(n):
                # Lemma 4(a)
                e = addt[u][negt[u]]
                seq = [e]
                for _ in range(12):
                    seq.append(addt[seq[-1]][e])
                assert all(eq(seq[-1], s) for s in seq[-4:]), "Lemma 4(a)"
                for w in range(n):
                    assert R(addt[u][w]) >= max(R(u), R(w)), "Lemma 5(b)"
                if R(addt[u][u]) == R(u):
                    e, v = coset(u)
                    H = self.coset_cells(e, v)
                    assert H[u], "Lemma 6: p not in [H]"
                    assert self.is_clopen(H), "Lemma 6: H not in the algebra"
                    coset_ok(e, v, H, u)
                    cosets.append(H)
            # (3.1)
            for H in cosets:
                for u in range(n):
                    for c in range(n):
                        for k in (1, 2, 3):
                            assert H[addt[c][u]] == H[addt[c][mult(u, k)]], "(3.1)"
        # Proposition 7
        E = list(D)
        prev = None
        steps = 0
        while True:
            if not any(E):
                return ('ring', steps, None)
            top = max(R(u) for u in range(n) for c in range(n) if E[addt[c][u]])
            pts = []
            for k, r in enumerate(reps):
                if rk[k] != top:
                    continue
                W, diff = self.stab(r)
                done = []
                for v in self.vs:
                    if E[addt[self.cellv[v]][r]] and not any(
                            tuple((a - b) % s.m for a, b, s in zip(v, v2, self.sorts)) in W for v2 in done):
                        done.append(v)
                pts += [(v, r) for v in done]
            assert pts
            now = (top, len(pts))
            assert prev is None or now < prev, "Prop. 7: (alpha, d) did not decrease"
            prev = now
            bad = [(v, r) for v, r in pts if R(addt[r][r]) == top]
            if not bad:
                break
            v, r = bad[0]
            e, w = coset(r)                                  # r = w e_0 + e, so p = (v+w) e_0 + e
            vw = tuple((a + b) % s.m for a, b, s in zip(v, w, self.sorts))
            H = self.coset_cells(e, vw)
            assert H[addt[self.cellv[v]][r]]
            coset_ok(e, vw, H, None)
            E = [a ^ b for a, b in zip(E, H)]
            steps += 1
        sides = set()
        for v, r in pts:
            rr = addt[r][r]
            assert R(rr) > top
            assert not any(E[addt[c][addt[rr][u]]] for c in range(n) for u in range(n)), "p+p+q in [E]"
            a0 = D[addt[self.cellv[v]][r]]
            for k in range(1, 7):
                assert D[addt[self.cellv[v]][mult(r, k)]] == 1 - a0, "Prop. 7: p+k(p-p) on the same side as p"
            sides.add(a0)
            # words of Proposition 8: a letters +x_j, b letters -x_j, a-b=1, a+b>=3
            pos, neg = [self.zero], [self.zero]
            for _ in range(8):
                pos.append(addt[pos[-1]][r])
                neg.append(addt[neg[-1]][negt[r]])
            for b in range(1, 8):
                assert D[addt[self.cellv[v]][addt[pos[b + 1]][neg[b]]]] == 1 - a0, "Prop. 8 (b)"
        return ('out', steps, tuple(sorted(sides)))


def main():
    random.seed(1435)
    tests = [("Z2, K=3, exhaustive", [(2, 3)], None, 1),
             ("Z2, K=5, exhaustive", [(2, 5)], None, 1),
             ("Z3, K=2, exhaustive", [(3, 2)], None, 1),
             ("Z3, K=3, exhaustive", [(3, 3)], None, 1),
             ("Z4, K=2, exhaustive", [(4, 2)], None, 0.1),
             ("Z2 x Z2, K=(2,1), exhaustive", [(2, 2), (2, 1)], None, 0.1),
             ("Z2 x Z2, K=2,2, random", [(2, 2), (2, 2)], 2000, 0.1),
             ("Z2 x Z3, K=(2,2), random", [(2, 2), (3, 2)], 600, 0.1),
             ("Z4, K=3, random", [(4, 3)], 1000, 0.1),
             ("Z5, K=3, random", [(5, 3)], 400, 0.1),
             ("Z2 x Z2, K=3,3, random", [(2, 3), (2, 3)], 300, 0.1),
             ("Z6, K=2, random", [(6, 2)], 400, 0.1)]
    grand = [0, 0, 0]
    for name, spec, cnt, frac in tests:
        t0 = time.time()
        M = M2(spec)
        n = M.n
        if cnt is None:
            it = (tuple((k >> i) & 1 for i in range(n)) for k in range(1, 2 ** n))
        else:
            it = (tuple(1 if random.random() < q else 0 for _ in range(n))
                  for q in (random.choice((0.1, 0.25, 0.5)) for _ in range(cnt)))
        stat = {}
        tot = deep = 0
        for D in it:
            if not any(D):
                continue
            tot += 1
            dp = random.random() < frac
            deep += dp
            r = M.test(list(D), dp)
            stat[r] = stat.get(r, 0) + 1
        grand[0] += tot
        grand[1] += deep
        grand[2] += sum(v for k, v in stat.items() if k[0] == 'out')
        print(f"{name}: |M|={n}, sets {tot} (full test of Lemmas 4-6 and (3.1) for {deep}), {time.time() - t0:.1f} s")
        for k in sorted(stat, key=str):
            print("     (in ring / out, corrections, values 1_B(p) that occur) =", k, ":", stat[k])
        sys.stdout.flush()
    print("sets:", grand[0], " deep tests:", grand[1], " outside the coset ring:", grand[2])
    print("no assertion failed")


if __name__ == "__main__":
    main()
