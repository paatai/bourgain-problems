"""Audit, part 2: the Levi form of the complete function P_delta, high precision, adversarial points.

Independent of the constructor's scripts: the full N x N matrix of the Levi form is produced by automatic
differentiation of the DEFINITION of P_delta in the algebra C[w_1..w_N, wbar_1..wbar_N] truncated at bidegree (1,1)
(value, d_j, dbar_k, d_j dbar_k), with mpmath arithmetic.  No formula of Section 2.3 is used for the matrix.

Then the smallest generalized eigenvalue
      mu(z, delta) = min_v  L_{P_delta}(z; v) / ( A(z) D(z;v) m(z)^{-3/2} ),       D(z;v) = sum_j a_j |v_j|^2,
is computed (v = lowest eigenvector).  The claim (proof of Prop. 2.1(b)) is
      mu >= 4000 sqrt(3)/28 - 168 sqrt(2) = 9.8479...    whenever 0 < delta <= m.
Also reported: the lowest ordinary eigenvalue times m^{1/2} (must be > 0), and the two one-sided ratios
      min_v L[(A+delta)^{1/2}] / (A D m^{-3/2})   (claim >= sqrt(3)/28 = 0.06186),
      max_v L[E^{1/2}] / (A D m^{-3/2})           (claim <= 168 sqrt 2 = 237.6).
"""
import sys
import random
import mpmath as mp

mp.mp.dps = 60


class J:
    """jet: value, holomorphic gradient, antiholomorphic gradient, mixed second derivatives"""
    __slots__ = ('f', 'a', 'b', 'h', 'n')

    def __init__(s, f, a, b, h):
        s.f, s.a, s.b, s.h, s.n = f, a, b, h, len(a)

    def __add__(s, o):
        if not isinstance(o, J):
            return J(s.f + o, s.a, s.b, s.h)
        n = s.n
        return J(s.f + o.f, [s.a[i] + o.a[i] for i in range(n)], [s.b[i] + o.b[i] for i in range(n)],
                 [[s.h[i][j] + o.h[i][j] for j in range(n)] for i in range(n)])
    __radd__ = __add__

    def scale(s, k):
        n = s.n
        return J(k * s.f, [k * x for x in s.a], [k * x for x in s.b], [[k * x for x in row] for row in s.h])

    def __mul__(s, o):
        if not isinstance(o, J):
            return s.scale(o)
        n = s.n
        return J(s.f * o.f,
                 [s.f * o.a[i] + s.a[i] * o.f for i in range(n)],
                 [s.f * o.b[i] + s.b[i] * o.f for i in range(n)],
                 [[s.f * o.h[i][j] + s.h[i][j] * o.f + s.a[i] * o.b[j] + o.a[i] * s.b[j] for j in range(n)] for i in range(n)])
    __rmul__ = __mul__

    def __sub__(s, o):
        return s + (o.scale(mp.mpf(-1)) if isinstance(o, J) else -o)

    def compose(s, F0, F1, F2):
        n = s.n
        return J(F0, [F1 * x for x in s.a], [F1 * x for x in s.b],
                 [[F1 * s.h[i][j] + F2 * s.a[i] * s.b[j] for j in range(n)] for i in range(n)])

    def sqrt(s):
        r = mp.sqrt(s.f)
        return s.compose(r, 1 / (2 * r), -1 / (4 * r * s.f))

    def inv(s):
        return s.compose(1 / s.f, -1 / s.f ** 2, 2 / s.f ** 3)


def jets(z):
    n = len(z)
    Z = mp.mpc(0)
    O = [Z] * n
    OO = [[Z] * n for _ in range(n)]
    zs, zb = [], []
    for j in range(n):
        e = list(O)
        e[j] = mp.mpc(1)
        zs.append(J(mp.mpc(z[j]), e, list(O), [list(r) for r in OO]))
        zb.append(J(mp.conj(z[j]), list(O), e, [list(r) for r in OO]))
    return zs, zb


def functions(z, delta):
    """jets of (A+delta)^{1/2} and E^{1/2}, from the definitions"""
    zs, zb = jets(z)
    A = m = R = None
    half = mp.mpf(1) / 2
    for a, b in zip(zs, zb):
        sq = a * b
        mod = sq.sqrt()
        re = (a + b) * half
        ph = sq - mod * re
        q = (a * a + b * b) * half
        A = ph if A is None else A + ph
        m = sq if m is None else m + sq
        R = q if R is None else R + q
    E = R + (A * A) * m.inv() * 8
    return (A + delta).sqrt(), E.sqrt(), A.f.real, m.f.real, E.f.real


def matrix(rows):
    n = len(rows)
    # L(v) = sum_{j,k} h[j][k] v_j conj(v_k) = v^* M v with M[k][j] = h[j][k]
    M = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            M[k, j] = rows[j][k]
    return (M + M.H) / 2


def analyse(z, delta):
    n = len(z)
    S, G, A, m, E = functions(z, delta)
    c = [mp.re(z[j]) / abs(z[j]) for j in range(n)]
    a = [(4 - 3 * cc) / 4 for cc in c]
    MS, MG = matrix(S.h), matrix(G.h)
    MP = 4000 * MS - MG
    q = A * m ** (-mp.mpf(3) / 2)
    T = mp.matrix(n, n)
    for j in range(n):
        T[j, j] = 1 / mp.sqrt(a[j])
    out = {}
    lo = mp.eigh(MP, eigvals_only=True)
    out['lam'] = lo[0] * mp.sqrt(m)
    if q > 0:
        out['mu'] = mp.eigh(T * MP * T, eigvals_only=True)[0] / q
        out['s'] = mp.eigh(T * MS * T, eigvals_only=True)[0] / q
        out['g'] = mp.eigh(T * MG * T, eigvals_only=True)[n - 1] / q
    out['E'] = E / m
    out['A'] = A / m
    return out


def P(z, delta):
    m = sum(abs(x) ** 2 for x in z)
    A = sum(abs(x) ** 2 - abs(x) * mp.re(x) for x in z)
    E = mp.re(sum(x * x for x in z)) + 8 * A * A / m
    return 4000 * mp.sqrt(A + delta) - mp.sqrt(E)


rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def g():
    return mp.mpf(rnd.gauss(0, 1))


def point(kind, n):
    one = mp.mpf(1)
    if kind == 'generic':
        th = [mp.pi * (2 * mp.mpf(rnd.random()) - 1) for _ in range(n)]
        r = [abs(g()) + mp.mpf('1e-6') for _ in range(n)]
    elif kind == 'near cone':
        e = mp.mpf(10) ** (-rnd.uniform(1, 12))
        th = [e * g() for _ in range(n)]
        r = [abs(g()) + mp.mpf('1e-6') for _ in range(n)]
    elif kind == 'near cone, equal angles':
        e = mp.mpf(10) ** (-rnd.uniform(0.3, 12))
        th = [e * rnd.choice([-1, 1]) for _ in range(n)]
        r = [one for _ in range(n)]
    elif kind == 'near coordinate planes':
        th = [mp.pi * (2 * mp.mpf(rnd.random()) - 1) for _ in range(n)]
        r = [mp.mpf(10) ** (-rnd.uniform(0, 15)) for _ in range(n)]
    elif kind == 'one bad small coordinate':
        e = mp.mpf(10) ** (-rnd.uniform(1, 12))
        th = [e * g() for _ in range(n)]
        r = [abs(g()) + mp.mpf('0.01') for _ in range(n)]
        th[0] = mp.pi * (2 * mp.mpf(rnd.random()) - 1)
        r[0] = mp.mpf(10) ** (-rnd.uniform(0, 12))
    elif kind == 'A close to m/4':
        # all cos = 1 - q with q near 1/4 or 1/5, small perturbation
        q = mp.mpf(rnd.choice([0.25, 0.2, 0.22, 0.3])) + mp.mpf(10) ** (-rnd.uniform(1, 6)) * g()
        th = [mp.acos(1 - q) * rnd.choice([-1, 1]) * (1 + mp.mpf(10) ** (-rnd.uniform(1, 8)) * g()) for _ in range(n)]
        r = [one * (1 + mp.mpf(rnd.random())) for _ in range(n)]
    elif kind == 'negative cone':
        e = mp.mpf(10) ** (-rnd.uniform(0, 12))
        th = [mp.pi - e * abs(g()) for _ in range(n)]
        r = [abs(g()) + mp.mpf('1e-6') for _ in range(n)]
    elif kind == 'mixed: part on the cone, part negative':
        e = mp.mpf(10) ** (-rnd.uniform(1, 12))
        th = [(e * g() if rnd.random() < 0.6 else mp.pi - e * abs(g())) for _ in range(n)]
        r = [mp.mpf(10) ** (-rnd.uniform(0, 6)) for _ in range(n)]
    elif kind == 'imaginary axis':
        th = [mp.pi / 2 * rnd.choice([-1, 1]) * (1 + mp.mpf(10) ** (-rnd.uniform(0, 8)) * g()) for _ in range(n)]
        r = [abs(g()) + mp.mpf('1e-6') for _ in range(n)]
    return [r[j] * mp.expjpi(th[j] / mp.pi) for j in range(n)]


kinds = ['generic', 'near cone', 'near cone, equal angles', 'near coordinate planes', 'one bad small coordinate',
         'A close to m/4', 'negative cone', 'mixed: part on the cone, part negative', 'imaginary axis']

if __name__ == '__main__':
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    print("digits", mp.mp.dps, " trials per kind", trials)
    # validation of the AD matrix against the plain definition, by circle averages with 60 digits
    dev = mp.mpf(0)
    for _ in range(20):
        n = rnd.choice([1, 2, 3, 4])
        z = point('generic', n)
        m = sum(abs(x) ** 2 for x in z)
        d = m * mp.mpf(rnd.random())
        S, G, *_ = functions(z, d)
        v = [mp.mpc(g(), g()) for _ in range(n)]
        L = sum((4000 * S.h[j][k] - G.h[j][k]) * v[j] * mp.conj(v[k]) for j in range(n) for k in range(n))
        h = min(abs(x) for x in z) * mp.mpf(10) ** (-12)
        K = 12
        av = sum(P([z[j] + h * mp.expjpi(mp.mpf(2 * k) / K) * v[j] for j in range(n)], d) for k in range(K)) / K
        dev = max(dev, abs((av - P(z, d)) / h ** 2 - L) / abs(L))
    print("AD matrix against circle averages of the definition: max relative deviation", mp.nstr(dev, 3))
    glob = {'mu': mp.inf, 's': mp.inf, 'g': -mp.inf, 'lam': mp.inf, 'E': mp.inf}
    for kind in kinds:
        w = {'mu': mp.inf, 's': mp.inf, 'g': -mp.inf, 'lam': mp.inf, 'E': mp.inf}
        for tr in range(trials):
            n = rnd.choice([1, 2, 3, 4, 6, 9])
            z = point(kind, n)
            m = sum(abs(x) ** 2 for x in z)
            A = sum(abs(x) ** 2 - abs(x) * mp.re(x) for x in z)
            d = m * rnd.choice([mp.mpf(1), mp.mpf(10) ** (-rnd.uniform(0, 30)), A / m if A > 0 else mp.mpf(1)])
            d = min(d, m)
            o = analyse(z, d)
            for k in ('mu', 's', 'lam', 'E'):
                if k in o:
                    w[k] = min(w[k], o[k])
            if 'g' in o:
                w['g'] = max(w['g'], o['g'])
        for k in ('mu', 's', 'lam', 'E'):
            glob[k] = min(glob[k], w[k])
        glob['g'] = max(glob['g'], w['g'])
        print("%-40s min mu %-11s min|z|*lam_min %-11s min L_sqrtA ratio %-10s max L_sqrtE ratio %-10s min E/m %s" % (
            kind, mp.nstr(w['mu'], 6), mp.nstr(w['lam'], 4), mp.nstr(w['s'], 5), mp.nstr(w['g'], 5), mp.nstr(w['E'], 5)), flush=True)
    print("ALL: min mu = %s (claimed >= 9.8479), min |z| lam_min = %s, ratio1 >= %s (claim 0.06186), ratio2 <= %s (claim 237.59), E/m >= %s (claim 1/2)" % tuple(
        mp.nstr(glob[k], 6) for k in ('mu', 'lam', 's', 'g', 'E')))
