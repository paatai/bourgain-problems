#!/usr/bin/env python3
"""P334, combined version: do the signs and conventions of the merged text fit together?

Exact arithmetic with trigonometric polynomials on T^2 (dictionary frequency -> coefficient).
For f of (1.7), all hyperbolic A with entries at most 5 and |tr A| <= 7, and several w:
 1. (1.6) holds with eps = -1, lambda = 1, E = 0, U = cos theta_0 - cos theta_1 (Section 1.5),
 2. for -f it holds with eps = +1, that is U(Ax) + U(A^{-1}x) = (E - lambda f) U with lambda = -1 (Section 1.7),
 3. conditions of Theorem 3(b): moduli, the two inequalities in (1.5), the lattice, and for tr A > 0
    lambda c_{k_u} = lambda c_{k_s} = -eps (Section 14.2) and 2 k_u in Z^2(A - I),
 4. Proposition 26(i) with a = E - lambda f and c = eps: |a_s| = |c| = 1/|a_u|, and a_s = c, a_u = 1/c for tr A > 0.
Then: Remark 32(4), and an f for which the values +-1/|c_{k_u}| lie inside Herman's range (fix R1).
"""
from fractions import Fraction as Fr
import itertools
import math

H = Fr(1, 2)


def mul(p, q):
    r = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            k = (a + c, b + d)
            r[k] = r.get(k, 0) + x * y
    return {k: v for k, v in r.items() if v != 0}


def add(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v != 0}


def scal(c, p):
    return {k: c * v for k, v in p.items() if c * v != 0}


def row(k, M):
    return (k[0] * M[0][0] + k[1] * M[1][0], k[0] * M[0][1] + k[1] * M[1][1])


def inv(M):
    (a, b), (c, d) = M
    D = Fr(a * d - b * c)
    return ((d / D, -b / D), (-c / D, a / D))


def comp(p, M):
    """x -> p(Mx)"""
    return {row(k, M): v for k, v in p.items()}


def cheb(m, k):
    """U_m(cos s), s = 2 pi k.x"""
    if m == -1:
        return {}
    if m < -1:
        return scal(-1, cheb(-m - 2, k))
    r = {}
    for j in range(m + 1):
        f = (k[0] * (m - 2 * j), k[1] * (m - 2 * j))
        r[f] = r.get(f, 0) + 1
    return r


def cos(k):
    return add({k: H}, {(-k[0], -k[1]): H})


def potential(A, w):
    t = A[0][0] + A[1][1]
    w1 = row(w, A)
    p = ((w[0] + w1[0]) * H, (w[1] + w1[1]) * H)
    m = ((w[0] - w1[0]) * H, (w[1] - w1[1]) * H)
    return add(mul(cheb(t - 2, p), cheb(t, m)), {(Fr(0), Fr(0)): 1}, -1)


def extreme(p, v):
    return max(p, key=lambda k: float(k[0]) * v[0] + float(k[1]) * v[1])


def dot(k, v):
    return float(k[0]) * v[0] + float(k[1]) * v[1]


def eig(A):
    (a, b), (c, d) = A
    t = a + d
    s = math.sqrt(t * t - 4)
    mu = (t + s) / 2 if t > 0 else (t - s) / 2
    return mu, (b, mu - a), (b, 1 / mu - a)


def main():
    n = bad = 0
    ws = [(1, 0), (0, 1), (1, -1), (2, 1), (-1, 3)]
    for a, b, c, d in itertools.product(range(-5, 6), repeat=4):
        if a * d - b * c != 1 or not 3 <= abs(a + d) <= 7:
            continue
        A = ((a, b), (c, d))
        Ai = inv(A)
        s = 1 if a + d > 0 else -1
        mu, vu, vs = eig(A)
        for w in ws:
            w = (Fr(w[0]), Fr(w[1]))
            f = potential(A, w)
            U = add(cos(w), cos(row(w, A)), -1)
            left = add(comp(U, A), comp(U, Ai))
            ok = [all(x.denominator == 1 for k in f for x in k)]
            ok.append(all(v == f.get((-k[0], -k[1])) for k, v in f.items()))
            ok.append(left == scal(-1, mul(scal(-1, f), U)))          # eps = -1, lambda = 1, E = 0
            ok.append(left == mul(f, U))                               # eps = +1, lambda = -1, E = 0
            ku, ks = extreme(f, vu), extreme(f, vs)
            cu, cs = f[ku], f[ks]
            du, ds = dot(ku, vu), dot(ks, vs)
            ok.append(du > 0 and ds > 0 and abs(cu) == 1 == abs(cs))
            ok.append(abs(dot(ku, vs)) <= ds / abs(mu) * (1 + 1e-9))
            ok.append(abs(dot(ks, vu)) <= du / abs(mu) * (1 + 1e-9))
            B = inv(((a - s, b), (c, d - s)))
            latt = lambda k: all(x.denominator == 1 for x in map(Fr, row(k, B)))
            ok.append(latt((ks[0] - ku[0], ks[1] - ku[1])) or latt((ks[0] + ku[0], ks[1] + ku[1])))
            if s > 0:
                ok.append(cu == cs == 1)                               # = -eps
                ok.append(latt((2 * ku[0], 2 * ku[1])))
                ok.append(-cs == -1 and -cu == -1)                     # a_s = c, a_u = 1/c with c = eps = -1
            n += 1
            if not all(ok):
                bad += 1
                print("PROBLEM", A, w, ok)
    print("pairs (A, w) checked:", n, " problems:", bad)

    # the example of Section 1.5
    A = ((2, 1), (1, 1))
    f = potential(A, (Fr(1), Fr(0)))
    v = {}
    for k in [(1, 0), (0, 1), (2, 1), (3, 2)]:
        v[(Fr(k[0]), Fr(k[1]))] = 1
        v[(Fr(-k[0]), Fr(-k[1]))] = 1
    print("cat map, w = (1,0): f = v - 1:", f == add(v, {(Fr(0), Fr(0)): 1}, -1))

    # Remark 32(4)
    A = ((-2, -1), (-1, -1))
    f = potential(A, (Fr(1), Fr(0)))
    al = (Fr(-2, 5), Fr(1, 5))
    img = ((A[0][0] - 1) * al[0] + A[0][1] * al[1], A[1][0] * al[0] + (A[1][1] - 1) * al[1])
    mu, vu, vs = eig(A)
    ku = extreme(f, vu)
    print("Remark 32(4): (A-I)alpha =", tuple(map(str, img)), " k_u = +-", tuple(map(str, ku)),
          " coefficient", f[ku], " phase of f(x+alpha) at (3,2): e(", 3 * al[0] + 2 * al[1], ")")

    # an f with the exceptional values of Theorem 3(a) inside Herman's range
    A = ((2, 1), (1, 1))
    f = {(1, 0): 1, (-1, 0): 1, (0, 1): 3, (0, -1): 3}
    mu, vu, vs = eig(A)
    ku, ks = extreme(f, vu), extreme(f, vs)
    print("f = 2 cos 2 pi x_1 + 6 cos 2 pi x_2, cat map: k_u =", ku, " k_s =", ks,
          " 1/|c_ku| =", Fr(1, f[ku]), " end of Herman's range: 1/max =", Fr(1, max(f[ku], f[ks])))


if __name__ == "__main__":
    main()
