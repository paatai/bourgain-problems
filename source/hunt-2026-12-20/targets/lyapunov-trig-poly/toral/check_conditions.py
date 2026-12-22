# Consistency check of the necessary conditions of the theorem on explicit potentials with a zero of the exponent.
# Families: Theorem 2 of the paper (all traces), Remark 15(1) (even trace), Remark 15(2) (odd trace).
# Everything except the comparison of k.v (double precision, tolerance 1e-9) is exact integer arithmetic.
import itertools, math
from fractions import Fraction as Fr

def rmul(k, A):
    a, b, c, d = A
    return (k[0]*a + k[1]*c, k[0]*b + k[1]*d)

def U(m):
    """exponents of the Chebyshev polynomial U_m(cos y) as {j: coefficient of e^{ijy}}"""
    if m >= 0: return {m - 2*j: 1 for j in range(m + 1)}
    if m == -1: return {}
    return {k: -v for k, v in U(-m - 2).items()}

def add(p, q, s=1):
    r = dict(p)
    for k, v in q.items(): r[k] = r.get(k, 0) + s*v
    return {k: v for k, v in r.items() if v}

def mul(p, q):
    r = {}
    for (a, x), (b, y) in itertools.product(p.items(), q.items()):
        k = (a[0] + b[0], a[1] + b[1]); r[k] = r.get(k, 0) + x*y
    return {k: v for k, v in r.items() if v}

def sub(p, form):
    """p = {j: coef} in the variable y = form (pair of rationals, coefficients of theta_0, theta_1)"""
    return {(j*form[0], j*form[1]): v for j, v in p.items()}

def to_freq(p, w, wA):
    r = {}
    for (i, j), v in p.items():
        k = (i*w[0] + j*wA[0], i*w[1] + j*wA[1])
        assert all(Fr(t).denominator == 1 for t in k)
        k = (int(k[0]), int(k[1])); r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}

H = Fr(1, 2)
def theorem2(A, w):
    t = A[0] + A[3]
    p = mul(sub(U(t - 2), (H, H)), sub(U(t), (H, -H)))
    return to_freq(add(p, {(0, 0): 1}, -1), w, rmul(w, A))

def even_family(A, w):
    # u_n = sin th_n, th_{n+1}+th_{n-1} = t th_n = 2 m th_n:  u_{n+1}+u_{n-1} = 2 sin(m th_0) cos((th_1-th_{-1})/2)
    # divided by sin th_0:  2 U_{m-1}(cos th_0) cos(th_1 - m th_0)
    t = A[0] + A[3]; assert t % 2 == 0; m = t//2
    c = {(-m, 1): 1, (m, -1): 1}
    return to_freq(mul(sub(U(m - 1), (1, 0)), c), w, rmul(w, A))

def odd_family(A, w):
    # paper, Remark 15(2): a = U_{(D+t)/2-1}(cos s) U_{(t+1)/2-1}(cos r)-type formula; built here from the solution itself
    # u_n = sin(pi p_n) sin(pi q_n) with p_n = w A^n x, q_n = p_{n+1}-p_{n-1};  a = (u_1+u_{-1})/u_0 by exact division
    t = A[0] + A[3]; assert t % 2 == 1
    # in units of theta_0, theta_1 (theta = 2 pi p):  p_{-1} = t p_0 - p_1
    def P(n):
        v = {0: (1, 0), 1: (0, 1)}
        for i in range(2, n + 1): v[i] = tuple(t*a - b for a, b in zip(v[i-1], v[i-2]))
        for i in range(-1, n - 1, -1): v[i] = tuple(t*a - b for a, b in zip(v[i+1], v[i+2]))
        return v[n]
    def q(n): return tuple(a - b for a, b in zip(P(n + 1), P(n - 1)))
    def uu(n):
        p, r = P(n), q(n)
        # sin(P/2) sin(Q/2) = -(1/4)(e^{iP/2}-e^{-iP/2})(e^{iQ/2}-e^{-iQ/2})
        f = {tuple(H*x for x in p): 1, tuple(-H*x for x in p): -1}
        g = {tuple(H*x for x in r): 1, tuple(-H*x for x in r): -1}
        return mul(f, g)
    num = add(uu(1), uu(-1)); den = uu(0)
    # exact division in the ring of Laurent polynomials, by leading terms in the lexicographic order
    quo = {}; rem = dict(num); lead = max(den)
    for _ in range(100000):
        if not rem: break
        k = max(rem); e = (k[0] - lead[0], k[1] - lead[1]); v = Fr(rem[k], den[lead])
        assert v.denominator == 1
        quo[e] = quo.get(e, 0) + int(v)
        rem = add(rem, {(e[0] + d[0], e[1] + d[1]): int(v)*x for d, x in den.items()}, -1)
    assert not rem
    return to_freq(quo, w, rmul(w, A))

def conditions(A, f):
    """returns the list of violated conditions of the theorem for the potential f at |lambda| = 1"""
    a, b, c, d = A; t = a + d; sg = 1 if t > 0 else -1
    mu = (t + sg*math.sqrt(t*t - 4))/2
    # right eigenvectors: (b, mu - a) if b != 0; b != 0 always for hyperbolic A in SL_2(Z)
    vu = (b, mu - a); vs = (b, 1/mu - a)
    dot = lambda k, v: k[0]*v[0] + k[1]*v[1]
    ks_ = [k for k in f if k != (0, 0)]
    assert all(f.get((-k[0], -k[1])) == f[k] for k in ks_)
    ku = max(ks_, key=lambda k: dot(k, vu)); ks = max(ks_, key=lambda k: dot(k, vs))
    bad = []
    if abs(f[ku]) != 1 or abs(f[ks]) != 1: bad.append('modulus')
    wu, ws = dot(ku, vu), dot(ks, vs)
    if abs(dot(ku, vs)) > ws/abs(mu) + 1e-9*(1 + ws): bad.append('ineq s')
    if abs(dot(ks, vu)) > wu/abs(mu) + 1e-9*(1 + wu): bad.append('ineq u')
    # k in Z^2 (A - sg I)  <=>  k (A - sg I)^{-1} integral;  adj/det
    B = (a - sg, b, c, d - sg); det = B[0]*B[3] - B[1]*B[2]
    assert abs(det) == abs(t) - 2
    adj = (B[3], -B[1], -B[2], B[0])
    inl = lambda k: all(x % det == 0 for x in rmul(k, adj))
    if not (inl((ks[0] + ku[0], ks[1] + ku[1])) or inl((ks[0] - ku[0], ks[1] - ku[1]))): bad.append('lattice')
    if t > 0:
        if f[ku] != f[ks]: bad.append('sign')
        if not inl((2*ku[0], 2*ku[1])): bad.append('2k_u')
    return bad, ku, ks, det

if __name__ == '__main__':
    R = range(-6, 7)
    mats = []
    for a, b, c in itertools.product(R, R, R):
        for d in range(-12, 13):
            if a*d - b*c == 1 and 3 <= abs(a + d) <= 9: mats.append((a, b, c, d))
    ws = [(1, 0), (0, 1), (1, 1), (2, -1), (1, 3)]
    cnt = {}
    for A in mats:
        t = A[0] + A[3]
        for w in ws:
            fams = [('Theorem 2', theorem2)] + ([('even', even_family)] if t % 2 == 0 else ([('odd', odd_family)] if abs(t) <= 5 else []))
            for name, F in fams:
                f = F(A, w); bad, ku, ks, det = conditions(A, f)
                key = (name, t); cnt.setdefault(key, [0, 0, 0]); cnt[key][0] += 1
                if bad: cnt[key][1] += 1; print('VIOLATION', name, A, w, bad, ku, ks)
                if abs(det) > 1: cnt[key][2] += 1
    for k in sorted(cnt): print(k, 'pairs %d, violations %d, pairs with a non-trivial lattice %d' % tuple(cnt[k]))
    print('total', sum(v[0] for v in cnt.values()), 'violations', sum(v[1] for v in cnt.values()))
    # how strong are the conditions? random symmetric potentials with all coefficients 1
    import random
    random.seed(1)
    for A in [(2, 1, 1, 1), (2, 1, 3, 2), (3, 1, 5, 2), (-2, -1, -1, -1), (-3, -1, -5, -2)]:
        n = ok = 0
        for _ in range(4000):
            m = random.randint(1, 5); f = {}
            for _ in range(m):
                k = (random.randint(-4, 4), random.randint(-4, 4))
                if k != (0, 0): f[k] = 1; f[(-k[0], -k[1])] = 1
            if not f: continue
            n += 1; ok += not conditions(A, f)[0]
        print('random potentials, coefficients 1:', A, 'conditions satisfied by', ok, 'of', n)
