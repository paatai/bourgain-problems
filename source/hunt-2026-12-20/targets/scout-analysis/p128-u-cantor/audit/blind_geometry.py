#!/usr/bin/env python3
"""Machine test of the combinatorial part of BLIND.md: Lemmas 1, 2 and 4(a) with its CLAIM.

The author of BLIND.md tested a simplified model (eps_i = a_i = const, M_i = const, j_0 = 0).
Here everything varies: j_0 = 4 "old" steps with large ratios, then
  a_i non-increasing, eps_i in (0, a_i], M_i non-decreasing with M_{i+1} <= 2^(1/8) M_i,
  theta_i = 3 a_i M_i <= theta_*,  r_i = theta_i lambda_i,  r_{j0} = theta_* lambda_{j0}.
Only these properties (and (k2): K^5 theta_* <= 1e-10) are used in Lemmas 1-4.

Gaps are addressed exactly: (i, bits) is the middle gap of the E_{i-1}-arc with this binary address.
For a gap of generation i and i' in (j0, i) only ONE gap of generation i' can capture it (the one in
the same E_{i'-1}-arc), and only the two old gaps next to its E_{j0}-arc. So "captures" is exact.

The samples are adversarial: gaps are put next to the edge of other gaps, at distances
c * (capture radius) with c around 1.
"""
import random
import sys
from mpmath import mp, mpf

mp.prec = 2600
J0 = 4
G = 760                      # largest generation


class Model:
    def __init__(self, K, th, seed, fast):
        rnd = self.rnd = random.Random(seed)
        self.K, self.th = mpf(K), mpf(th)
        self.eps = [None] + [mpf(rnd.uniform(0.05, 0.95)) for _ in range(J0)]
        self.M, self.a = {J0: mpf(10)}, {J0: None}
        a = None
        for i in range(J0 + 1, G + 2):
            grow = rnd.choice([0, 0, 0.02, 1]) if fast else rnd.choice([0, 0, 0, 0.01])
            self.M[i] = self.M[i - 1] * mpf(2) ** (mpf(grow) / 8)
            cap = self.th / (3 * self.M[i])
            a = cap if a is None else min(a, cap)
            if rnd.random() < 0.02:
                a = a * mpf(rnd.uniform(0.5, 1))
            self.a[i] = a
            self.eps.append(a * mpf(rnd.choice([1, 1, rnd.random() + 1e-9])))
        self.lam = [mpf(5)]
        for i in range(1, G + 2):
            self.lam.append((1 - self.eps[i]) * self.lam[-1] / 2)
        self.r = {J0: self.th * self.lam[J0]}
        for i in range(J0 + 1, G + 2):
            self.r[i] = 3 * self.a[i] * self.M[i] * self.lam[i]
        self.memo = {}

    def gen(self, g):
        return J0 if g == 'outer' else max(g[0], J0)

    def ends(self, g):
        """end points, in the coordinate of E_0 = [0, 5]"""
        i, bits = g
        x = mpf(0)
        for t, bit in enumerate(bits, 1):
            if bit:
                x += self.lam[t - 1] - self.lam[t]
        return x + self.lam[i], x + self.lam[i - 1] - self.lam[i]

    def radius(self, i, ip):
        return self.K * mpf(2) ** (-mpf(i - ip) / 4) * self.r[ip]

    def captors(self, g):
        """all gaps that capture g"""
        if g == 'outer' or g[0] <= J0:
            return []
        if g in self.memo:
            return self.memo[g]
        i, bits = g
        lo, hi = self.ends(g)
        out = []
        for ip in range(J0 + 1, i):
            f = (ip, bits[:ip - 1])
            flo, fhi = self.ends(f)
            d = flo - hi if bits[ip - 1] == 0 else lo - fhi
            assert d > 0
            if d <= self.radius(i, ip):
                out.append(f)
        # the two old gaps next to the E_{J0}-arc that contains g
        x = mpf(0)
        for t in range(1, J0 + 1):
            if bits[t - 1]:
                x += self.lam[t - 1] - self.lam[t]
        left = [t for t in range(1, J0 + 1) if bits[t - 1] == 1]
        right = [t for t in range(1, J0 + 1) if bits[t - 1] == 0]
        fl = (left[-1], bits[:left[-1] - 1]) if left else 'outer'
        fr = (right[-1], bits[:right[-1] - 1]) if right else 'outer'
        if lo - x <= self.radius(i, J0):
            out.append(fl)
        if x + self.lam[J0] - hi <= self.radius(i, J0):
            out.append(fr)
        self.memo[g] = out
        return out

    def roots(self, g):
        c = self.captors(g)
        return {g} if not c else set().union(*[self.roots(f) for f in c])

    def dist(self, g, f):
        """distance of two gaps on the circle of length 2 pi"""
        if g == 'outer' or f == 'outer':
            lo, hi = self.ends(f if g == 'outer' else g)
            return min(lo, 5 - hi)
        a, b = sorted([self.ends(g), self.ends(f)])
        inner = b[0] - a[1]
        return min(inner, 2 * mp.pi - (b[1] - a[0]))

    def far_point_dist(self, l, f):
        """max over t in l of dist(t, f)"""
        lo, hi = self.ends(l)
        return self.dist(l, f) + (hi - lo)

    def near(self, f, p, c, side):
        """a gap of generation gen(f)+p whose distance from f is about c * capture radius"""
        ip = self.gen(f)
        i = ip + p
        X = mpf(c) * self.radius(i, ip)
        if f == 'outer':
            bits, x = (), mpf(0)
            left_end = side
            start = 0
        else:
            start = f[0]
            bits = f[1] + ((1,) if side else (0,))
            left_end = side
        bits = list(bits)
        # descend in the arc next to f; position X is measured from the end next to f
        for t in range(start + (0 if f == 'outer' else 1), i):
            child = self.lam[t] if f != 'outer' or t > 0 else self.lam[1]
            t1 = len(bits) + 1
            lam1 = self.lam[t1]
            if X <= lam1 * (1 + self.th):
                go_near = True
            else:
                go_near = False
                X -= self.lam[t1 - 1] - lam1
            bit = (0 if go_near else 1) if left_end else (1 if go_near else 0)
            bits.append(bit)
            if len(bits) == i - 1:
                break
        return (i, tuple(bits[:i - 1]))


def run(K, th, seed, fast, n_base):
    m = Model(K, th, seed, fast)
    rnd = m.rnd
    pmin = int(-mp.log(m.K * m.th, 2)) - 3        # captures need 2^-p <= K theta_*
    pool = []

    def some_gap(i):
        return (i, tuple(rnd.randint(0, 1) for _ in range(i - 1)))

    for _ in range(n_base):
        base = 'outer' if rnd.random() < 0.15 else some_gap(rnd.choice([1, 2, 3, 4, rnd.randint(5, 60)]))
        cur = [base]
        pool.append(base)
        for depth in range(4):
            new = []
            for f in cur:
                for _ in range(3):
                    p = pmin + rnd.randint(0, 45)
                    if m.gen(f) + p > G:
                        continue
                    c = rnd.choice([0.2, 0.7, 0.99, 1.01, 1.05, 1.3, 2.0])
                    new.append(m.near(f, p, c, rnd.randint(0, 1)))
            pool += new
            cur = rnd.sample(new, min(3, len(new)))
    pool = list(dict.fromkeys(pool))

    stat = dict(gaps=len(pool), captured=0, chain2=0, chain3=0, pairs_captors=0)
    root = {}
    for g in pool:
        c = m.captors(g)
        rt = m.roots(g)
        assert len(rt) == 1, "Lemma 1(c): root not unique"
        root[g] = next(iter(rt))
        if c:
            stat['captured'] += 1
        # Lemma 1(a), 1(b)
        for f in c:
            assert mpf(2) ** (-(g[0] - m.gen(f))) <= m.K * m.th, "Lemma 1(a)"
        for x in range(len(c)):
            for y in range(x + 1, len(c)):
                stat['pairs_captors'] += 1
                assert c[y] in m.captors(c[x]) or c[x] in m.captors(c[y]), "Lemma 1(b)"
        # Lemma 2: all chains that start with g
        stack = [(g, [g])]
        while stack:
            h, ch = stack.pop()
            for f in m.captors(h):
                nch = ch + [f]
                n = len(nch) - 1
                stat['chain2'] += n == 2
                stat['chain3'] += n >= 3
                ip, q = m.gen(f), m.gen(h)
                D = m.far_point_dist(g, f)
                assert D <= m.r[ip] / 100, "Lemma 2, first bound"
                assert D <= m.K * mpf(2) ** (-mpf(q - ip) / 4) * m.r[ip] + m.r[q], "Lemma 2, second bound"
                stack.append((f, nch))

    # Lemma 4(a) and the CLAIM
    worst_a, worst_c, n1, n2 = mpf(10), mpf(10), 0, 0
    for l in pool:
        i = m.gen(l)
        if l == 'outer' or l[0] <= J0:
            continue
        for f in pool:
            if f == l:
                continue
            gr = m.gen(root[f])
            case1 = gr < m.gen(root[l])
            case2 = root[l] == l and gr <= i and root[f] != l
            if not (case1 or case2):
                continue
            n1 += case1
            n2 += case2
            d = m.dist(f, l)
            worst_a = min(worst_a, d / m.lam[i])
            # f* = first element of generation <= i in the chain from f to its root; the chain is not
            # unique, so all chains are followed
            stack = [f]
            while stack:
                h = stack.pop()
                if m.gen(h) <= i:
                    assert h != l and h not in m.captors(l), "f* captures l"
                    ds = m.dist(l, h)
                    # equality occurs (first gap next to h), so rounding must be allowed for
                    assert ds >= m.lam[i] * (1 - mpf(10) ** -100), "CLAIM, first part"
                    worst_c = min(worst_c, d / ds)
                else:
                    stack += m.captors(h)
    assert worst_a >= mpf('0.15') and worst_c >= mpf('0.15'), "Lemma 4(a)"
    stat.update(case_I=n1, case_II=n2, min_dist_over_lambda=float(worst_a), min_claim_ratio=float(worst_c))
    return stat


if __name__ == '__main__':
    n_base = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    total = {}
    for K, th in [('10', '1e-15'), ('1000', '1e-25'), ('1e10', '1e-60')]:
        for fast in (0, 1):
            for seed in range(6):
                s = run(K, th, 1000 * seed + 7, fast, n_base)
                print(f"K={K:5s} theta*={th:6s} fast={fast} seed={seed}:", s, flush=True)
                for k_, v in s.items():
                    total[k_] = min(total.get(k_, 10), v) if k_.startswith('min') else total.get(k_, 0) + v
    print("TOTAL", total)
    print("no violation")
