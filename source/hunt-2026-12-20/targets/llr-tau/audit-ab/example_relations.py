#!/usr/bin/env python3
"""Referee AB: the example Gamma_{a,b} = <u(1), v(b), diag(a,1/a)> of CONSTRUCTOR.md, Section 12, item 2.

Write s = a^2, R = Z[s,1/s], u(x) = (1 x; 0 1), v(z) = (1 0; z 1).  For a, b algebraically independent the subgroup
K = <u(x), v(by) : x, y in R> is the free product of u(R) and v(bR).  A specialization b -> beta (a stays
transcendental) is injective on Gamma_{a,b} if and only if K_beta = <u(R), v(beta R)> is still the free product.

Search 1 (commutator type).  For q, y, y' in R - {0} put z = beta y, z' = beta y'.  If z + z' + q z z' divides
q(z - z') in R and p is the quotient, p != 0, then
      u(p) v(z) u(q) v(z') u(-p) v(-z) u(-q) v(-z') = 1,
a relation of syllable length 8, so K_beta is not a free product.  All q, y, y' with small support and
small coefficients are tested; every hit is verified with exact polynomial arithmetic.

Search 2 (general relations of length 8 up to cyclic permutation).  For P = v(z1)u(x2)v(z2) and P' = v(z3)u(x4)v(z4)
the relation u(x1) P u(x3) P' = 1 holds for suitable x1, x3 in R if and only if P'_21 = -P_21 =: -c and c divides
x4 z3 - x2 z2 and x4 z4 - x2 z1.

Search 3 (all relations of length 2L, letters from small sets).  Letters x with exponents 0..w, letters y with exponents
-w..0 (conjugation by a power of diag(a,1/a) multiplies all x by s^k and all y by s^-k, so the shifted families are covered
as well).  A relation of length 2L exists for these letters
if and only if a reduced word of length L that starts with a u-letter equals one that starts with a v-letter.  Words are
compared through their values at a random point s modulo a 31-bit prime; every coincidence is tested with exact arithmetic.

beta = 1, 2 (and 3 in search 3) are positive controls.   Usage: python3 example_relations.py 1|1big|2|3
"""
import sys, itertools, time
from collections import defaultdict
import numpy as np


# ------------------------------------------------ exact Laurent polynomials as dict exponent -> coefficient
def padd(f, g, c=1):
    h = dict(f)
    for e, a in g.items():
        h[e] = h.get(e, 0) + c * a
        if h[e] == 0:
            del h[e]
    return h


def pmul(f, g):
    h = {}
    for e, a in f.items():
        for d, b in g.items():
            h[e + d] = h.get(e + d, 0) + a * b
    return {e: a for e, a in h.items() if a}


def pdiv(f, g):
    """f/g in Z[s,1/s] or None"""
    if not f:
        return {}
    f = dict(f)
    q = {}
    eg = max(g)
    lo = min(f) - min(g)
    while f:
        e = max(f)
        if e - eg < lo or f[e] % g[eg]:
            return None
        c = f[e] // g[eg]
        q[e - eg] = c
        f = padd(f, {e - eg + d: b for d, b in g.items()}, -c)
    return q


def mmul(A, B):
    return [[padd(pmul(A[i][0], B[0][j]), pmul(A[i][1], B[1][j])) for j in (0, 1)] for i in (0, 1)]


ONE = {0: 1}


def word_is_one(xs, zs):
    M = [[ONE, {}], [{}, ONE]]
    for x, z in zip(xs, zs):
        M = mmul(M, [[ONE, x], [{}, ONE]])
        M = mmul(M, [[ONE, {}], [z, ONE]])
    return M == [[ONE, {}], [{}, ONE]]


def neg(f):
    return {e: -a for e, a in f.items()}


def scal(c, f):
    return {e: c * a for e, a in f.items()}


def show(f):
    return ' '.join(f'{a:+d}*s^{e}' for e, a in sorted(f.items())) or '0'


# ------------------------------------------------ letters and filters
def letters(lo, hi, cmax, first_zero=False):
    """all non-zero polynomials with exponents in [lo,hi] and |coefficients| <= cmax"""
    out = []
    for c in itertools.product(range(-cmax, cmax + 1), repeat=hi - lo + 1):
        if not any(c):
            continue
        f = {lo + i: a for i, a in enumerate(c) if a}
        if first_zero and (min(f) != 0 or f[0] < 0):
            continue
        out.append(f)
    return out


POINTS = [1, -1, 2, -2, 3, -3]


def evals(S, E):
    """integer values of s^E f at the points"""
    return np.array([[sum(a * t ** (e + E) for e, a in f.items()) for f in S] for t in POINTS], dtype=np.int64)


def divides_at(den, num, t):
    """necessary condition: den(t) | num(t) in Z[1/t]"""
    d = np.abs(den)
    r = abs(t)
    if r > 1:
        for _ in range(40):
            m = (d % r == 0) & (d != 0)
            if not m.any():
                break
            d = np.where(m, d // r, d)
    ok = np.where(d == 0, num == 0, num % np.where(d == 0, 1, d) == 0)
    return ok


def search1(beta, qs, ys, E):
    t0 = time.time()
    ev = evals(ys, E)
    hits = []
    for q in qs:
        cand = None
        for i, t in enumerate(POINTS):
            qv = sum(a * t ** e for e, a in q.items())       # q has exponents >= 0
            sh = t ** E
            y, yp = ev[i][:, None], ev[i][None, :]
            if cand is None:
                den = (y + yp) * sh + beta * qv * y * yp      # s^{2E}(y + y' + beta q y y')
                num = qv * (y - yp) * sh
                ok = divides_at(den, num, t)
                np.fill_diagonal(ok, False)
                cand = np.argwhere(ok)
            else:
                yy, yyp = ev[i][cand[:, 0]], ev[i][cand[:, 1]]
                den = (yy + yyp) * sh + beta * qv * yy * yyp
                num = qv * (yy - yyp) * sh
                cand = cand[divides_at(den, num, t)]
            if not len(cand):
                break
        for i, j in cand:
            y, yp = ys[i], ys[j]
            den = padd(padd(y, yp), scal(beta, pmul(q, pmul(y, yp))))
            num = pmul(q, padd(y, yp, -1))
            if not den:
                continue
            p = pdiv(num, den)
            if p:
                z, zp = scal(beta, y), scal(beta, yp)
                assert word_is_one([p, q, neg(p), neg(q)], [z, zp, neg(z), neg(zp)])
                hits.append((q, y, yp, p))
    print(f'search 1, beta={beta}: {len(qs)} x {len(ys)}^2 triples, {len(hits)} relations, {time.time()-t0:.0f} s', flush=True)
    for q, y, yp, p in hits[:4]:
        print(f'     q = {show(q)} | y = {show(y)} | y\' = {show(yp)} | p = {show(p)}', flush=True)
    return hits


def search2(beta, S, E):
    """all relations of length 8 with x2, x4, y1..y4 in S and arbitrary x1, x3 != 0 in R"""
    t0 = time.time()
    P1, P2 = 2147483629, 2147483587
    rng = np.random.default_rng(5)
    n = len(S)
    key = []
    for P in (P1, P2):
        t = int(rng.integers(10 ** 6, P - 1))
        ti = pow(t, -1, P)
        v = np.array([sum(a * (pow(t, e, P) if e >= 0 else pow(ti, -e, P)) for e, a in f.items()) % P for f in S], dtype=np.int64)
        a = np.arange(n)
        y1, x2, y2 = np.meshgrid(v, v, v, indexing='ij')
        c = (y1 + y2 + beta * (x2 * (y1 * y2 % P) % P)) % P
        key.append(c.ravel())
    k1, k2 = key
    canon = np.minimum(k1, (P1 - k1) % P1) * (1 << 31) + 0
    # c and -c get the same canonical first key; the exact test below decides
    order = np.argsort(canon, kind='stable')
    ks = canon[order]
    cuts = np.flatnonzero(np.diff(ks)) + 1
    groups = np.split(order, cuts)
    hits, tested = [], 0
    for g in groups:
        if len(g) < 2:
            continue
        T = [(S[i // (n * n)], S[(i // n) % n], S[i % n]) for i in g.tolist()]
        cs = [padd(padd(y1, y2), scal(beta, pmul(x2, pmul(y1, y2)))) for y1, x2, y2 in T]
        for i, j in itertools.product(range(len(T)), repeat=2):
            if not cs[i] or cs[j] != neg(cs[i]):
                continue
            tested += 1
            (y1, x2, y2), (y3, x4, y4) = T[i], T[j]
            c = cs[i]                                        # c = P_21 / beta
            x1 = pdiv(padd(pmul(x4, y3), pmul(x2, y2), -1), c)
            if not x1:
                continue
            x3 = pdiv(padd(pmul(x4, y4), pmul(x2, y1), -1), c)
            if not x3:
                continue
            zs = [scal(beta, y) for y in (y1, y2, y3, y4)]
            for sg in (1, -1):
                w = ([scal(sg, x1), x2, scal(sg, x3), x4], zs)
                if word_is_one(*w):
                    hits.append(w)
                    break
    print(f'search 2, beta={beta}: |S|={n}, {n**3} triples, {tested} pairs tested, {len(hits)} relations, {time.time()-t0:.0f} s', flush=True)
    for xs, zs in hits[:4]:
        print('     x: ' + ' | '.join(map(show, xs)) + '   z: ' + ' | '.join(map(show, zs)), flush=True)
    return hits


def all_words(L, start_u, U, V, P):
    """matrices mod P (4 arrays) of all alternating words of length L; index = base-n number of the letters"""
    n = len(U)
    M = [np.array([a], dtype=np.int64) for a in (1, 0, 0, 1)]
    for k in range(L):
        lets = U if (k % 2 == 0) == start_u else V
        a, b, c, d = (m[:, None] for m in M)
        if (k % 2 == 0) == start_u:                        # times (1 x; 0 1)
            M = [np.repeat(a, n, 1).ravel(), ((a * lets) % P + b).ravel() % P,
                 np.repeat(c, n, 1).ravel(), ((c * lets) % P + d).ravel() % P]
        else:                                              # times (1 0; z 1)
            M = [((b * lets) % P + a).ravel() % P, np.repeat(b, n, 1).ravel(),
                 ((d * lets) % P + c).ravel() % P, np.repeat(d, n, 1).ravel()]
    return M


def search3(beta, w, cmax, L):
    t0 = time.time()
    P = 2147483629
    rng = np.random.default_rng(11)
    t = int(rng.integers(10 ** 6, P - 1))
    ti = pow(t, -1, P)
    X = letters(0, w, cmax)
    Y = letters(-w, 0, cmax)
    U = np.array([sum(a * pow(t, e, P) for e, a in f.items()) % P for f in X], dtype=np.int64)
    V = np.array([beta * sum(a * pow(ti, -e, P) for e, a in f.items()) % P for f in Y], dtype=np.int64)
    n = len(X)
    mult = [np.uint64(int(rng.integers(1, 2 ** 62)) * 2 + 1) for _ in range(4)]

    def hashes(start_u):
        first = U if start_u else V
        out = []
        tail = all_words(L - 1, not start_u, U, V, P)
        for x in first:                                    # letter * tail, to save memory
            a, b, c, d = tail
            if start_u:
                m = [(a + x * c % P) % P, (b + x * d % P) % P, c, d]
            else:
                m = [a, b, (c + x * a % P) % P, (d + x * b % P) % P]
            h = np.zeros(len(a), dtype=np.uint64)
            for mm, r in zip(m, mult):
                h ^= (mm.astype(np.uint64) * r)
                h = (h << np.uint64(23)) | (h >> np.uint64(41))
            out.append(h)
        return np.concatenate(out)

    hu, hv = hashes(True), hashes(False)
    common = np.intersect1d(hu, hv)
    rel = []
    if len(common):
        def digits(i):
            ds = []
            for _ in range(L):
                ds.append(i % n)
                i //= n
            return ds[::-1]
        iu = np.flatnonzero(np.isin(hu, common[:2000]))[:4000]
        iv = np.flatnonzero(np.isin(hv, common[:2000]))[:4000]
        dv = defaultdict(list)
        for j in iv.tolist():
            dv[int(hv[j])].append(j)
        for i in iu.tolist():
            for j in dv[int(hu[i])]:
                A, B = digits(i), digits(j)
                word = [('u', X[a]) if k % 2 == 0 else ('v', scal(beta, Y[a])) for k, a in enumerate(A)]
                back = [('v', scal(beta, Y[b])) if k % 2 == 0 else ('u', X[b]) for k, b in enumerate(B)]
                full = word + [(c, neg(f)) for c, f in back[::-1]]
                xs = [f for c, f in full if c == 'u']
                zs = [f for c, f in full if c == 'v']
                assert [c for c, f in full] == ['u', 'v'] * L
                if word_is_one(xs, zs):
                    rel.append((xs, zs))
    print(f'search 3, beta={beta}: x exponents 0..{w}, |coeff| <= {cmax} ({n} letters each), length {2*L}: '
          f'{n**L} + {n**L} words, {len(common)} coincidences, {len(rel)} exact relations found among them, {time.time()-t0:.0f} s', flush=True)
    for xs, zs in rel[:2]:
        print('     x: ' + ' | '.join(map(show, xs)) + '   z: ' + ' | '.join(map(show, zs)), flush=True)
    return rel


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else '1'
    if which == '1':
        qs = letters(0, 2, 2, first_zero=True)
        ys = letters(-2, 2, 1)
        for beta in (1, 2, 3, 4, 5, 6):
            search1(beta, qs, ys, 2)
    elif which == '1big':
        qs = letters(0, 3, 2, first_zero=True)
        ys = letters(-3, 3, 1)
        for beta in (3, 4, 5):
            search1(beta, qs, ys, 3)
    elif which == '2':
        mono = [{e: c} for e in range(-2, 3) for c in (1, -1)]
        two = [{e: c, f: d} for e in range(-2, 3) for f in range(e + 1, 3) for c in (1, -1) for d in (1, -1)]
        for beta in (1, 2, 3, 4, 5):
            search2(beta, mono + two, 2)
    elif which == '3':
        for beta in (2, 3, 4, 5):
            for w, cmax, Ls in ((1, 1, (2, 3, 4, 5, 6, 7)), (1, 2, (3, 4)), (2, 1, (3, 4))):
                for L in Ls:
                    search3(beta, w, cmax, L)
    elif which == '3big':
        for beta in (4, 5):
            search3(beta, 1, 1, 8)
            search3(beta, 1, 2, 5)
            search3(beta, 2, 1, 5)
