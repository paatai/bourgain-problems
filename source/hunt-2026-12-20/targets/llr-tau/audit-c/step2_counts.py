"""Check of Section 7, Step 2 of CONSTRUCTOR.md on a coefficient ring with K_0 != Q and r = 1.

  A = Z[s, x, y] / (s^2 - 2, y^2 - x^3 - s x - 1),   t_1 = x,  R = Z[x],  omega = (1, s, y, s y), w = 4, m = 1, K_0 = Q(sqrt 2).
  Gamma_1 = < u, v > in SL(2,A),  u = (1 x; 0 1), v = (1 0; y+s 1),  S_1 = {1, u^+-1, v^+-1}, k = 5.
  f = (1, X11, X12, X21, X22), D = 5  (monomials of degree <= 1; the real M_0 is much larger, the argument is the same).

(a) #Hom(A,F_p) = sum over s0 with s0^2 = 2 of #{(x0,y0) : y0^2 = x0^3 + s0 x0 + 1}: >= p/2 for p = +-1 mod 8 (P = primes with a
    degree-one prime of K_0), = 0 for p = +-3 mod 8.
(b) (7.1): for random a != 0 the last non-zero coefficient c_i of the characteristic polynomial of M_a is a multiple of a in A; also for
    a redundant system of generators (w = 5, omega_5 = 1), where M_a is not unique and det M_a can vanish.
(c) (7.2): #{phi : phi(a) = 0} <= w deg(q_a) for a = det(v(gamma_1),...,v(gamma_5)), gamma_j random products of l elements of S_1.
(d) deg q_a and log |q_a| grow at most linearly in l, and stay below the bounds w u delta_0 and 2^w w! Y_1^w of the text.
"""
import math
import random
import time

random.seed(3)

# ---- Z[x] : lists of ints, lowest degree first ----
def norm(f):
    while f and f[-1] == 0:
        f.pop()
    return f

def padd(f, g):
    n = max(len(f), len(g))
    return norm([(f[i] if i < len(f) else 0) + (g[i] if i < len(g) else 0) for i in range(n)])

def pneg(f):
    return [-c for c in f]

def pmul(f, g):
    if not f or not g:
        return []
    r = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                r[i + j] += a * b
    return norm(r)

def pscale(f, c):
    return norm([c * a for a in f])

def l1(f):
    return sum(abs(c) for c in f)

def peval(f, x, p):
    r = 0
    for c in reversed(f):
        r = (r * x + c) % p
    return r

# ---- A : 4-tuples of elements of Z[x], coordinates with respect to 1, s, y, sy ----
ZERO = ([], [], [], [])
ONE = ([1], [], [], [])
SS = ([], [1], [], [])
XX = ([0, 1], [], [], [])
YY = ([], [], [1], [])
CUB = [1, 0, 0, 1]      # x^3 + 1
LIN = [0, 1]            # x      (y^2 = CUB + s LIN)

def aadd(a, b):
    return tuple(padd(p, q) for p, q in zip(a, b))

def aneg(a):
    return tuple(pneg(p) for p in a)

def smul(a, b):         # product in Z[x][s], pairs
    return (padd(pmul(a[0], b[0]), pscale(pmul(a[1], b[1]), 2)), padd(pmul(a[0], b[1]), pmul(a[1], b[0])))

def amul(a, b):
    a0, a1, b0, b1 = a[:2], a[2:], b[:2], b[2:]
    hh = smul(a1, b1)
    hh = smul(hh, (CUB, LIN))
    lo = smul(a0, b0)
    m1, m2 = smul(a0, b1), smul(a1, b0)
    return (padd(lo[0], hh[0]), padd(lo[1], hh[1]), padd(m1[0], m2[0]), padd(m1[1], m2[1]))

def is0(a):
    return all(not p for p in a)

def aeval(a, s0, x0, y0, p):
    c = [peval(f, x0, p) for f in a]
    return (c[0] + c[1] * s0 + c[2] * y0 + c[3] * s0 * y0) % p

BASIS = [ONE, SS, YY, amul(SS, YY)]

def Mat(a):
    """rows: a * omega_i in the basis"""
    return [list(amul(a, b)) for b in BASIS]

def det_ring(M, add, mul, neg, zero, one):
    """determinant by the Leibniz/Laplace expansion with memo over column subsets (no division)"""
    n = len(M)
    from functools import lru_cache
    @lru_cache(None)
    def go(i, mask):
        if i == n:
            return one
        r = zero
        sg = 1
        for j in range(n):
            if mask >> j & 1:
                t = mul(M[i][j], go(i + 1, mask & ~(1 << j)))
                r = add(r, t if sg == 1 else neg(t))
                sg = -sg
        return r
    return go(0, (1 << n) - 1)

def charpoly_coeffs(M):
    """c_0 = 1, c_1, ..., c_w with det(T - M) = sum c_i T^(w-i): signed sums of principal minors"""
    import itertools
    w = len(M)
    out = [[1]]
    for i in range(1, w + 1):
        tot = []
        for I in itertools.combinations(range(w), i):
            sub = [[tuple(M[a][b]) for b in I] for a in I]
            d = det_ring(sub, lambda f, g: tuple(padd(list(f), list(g))), lambda f, g: tuple(pmul(list(f), list(g))), lambda f: tuple(pneg(f)), (), (1,))
            tot = padd(tot, list(d))
        out.append(tot if i % 2 == 0 else pneg(tot))
    return out

def check71(a, M):
    """a^i + c_1 a^(i-1) + ... + c_i = 0 for the largest i with c_i != 0; returns i, c_i"""
    c = charpoly_coeffs(M)
    i = max(j for j in range(len(c)) if c[j])
    acc = ZERO
    for j in range(i + 1):             # Horner
        acc = aadd(amul(acc, a), (list(c[j]), [], [], []))
    assert is0(acc), "a does not satisfy the truncated characteristic equation"
    assert i >= 1
    # c_i = -a (a^{i-1} + c_1 a^{i-2} + ... + c_{i-1}):
    acc = ZERO
    for j in range(i):
        acc = aadd(amul(acc, a), (list(c[j]), [], [], []))
    assert aneg(amul(a, acc)) == (list(c[i]), [], [], []), "(7.1) fails"
    return i, c[i]

def homs(p):
    r = [s0 for s0 in range(p) if (s0 * s0 - 2) % p == 0]
    sq = {}
    for y in range(p):
        sq.setdefault(y * y % p, []).append(y)
    return [(s0, x0, y0) for s0 in r for x0 in range(p) for y0 in sq.get((x0 ** 3 + s0 * x0 + 1) % p, [])]

def mmul(P, Q):
    return [[aadd(amul(P[i][0], Q[0][j]), amul(P[i][1], Q[1][j])) for j in range(2)] for i in range(2)]

YS = aadd(YY, SS)
GEN = [[[ONE, ZERO], [ZERO, ONE]],
       [[ONE, XX], [ZERO, ONE]], [[ONE, aneg(XX)], [ZERO, ONE]],
       [[ONE, ZERO], [YS, ONE]], [[ONE, ZERO], [aneg(YS), ONE]]]

def freeze(a):
    return tuple(tuple(f) for f in a)

def thaw(a):
    return tuple(list(f) for f in a)

def main():
    t0 = time.time()
    print("(a) number of homomorphisms A -> F_p")
    prim = [p for p in range(5, 1300) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    lo = 9
    for p in prim:
        n = len(homs(p))
        if p % 8 in (1, 7):
            lo = min(lo, n / p)
            assert n >= p / 2
        else:
            assert n == 0
    print(f"    primes 5..{prim[-1]}: p = +-1 mod 8: #Hom >= {lo:.3f} p;  p = +-3 mod 8: #Hom = 0")

    print("(b) (7.1) for random a, minimal and redundant generators")
    ri = lambda: norm([random.randint(-3, 3) for _ in range(random.randint(0, 3))])
    small_i = 0
    for _ in range(300):
        a = (ri(), ri(), ri(), ri())
        if is0(a):
            continue
        M = Mat(a)
        i, c = check71(a, M)
        assert i == 4
        # redundant system omega_5 = omega_1 = 1: rows may use column 1 or column 5 or a mixture g, coefficient - g
        M5 = []
        for r in [M[0], M[1], M[2], M[3], M[0]]:
            g = ri() if random.random() < 0.6 else []
            M5.append([padd(r[0], pneg(g)), r[1], r[2], r[3], g])
        i5, c5 = check71(a, M5)
        small_i += i5 < 5
    print(f"    300 random a: identity c_i in aA holds; with the redundant system det M_a = 0 occurred {small_i} times")

    print("(c), (d) determinants a = det(v(gamma_1),...,v(gamma_5)), gamma_j products of l elements of S_1")
    # constants of the text: X_0 = entries of the generators; delta_0, Y_0 for the matrices M_x, x in X_0
    X0 = [ONE, ZERO, XX, aneg(XX), YS, aneg(YS)]
    delta0 = max([len(f) - 1 for x in X0 for row in Mat(x) for f in row if f] + [1])
    Y0 = max(l1(f) for x in X0 for row in Mat(x) for f in row)
    N, D, M0, w = 2, 5, 1, 4
    print(f"    delta_0={delta0}, Y_0={Y0}")
    tests = [p for p in prim if p % 8 in (1, 7)][5:60:9]
    H = {p: homs(p) for p in tests}
    for l in (1, 2, 3, 4, 6, 8, 12):
        mxdeg = mxlog = 0
        viol = cnt = 0
        worst = 0
        for _ in range(40 if l <= 6 else 15):
            rows = []
            for _ in range(5):
                P = GEN[0]
                for _ in range(l):
                    P = mmul(P, random.choice(GEN))
                rows.append([freeze(ONE), freeze(P[0][0]), freeze(P[0][1]), freeze(P[1][0]), freeze(P[1][1])])
            a = thaw(det_ring(rows, lambda f, g: freeze(aadd(thaw(f), thaw(g))), lambda f, g: freeze(amul(thaw(f), thaw(g))),
                              lambda f: freeze(aneg(thaw(f))), freeze(ZERO), freeze(ONE)))
            if is0(a):
                continue
            i, q = check71(a, Mat(a))
            cnt += 1
            mxdeg = max(mxdeg, len(q) - 1)
            mxlog = max(mxlog, math.log(l1(q)))
            for p in tests:
                if any(c % p for c in q):
                    z = sum(1 for (s0, x0, y0) in H[p] if aeval(a, s0, x0, y0, p) == 0)
                    if z > w * (len(q) - 1):
                        viol += 1
                    if len(q) > 1:
                        worst = max(worst, z / (w * (len(q) - 1)))
        u = l * M0 * D
        logY1 = math.log(math.factorial(D)) + u * math.log(N) + u * math.log(w * Y0)
        bdeg, blog = w * u * delta0, w * math.log(2) + math.log(math.factorial(w)) + w * logY1
        assert mxdeg <= bdeg and mxlog <= blog and viol == 0
        print(f"    l={l:2d}: {cnt:2d} non-zero dets; max deg q_a = {mxdeg:3d} (bound {bdeg}), max log|q_a| = {mxlog:6.1f} (bound {blog:.0f}); "
              f"(7.2) violated {viol} times, largest quotient {worst:.2f}", flush=True)
    print(f"all assertions passed [{time.time()-t0:.0f}s]")

if __name__ == "__main__":
    main()
