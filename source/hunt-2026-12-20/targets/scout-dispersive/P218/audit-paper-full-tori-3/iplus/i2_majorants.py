#!/usr/bin/env python3
"""Theorem I+ (BLIND13-RATES, 6(c)3 and 6(d) Step 3).
 (1) coefficients of the rooted majorant of ad_F^k(u_n), k = 1, 2, 3, against D^k z_n, D = sum_l d_l[F] d_l  (exact polynomial algebra);
 (2) composition: majorant of Q o Gamma (terms up to order 2 in F) against [Q](zeta);
 (3) bracket estimate ||{f,F}||^(s2) <= 2 N^2 ((s2-s1) r)^{-1} ||f||^(s1) ||F||_N for random Taylor-Fourier polynomials, |l'| <= 1 in F."""
import itertools, math, random
from collections import defaultdict
random.seed(11)
n = 4
pos = [0.0, 1.5, 4.0, 9.0]; SAT = 6.0


def dd(i, j):
    return max(1.0, min(abs(pos[i] - pos[j]), SAT))


def mst(B):
    B = list(B)
    if len(B) < 2:
        return 0.0
    inn = [B[0]]; out = B[1:]; tot = 0.0
    while out:
        c, j = min((dd(i, j), j) for i in inn for j in out)
        tot += c; inn.append(j); out.remove(j)
    return tot


W = {}
for k in range(0, n + 1):
    for A in itertools.combinations(range(n), k):
        W[frozenset(A)] = min(mst(B) for r in range(k, n + 1) for B in itertools.combinations(range(n), r) if set(A) <= set(B)) if k > 1 else 0.0
gam = 0.7

# polynomials in u_0..u_3,v_0..v_3: dict exponent tuple (len 8) -> complex
def mul1(e, i, s):
    l = list(e); l[i] += s; return tuple(l)


def bracket(f, g):
    r = defaultdict(complex)
    for a, ca in f.items():
        for b, cb in g.items():
            for l in range(n):
                if a[l] and b[n + l]:
                    e = tuple(x + y for x, y in zip(a, b)); e = mul1(mul1(e, l, -1), n + l, -1)
                    r[e] += -1j * a[l] * b[n + l] * ca * cb
                if a[n + l] and b[l]:
                    e = tuple(x + y for x, y in zip(a, b)); e = mul1(mul1(e, l, -1), n + l, -1)
                    r[e] += 1j * a[n + l] * b[l] * ca * cb
    return r


def supp(e):
    return frozenset(l for l in range(n) if e[l] or e[n + l])


def maj(f, root=None):
    r = defaultdict(float)
    for e, c in f.items():
        A = supp(e) | (frozenset([root]) if root is not None else frozenset())
        r[tuple(e[l] + e[n + l] for l in range(n))] += abs(c) * math.exp(gam * W[A])
    return r


def dz(f, l):
    r = defaultdict(float)
    for e, c in f.items():
        if e[l]:
            t = list(e); t[l] -= 1; r[tuple(t)] += c * e[l]
    return r


def pmul(f, g):
    r = defaultdict(float)
    for a, ca in f.items():
        for b, cb in g.items():
            r[tuple(x + y for x, y in zip(a, b))] += ca * cb
    return r


def Dop(f, FM):
    r = defaultdict(float)
    for l in range(n):
        for e, c in pmul(dz(FM, l), dz(f, l)).items():
            r[e] += c
    return r


def rnd_quartic(terms):
    F = defaultdict(complex)
    for _ in range(terms):
        a = random.choices(range(n), k=2); b = random.choices(range(n), k=2)
        e = [0] * (2 * n)
        for i in a: e[i] += 1
        for i in b: e[n + i] += 1
        c = complex(random.gauss(0, 1), random.gauss(0, 1)) * math.exp(-gam * W[supp(tuple(e))])
        F[tuple(e)] += c
        F[tuple(e[n:] + e[:n])] += c.conjugate()
    return F


viol = 0; tests = 0; worst = 0
violc = 0; testc = 0
for trial in range(6):
    F = rnd_quartic(7); FM = maj(F)
    for m in range(2 * n):
        e = [0] * (2 * n); e[m] = 1; f = {tuple(e): 1 + 0j}; root = m % n
        g = {tuple(1 if l == root else 0 for l in range(n)): 1.0}
        for k in range(1, 4):
            f = bracket(f, F); g = Dop(g, FM)
            for key, c in maj(f, root).items():
                tests += 1; q = c / g[key] if g.get(key, 0) > 0 else (0 if c < 1e-12 else float('inf'))
                worst = max(worst, q)
                if q > 1 + 1e-9: viol += 1
    Q = rnd_quartic(4); f = Q; g = maj(Q)
    for k in range(1, 3):
        f = bracket(f, F); g = Dop(g, FM)
        for key, c in maj(f).items():
            testc += 1
            if c > g.get(key, 0) * (1 + 1e-9): violc += 1
print('majorant of the Lie series: coefficients tested %d, violations %d, worst quotient %.4f' % (tests, viol, worst))
print('majorant of Q o Gamma     : coefficients tested %d, violations %d' % (testc, violc))

# (3)
def norm(f, r, sig, g):
    s = 0
    for (l, k), c in f.items():
        A = frozenset(i for i in range(n) if l[i] or k[i])
        s += abs(c) * r**sum(l) * math.exp(sum(sig[i] * abs(k[i]) for i in range(n)) + g * W[A])
    return s


def pb(f, F):
    r = defaultdict(complex)
    for (l, k), c in f.items():
        for (l2, k2), c2 in F.items():
            for i in range(n):
                t = k[i] * l2[i] - l[i] * k2[i]
                if t:
                    ll = tuple(a + b - (1 if j == i else 0) for j, (a, b) in enumerate(zip(l, l2)))
                    r[(ll, tuple(a + b for a, b in zip(k, k2)))] += 1j * t * c * c2
    return r


worst3 = 0; t3 = 0
for trial in range(4000):
    N = random.choice([1, 2, 3, 5]); r = random.choice([0.01, 0.3, 1.0]); sig = [random.uniform(1.2, 6) for _ in range(n)]
    Del = [random.choice([1.0 / N**2, 1.0 / N**2, 1.1]) for _ in range(n)]
    gN = 0.7; gp = gN / (4 * N * N)
    f = {}; F = {}
    for _ in range(random.randint(1, 3)):
        l = tuple(random.choice([0, 0, 1, 2, 7]) for _ in range(n)); k = tuple(random.choice([0, 0, 1, -2, 5, -9]) for _ in range(n)); f[(l, k)] = random.gauss(0, 1)
    for _ in range(random.randint(1, 3)):
        l = [0] * n
        if random.random() < 0.6: l[random.randrange(n)] = 1
        k = tuple(random.choice([0, 0, 1, -1, 3, -8]) for _ in range(n)); F[(tuple(l), k)] = random.gauss(0, 1)
    s1 = random.uniform(0.5, 0.95); s2 = random.uniform(s1 + 0.01, 1.0)
    ns = lambda g, s: norm(g, r * (1 - s / 2), [a - s * b for a, b in zip(sig, Del)], gN - s * gp)
    lhs = ns(pb(f, F), s2); rhs = N * N / ((s2 - s1) * r) * ns(f, s1) * ns(F, 0)
    t3 += 1; worst3 = max(worst3, lhs / rhs)
print('bracket estimate: tests %d, largest constant needed %.3f (calculation by hand: 2/e+8/e^2 = %.3f)' % (t3, worst3, 2 / math.e + 8 / math.e**2))
