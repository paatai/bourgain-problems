# Audit of the second P191 note (tex 4e99426c...): exact tests of the places that are written differently from CONSTRUCTOR.md.
#  L7   Lemma 7: the identities for Psi_(3), chi, and h_4, in Gaussian rationals and as polynomials with rational coefficients.
#  L10  Lemma 10 with the definition of s_ji, a_ji in Step 1: complete enumeration of the relations, the numbers of orderings are counted, not computed.
#  S5   Step 5: Q_{q+1} and kappa_0, counted from the ordered relations.
import random, itertools, math, sys, time
from fractions import Fraction as Fr
from collections import Counter, defaultdict
random.seed(20261222)
ok_all = True
def report(name, ok, info=''):
    global ok_all
    ok_all &= bool(ok)
    print(('OK   ' if ok else 'BAD  ') + name + (': ' + info if info else ''), flush=True)

# ---------- L7 ----------
class G:                                    # Gaussian rationals
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return G(-s.a, -s.b)
    def __sub__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a - o.a, s.b - o.b)
    def __mul__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def __eq__(s, o): o = o if isinstance(o, G) else G(o); return s.a == o.a and s.b == o.b
I = G(0, 1)
def rnd(): return G(Fr(random.randint(-9, 9), random.randint(1, 5)), Fr(random.randint(-9, 9), random.randint(1, 5)))
# a quartic polynomial: {(n1,n3,n2,n4): coefficient} = sum c u_n1 u_n3 v_n2 v_n4, keys sorted in each half
def quartic_keys(M):
    ms = range(-M, M + 1)
    for l in itertools.combinations_with_replacement(ms, 2):
        for r in itertools.combinations_with_replacement(ms, 2):
            if sum(l) == sum(r): yield l + r
def value(P, z):
    u, v = z; s = G(0)
    for (a, b, c, d), k in P.items(): s = s + k * u[a] * u[b] * v[c] * v[d]
    return s
def grad(P, z):                             # (dP/du, dP/dv)
    u, v = z; gu = {n: G(0) for n in u}; gv = {n: G(0) for n in v}
    for (a, b, c, d), k in P.items():
        gu[a] = gu[a] + k * u[b] * v[c] * v[d]; gu[b] = gu[b] + k * u[a] * v[c] * v[d]
        gv[c] = gv[c] + k * u[a] * u[b] * v[d]; gv[d] = gv[d] + k * u[a] * u[b] * v[c]
    return gu, gv
def field(P, z):                            # X_P = (-i dP/dv, i dP/du)
    gu, gv = grad(P, z)
    return {n: -(I * gv[n]) for n in gv}, {n: I * gu[n] for n in gu}
def dfield(P, z, w):                        # derivative of X_P at z in the direction w
    u, v = z; p, r = w; du = {n: G(0) for n in u}; dv = {n: G(0) for n in v}
    def add(D, n, k, fs):                   # derivative of k*product(fs), fs = list of (value, direction)
        for i in range(len(fs)):
            t = k * fs[i][1]
            for j in range(len(fs)):
                if j != i: t = t * fs[j][0]
            D[n] = D[n] + t
    U = lambda n: (u[n], p[n]); V = lambda n: (v[n], r[n])
    for (a, b, c, d), k in P.items():
        add(du, a, k, [U(b), V(c), V(d)]); add(du, b, k, [U(a), V(c), V(d)])
        add(dv, c, k, [U(a), U(b), V(d)]); add(dv, d, k, [U(a), U(b), V(c)])
    return {n: -(I * dv[n]) for n in dv}, {n: I * du[n] for n in du}
def sigma(z, w):
    s = G(0)
    for n in z[0]: s = s + z[0][n] * w[1][n] - z[1][n] * w[0][n]
    return I * s
def pt(M): return {n: rnd() for n in range(-M, M + 1)}, {n: rnd() for n in range(-M, M + 1)}

M = 3
keys = list(quartic_keys(M))
Omega = lambda k: k[2] ** 2 + k[3] ** 2 - k[0] ** 2 - k[1] ** 2
good = [True] * 5
for trial in range(4):
    chi0 = {k: rnd() for k in keys}         # any generator with charge 0 and momentum 0, complex coefficients
    z, w1, w2 = pt(M), pt(M), pt(M)
    Psi3 = field(chi0, z)
    gu, gv = grad(chi0, z)
    dchi = lambda w: sum((gu[n] * w[0][n] + gv[n] * w[1][n] for n in gu), G(0))
    good[0] &= dchi(w1) == sigma(Psi3, w1)
    good[1] &= sigma(dfield(chi0, z, w1), w2) + sigma(w1, dfield(chi0, z, w2)) == 0
    good[2] &= sigma(dfield(chi0, z, w1), z) == 3 * sigma(Psi3, w1)
    good[3] &= value(chi0, z) == Fr(1, 4) * sigma(Psi3, z)
    XH2 = ({n: -(I * (n * n * z[0][n])) for n in z[0]}, {n: I * (n * n * z[1][n]) for n in z[1]})
    dH2 = sum((n * n * (z[1][n] * Psi3[0][n] + z[0][n] * Psi3[1][n]) for n in z[0]), G(0))
    byOmega = sum((-(I * Omega(k)) * c * z[0][k[0]] * z[0][k[1]] * z[1][k[2]] * z[1][k[3]] for k, c in chi0.items()), G(0))
    good[4] &= dH2 == -dchi(XH2) == byOmega
for g, t in zip(good, ['d chi = sigma(Psi_(3), .)', 'terms of order two in (c)', 'sigma(dPsi_(3)[w], z) = 3 sigma(Psi_(3), w)',
                       'chi = sigma(Psi_(3), z)/4', 'dH_2[Psi_(3)] = -d chi[X_H2], only monomials with Omega != 0']):
    report('L7 ' + t, g, '4 random generators, modes -3..3')
for M in (4, 6):
    lam = Fr(random.randint(1, 9), 7) * random.choice([1, -1])
    H4 = defaultdict(Fr)
    for a in range(-M, M + 1):
        for b in range(-M, M + 1):
            for c in range(-M, M + 1):
                d = a + b - c
                if abs(d) <= M: H4[tuple(sorted((a, b))) + tuple(sorted((c, d)))] += lam / 2
    res = {k: c for k, c in H4.items() if Omega(k) == 0}        # what is left after chi_k = -i H4_k/Omega_k
    want = defaultdict(Fr)
    for a in range(-M, M + 1):
        for b in range(-M, M + 1):
            want[tuple(sorted((a, b))) * 2] += lam
        want[(a, a, a, a)] -= lam / 2
    report('L7 h_4 as a polynomial, modes %d..%d, lambda=%s' % (-M, M, lam), res == dict(want), '%d terms of H_4, %d terms of h_4' % (len(H4), len(res)))
    # dh_4/dv_n = lambda (2 sum u v - u_n v_n) u_n
    def dv(P, n):
        D = defaultdict(Fr)
        for (a, b, c, d), k in P.items():
            if c == n: D[(a, b, d)] += k
            if d == n: D[(a, b, c)] += k
        return {k: c for k, c in D.items() if c}
    good7 = True
    for n in range(-M, M + 1):
        w = defaultdict(Fr)
        for m in range(-M, M + 1): w[tuple(sorted((m, n))) + (m,)] += 2 * lam
        w[(n, n, n)] -= lam
        good7 &= dv(res, n) == {k: c for k, c in w.items() if c}
    report('L7 (3.2) in degree 4', good7)

# ---------- L10, Step 1, Step 5 ----------
def orderings(ms):
    r = math.factorial(len(ms))
    for c in Counter(ms).values(): r //= math.factorial(c)
    return r
def point(J, q):
    while True:
        Mv, f, xi = [Fr(1)], [Fr(0)], []
        for j in range(J):
            r = Fr(random.randint(2, 40), random.randint(3, 9))                 # alpha_j = 1/r
            x = 1 + Mv[-1] * r; a, b = Mv[-1] / (x - 1), -Mv[-1] / x
            xi.append(x); f += [a, b]; Mv.append(Mv[-1] + a + b)
        if (q + 1) * max(map(abs, f)) ** 2 < 1: break
    N = 1
    for y in f + Mv: N = N * y.denominator // math.gcd(N, y.denominator)
    return xi, N, [int(N * y) for y in f], [int(N * y) for y in Mv]
def test_point(q, J, X, m):
    """returns (list of violations, brute force matrix)"""
    bad = []
    if len(set(X)) < len(X) or set(X) & set(m): bad.append('coincidence')
    S = lambda ms: (sum(ms), sum(x * x for x in ms))
    mult = lambda l: list(itertools.combinations_with_replacement(X, l))
    A = [(ms,) + S(ms) for ms in mult(q + 1)]; B = [(ms,) + S(ms) for ms in mult(q)]; D = [(ms,) + S(ms) for ms in mult(q - 1)]
    left = Counter(s for _, s, _ in A); right = Counter(s for _, s, _ in B)
    if any(m[J] + s in left for s in right): bad.append('R0')                    # m_J = sum of q+1 minus sum of q low modes
    L, R = [S(ms) for ms in mult(2 * q)], [S(ms) for ms in mult(2 * q - 1)]     # (R1), length 2q; shorter relations are contained in these
    hits = 0; Lc, Rc = Counter(L), Counter(R)
    for (s, t), c in Lc.items():
        for (s1, t1), c1 in Rc.items():
            if (s - s1) ** 2 == t - t1: hits += c * c1
    if hits != sum(len(set(ms)) for ms in mult(2 * q)): bad.append('R1')
    mat = [[0] * (J + 1) for _ in range(J + 1)]
    for j in range(J + 1):
        for b, sb, tb in B:
            for a, sa, ta in B:
                n = m[j] + sb - sa
                if n * n == m[j] ** 2 + tb - ta:
                    if n in X: bad.append('R1 length q+1'); continue
                    if n not in m: bad.append('R2 other mode'); continue
                    i = m.index(n)
                    if 2 * abs(i - j) > q: bad.append('R2 jump')
                    lo, hi = min(i, j), max(i, j)
                    link = Counter(x for r in range(lo + 1, hi + 1) for x in (X[2 * r - 1], X[2 * r])); zero = Counter({X[0]: 2 * (hi - lo)})
                    P, Q = (link, zero) if i <= j else (zero, link)              # other left entries = P + C, other right entries = Q + C
                    ca, cb = Counter(a) - P, Counter(b) - Q
                    if ca != cb or sum(ca.values()) != q - 2 * (hi - lo): bad.append('R2 form')
                    mat[j][i] += (q + 1) * orderings(a) * orderings(b)
        for a, sa, ta in A:                                                      # two outside entries at the right
            for b, sb, tb in D:
                n = sa - sb - m[j]
                if n not in X and n * n == ta - tb - m[j] ** 2: bad.append('two outside entries at the right')
    return bad, mat
def formula(q, J, X):
    mat = [[0] * (J + 1) for _ in range(J + 1)]
    for j in range(J + 1):
        for i in range(J + 1):
            d = abs(i - j)
            if 2 * d > q: continue
            lo, hi = min(i, j), max(i, j)
            link = [x for r in range(lo + 1, hi + 1) for x in (X[2 * r - 1], X[2 * r])]; zero = [X[0]] * (2 * d)
            mat[j][i] = (q + 1) * sum(orderings(link + list(C)) * orderings(zero + list(C)) for C in itertools.combinations_with_replacement(X, q - 2 * d))
    return mat
seen = {}
for q, J, want in [(2, 1, 40), (2, 2, 40), (2, 3, 25), (3, 1, 40), (3, 2, 30), (3, 3, 12), (4, 1, 40), (4, 2, 20), (4, 3, 5), (5, 1, 30), (5, 2, 12), (6, 1, 20), (6, 2, 5)]:
    t0 = time.time(); found = tried = 0; kinds = Counter(); matok = True
    while found < want and tried < 200:
        tried += 1
        xi, N, X, m = point(J, q)
        bad, mat = test_point(q, J, X, m)
        if bad: kinds.update(set(bad)); continue
        found += 1
        matok &= mat == formula(q, J, X) and all(mat[a][b] == mat[b][a] for a in range(J + 1) for b in range(J + 1))
        seen[q, J] = mat
    report('L10 q=%d J=%d' % (q, J), found == want and matok, '%d of %d random points are on no zero set, there every relation has the form in Lemma 10; matrix %s; exceptional points: %s; %.0f s' % (found, tried, seen.get((q, J)), dict(kinds), time.time() - t0))
for q in range(2, 7):
    for J in (1, 2, 3):
        X = list(range(2 * J + 1))
        k0 = [sum(orderings(b + (x,)) * orderings(b) for b in itertools.combinations_with_replacement(X, q)) for x in X]      # terms of dP/d(conj Z_x) at |Z|=1
        dQ = [Fr(1, q + 1) * sum(Counter(a)[x] * orderings(a) ** 2 for a in itertools.combinations_with_replacement(X, q + 1)) for x in X]
        report('S5 kappa_0 q=%d J=%d' % (q, J), len(set(k0)) == 1 and k0 == dQ, str(k0[0]))
print('ALL OK' if ok_all else 'SOMETHING IS WRONG')
