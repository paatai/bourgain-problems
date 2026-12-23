#!/usr/bin/env python3
"""Machine test of the combinatorial part of BLIND.md: Lemmas 1, 2 and 4(a) with its CLAIM.

The author of BLIND.md tested a simplified model (eps_i = a_i = const, M_i = const, j_0 = 0).
Here everything varies: J0 = 4 "old" steps with large ratios, then
  a_i non-increasing, eps_i in (0, a_i], M_i non-decreasing with M_{i+1} <= 2^(1/8) M_i,
  theta_i = 3 a_i M_i <= theta_*,  r_i = theta_i lambda_i,  r_{J0} = theta_* lambda_{J0}.
Only these properties (and (k2): K^5 theta_* <= 1e-10) are used in Lemmas 1-4.

A gap is (i, bits): the middle gap of the E_{i-1}-arc with this binary address; 'outer' is T \\ E_0.
For i' in (J0, i) only ONE gap of generation i' can capture a gap of generation i (the one in the
same E_{i'-1}-arc), besides that only the two old gaps next to its E_{J0}-arc. So the relation
"captures" is computed without any search. Lengths are integers in units of 2^-PREC.

The samples are adversarial: gaps are put next to the edges of other gaps at distances
c * (capture radius), with many c just below and just above 1, up to four levels deep.
"""
import random
import sys
from mpmath import mp, mpf

J0 = 4
PREC = 4600
mp.prec = PREC + 64
UNIT = mpf(2) ** PREC
TOL = 10 ** 100              # relative rounding allowance 1/TOL


def I(x):
    return int(mp.floor(x * UNIT))


class Model:
    def __init__(self, K, th, seed, fast, G):
        rnd = self.rnd = random.Random(seed)
        self.G = G
        K, th = mpf(K), mpf(th)
        eps = [None] + [mpf(rnd.uniform(0.05, 0.95)) for _ in range(J0)]
        M, a, aa = {J0: mpf(10)}, None, {}
        for i in range(J0 + 1, G + 2):
            grow = rnd.choice([0, 0, 0.02, 1]) if fast else rnd.choice([0, 0, 0, 0.01])
            M[i] = M[i - 1] * mpf(2) ** (mpf(grow) / 8)
            cap = th / (3 * M[i])
            a = cap if a is None else min(a, cap)
            if rnd.random() < 0.02:
                a = a * mpf(rnd.uniform(0.5, 1))
            aa[i] = a
            eps.append(a * mpf(rnd.choice([1, 1, rnd.random() + 1e-9])))
        lam = [mpf(5)]
        for i in range(1, G + 2):
            lam.append((1 - eps[i]) * lam[-1] / 2)
        r = {J0: th * lam[J0]}
        for i in range(J0 + 1, G + 2):
            r[i] = 3 * aa[i] * M[i] * lam[i]
        self.lam = [I(x) for x in lam]
        self.r = {i: I(x) for i, x in r.items()}
        self.K, self.th = K, th
        self.q = [mpf(2) ** (-mpf(s) / 4) for s in range(4)]
        self.circle = I(2 * mp.pi)
        self._ends, self._capt, self._root, self._rad = {}, {}, {}, {}
        self.pmin = int(4 * mp.log(1 / (K * th), 2) / 3) - 2     # capture radius ~ lambda_i

    @staticmethod
    def gen(g):
        return J0 if g == 'outer' else max(g[0], J0)

    def ends(self, g):
        e = self._ends.get(g)
        if e is None:
            i, bits = g
            x = 0
            for t, bit in enumerate(bits, 1):
                if bit:
                    x += self.lam[t - 1] - self.lam[t]
            e = self._ends[g] = (x + self.lam[i], x + self.lam[i - 1] - self.lam[i])
        return e

    def radius(self, i, ip):
        """K 2^(-(i-i')/4) r_{i'}"""
        v = self._rad.get((i, ip))
        if v is None:
            p = i - ip
            v = self._rad[i, ip] = int(mp.floor(self.K * self.q[p % 4] * self.r[ip])) >> (p // 4)
        return v

    def captors(self, g):
        if g == 'outer' or g[0] <= J0:
            return []
        out = self._capt.get(g)
        if out is not None:
            return out
        i, bits = g
        lo, hi = self.ends(g)
        out = []
        x = 0
        left = right = 'outer'
        for t in range(1, i):
            near_left = bits[t - 1] == 0          # g is in the left child of the arc of generation t-1
            if t <= J0:
                if near_left:
                    right = (t, bits[:t - 1])
                else:
                    left = (t, bits[:t - 1])
                    x += self.lam[t - 1] - self.lam[t]
                continue
            f = (t, bits[:t - 1])
            flo, fhi = self.ends(f)
            d = flo - hi if near_left else lo - fhi
            assert d > 0
            if d <= self.radius(i, t):
                out.append(f)
        if lo - x <= self.radius(i, J0):
            out.append(left)
        if x + self.lam[J0] - hi <= self.radius(i, J0):
            out.append(right)
        self._capt[g] = out
        return out

    def roots(self, g):
        s = self._root.get(g)
        if s is None:
            c = self.captors(g)
            s = self._root[g] = {g} if not c else set().union(*[self.roots(f) for f in c])
        return s

    def dist(self, g, f):
        if g == 'outer' or f == 'outer':
            lo, hi = self.ends(f if g == 'outer' else g)
            return min(lo, self.lam[0] - hi)
        a, b = sorted([self.ends(g), self.ends(f)])
        return min(b[0] - a[1], self.circle - (b[1] - a[0]))

    def near(self, f, p, c, side):
        """gap of generation gen(f)+p at distance about c * capture radius from f, on the given side"""
        ip = self.gen(f)
        i = ip + p
        X = int(mp.floor(mpf(c) * self.radius(i, ip)))
        bits = [] if f == 'outer' else list(f[1]) + [side]
        # side = 1: the arc lies to the right of f, X is measured from its left end;
        # side = 0: mirror image
        while len(bits) < i - 1:
            t = len(bits) + 1
            if X <= self.lam[t]:
                bits.append(0 if side else 1)
            else:
                X = max(0, X - (self.lam[t - 1] - self.lam[t]))
                bits.append(1 if side else 0)
        return (i, tuple(bits))


def run(K, th, seed, fast, n_base, G):
    m = Model(K, th, seed, fast, G)
    rnd = m.rnd
    st = dict(gaps=0, captured=0, roots_new=0, two_captors=0, chain2=0, chain3=0, case_I=0, case_II=0)
    worst_a = worst_c = worst_2 = None

    for _ in range(n_base):
        i0 = rnd.choice([0, 1, 2, 3, 4, rnd.randint(5, 40), rnd.randint(5, 40), rnd.randint(5, 40)])
        base = 'outer' if i0 == 0 else (i0, tuple(rnd.randint(0, 1) for _ in range(i0 - 1)))
        pool, cur = [base], [base]
        for depth in range(3):
            new = []
            for f in cur:
                for _ in range(8):
                    p = m.pmin + rnd.choice([rnd.randint(0, 12), rnd.randint(8, 50)])
                    if m.gen(f) + p > G:
                        continue
                    c = rnd.choice([0.05, 0.5, 0.8, 0.9, 0.97, 0.999, 1.001, 1.03, 1.1, 1.3, 2.0])
                    new.append(m.near(f, p, c, rnd.randint(0, 1)))
            for f in cur:
                side = rnd.randint(0, 1)
                # critical pairs for the CLAIM: l just outside the capture radius of f, and a gap of
                # the next generation just inside its own capture radius
                p = m.pmin + rnd.randint(25, 45)
                if m.gen(f) + p + 1 <= G:
                    new += [m.near(f, p, 1 + mpf(2) ** -12, side), m.near(f, p + 1, 1 - mpf(2) ** -12, side)]
                # double captures: h next to f at a tiny part of the capture radius, then l next to h
                p = m.pmin + rnd.randint(0, 6)
                pp = m.pmin + p // 3 + rnd.randint(2, 12)
                if m.gen(f) + pp + p <= G:
                    h = m.near(f, pp, 0, side)
                    new += [h, m.near(h, p, rnd.choice([0, 0.3, 0.9]), rnd.randint(0, 1))]
            pool += new
            captured = [g for g in new if m.captors(g)]
            other = [g for g in new if not m.captors(g)]
            cur = rnd.sample(captured, min(3, len(captured))) + rnd.sample(other, min(1, len(other)))
        pool = list(dict.fromkeys(pool))
        st['gaps'] += len(pool)

        for g in pool:
            c = m.captors(g)
            assert len(m.roots(g)) == 1, "Lemma 1(c)"
            st['captured'] += bool(c)
            st['roots_new'] += (not c and m.gen(g) > J0)
            st['two_captors'] += len(c) >= 2
            for f in c:
                assert mpf(2) ** (-(g[0] - m.gen(f))) <= m.K * m.th, "Lemma 1(a)"
            for x in range(len(c)):
                for y in range(x + 1, len(c)):
                    assert c[y] in m.captors(c[x]) or c[x] in m.captors(c[y]), "Lemma 1(b)"
            stack = [(g, 0)]
            while stack:                                   # all chains that start with g
                h, n = stack.pop()
                for f in m.captors(h):
                    st['chain2'] += n + 1 == 2
                    st['chain3'] += n + 1 >= 3
                    ip, q = m.gen(f), m.gen(h)
                    lo, hi = m.ends(g)
                    D = m.dist(g, f) + hi - lo             # max over t in g of dist(t, f)
                    assert 100 * D <= m.r[ip], "Lemma 2, first bound"
                    bound = m.radius(q, ip) + m.r[q]
                    assert D <= bound + bound // TOL, "Lemma 2, second bound"
                    v = D / bound
                    worst_2 = v if worst_2 is None else max(worst_2, v)
                    stack.append((f, n + 1))

        for l in pool:
            i = m.gen(l)
            if l == 'outer' or l[0] <= J0:
                continue
            (rl,) = m.roots(l)
            for f in pool:
                if f == l:
                    continue
                (rf,) = m.roots(f)
                case1 = m.gen(rf) < m.gen(rl)              # l in B_j, f in A_j with j = gen(root f) < i
                case2 = rl == l and m.gen(rf) <= i and rf != l
                if not (case1 or case2):
                    continue
                st['case_I'] += case1
                st['case_II'] += case2
                d = m.dist(f, l)
                v = min(d, 100 * m.lam[i]) / m.lam[i]      # far gaps: the ratio can exceed the float range
                worst_a = v if worst_a is None else min(worst_a, v)
                stack = [f]                                # f* on every chain from f to its root
                while stack:
                    h = stack.pop()
                    if m.gen(h) <= i:
                        assert h != l and h not in m.captors(l), "f* = l or l captured by f*"
                        ds = m.dist(l, h)
                        assert ds >= m.lam[i] - m.lam[i] // TOL, "CLAIM, first part"
                        v = min(d, 100 * ds) / ds
                        worst_c = v if worst_c is None else min(worst_c, v)
                    else:
                        stack += m.captors(h)
    assert worst_a >= 0.15 and worst_c >= 0.15, "Lemma 4(a)"
    st.update(min_a=worst_a, min_claim=worst_c, max_L2=worst_2)
    return st


if __name__ == '__main__':
    n_base = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    n_seed = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    total = {}
    for K, th, G in [('10', '1e-15', 420), ('1000', '1e-25', 560), ('1e10', '1e-60', 1100)]:
        for fast in (0, 1):
            for seed in range(n_seed):
                s = run(K, th, 1000 * seed + 7, fast, n_base, G)
                for k_, v in s.items():
                    if v is None:
                        continue
                    f_ = min if k_.startswith('min') else max if k_.startswith('max') else lambda x, y: x + y
                    total[k_] = f_(total[k_], v) if k_ in total else v
            print(f"K={K}, theta*={th}, fast={fast}: done; running total", total, flush=True)
    print("no violation")
