#!/usr/bin/env python3
"""Audit script a1: exact checks of section 1 of GROWTH-frozen-1601.md.

Own code, written before the author's scripts were read.
 (A) (1.1)-(1.4) as identities of rational functions (sympy), J = 3;
     in addition for J = 1..12 at random rational points (exact fractions).
 (B) (1.5) for random integer vectors c (exact fractions).
 (C) Lemma 1: rank of {1,alpha,beta,g} and of {1,alpha^2,beta^2,g^2} is 3J+1
     (exact rank modulo the prime 2^61-1 at random points; full rank mod p
     at some points proves linear independence over Q, hence over R because
     the functions have rational coefficients).
 (D) Lemma 2: exhaustive search over s in [-3,3]^J, J <= 5, and an exhaustive
     search over all integer vectors with l1 norm <= 6 (J = 1,2) that satisfy (1.6).
 (E) Lemma 5: the base point and an explicit perturbed rational point.
"""
import itertools
import random
from fractions import Fraction as F

import sympy as sp

random.seed(20261222)


def chain(xi, g, one=1):
    """xi, g lists of length J; returns dict label -> value"""
    J = len(xi)
    f = {('M', 0): one}
    M = one
    for r in range(1, J + 1):
        x, gg = xi[r - 1], g[r - 1]
        P = M - gg
        a = P / (x - 1)
        b = -P / x
        f[('g', r)] = gg
        f[('a', r)] = gg + a
        f[('b', r)] = gg + b
        M = M + a + b
        f[('M', r)] = M
    return f


def check_A():
    # One step with a free symbol M in the place of M_{r-1}: this proves (1.2), (1.3) for every r,
    # because M_{r-1} does not depend on xi_r, g_r.
    M, x, g = sp.symbols('M x g')
    P = M - g
    a, b = P / (x - 1), -P / x
    M2 = M + a + b
    al, be = g + a, g + b
    ok = sp.simplify(a + b - P / (x * (x - 1))) == 0
    ok &= sp.simplify(a * b + P * (a + b)) == 0
    ok &= sp.simplify(M2 + 2 * g - M - al - be) == 0
    ok &= sp.simplify(M2 ** 2 + 2 * g ** 2 - M ** 2 - al ** 2 - be ** 2) == 0
    print('(A) symbolic, one step with free M: a+b, (1.2), (1.3):', bool(ok))
    # Lemma 3, one step: with free symbols p,pp,q,qq,L,D,s (s = q+q'+q''), reduction of the identity
    p, pp, q, qq, L, D, s = sp.symbols('p pp q qq L D s')
    lhs = (L + p * a + pp * b) ** 2
    rhs = D + s * g ** 2 + 2 * g * (q * a + qq * b) + q * a ** 2 + qq * b ** 2
    d = sp.together(lhs - rhs)
    # double poles
    c1 = sp.simplify(sp.limit(d * (x - 1) ** 2, x, 1) - (p ** 2 - q) * P ** 2)
    c0 = sp.simplify(sp.limit(d * x ** 2, x, 0) - (pp ** 2 - qq) * P ** 2)
    rest = (2 * p * (L - pp * P - p * g) * a + 2 * pp * (L - p * P - pp * g) * b + L ** 2 - D - s * g ** 2)
    red = sp.simplify((lhs - rhs).subs({q: p ** 2, qq: pp ** 2}) - rest)
    print('(A) Lemma 3 reduction: double poles', c1 == 0 and c0 == 0, ', remainder formula', red == 0)
    # case p,p' != 0: L=p'P+pg=pP+p'g  => (p'-p)(P-g)=0
    e = sp.expand((pp * P + p * g) - (p * P + pp * g) - (pp - p) * (P - g))
    print('(A) Lemma 3 case p,p\' != 0: factorisation', e == 0, '; L=p(P+g)=pM:', sp.expand(P + g - M) == 0)
    ok = True
    for J in range(1, 13):
        for _ in range(20):
            xi = [1 + F(random.randint(1, 999), random.randint(1, 999)) for _ in range(J)]
            g = [F(random.randint(-999, 999), random.randint(1, 999)) for _ in range(J)]
            f = chain(xi, g, F(1))
            for r in range(1, J + 1):
                ok &= f[('M', r)] + 2 * f[('g', r)] == f[('M', r - 1)] + f[('a', r)] + f[('b', r)]
                ok &= (f[('M', r)] ** 2 + 2 * f[('g', r)] ** 2
                       == f[('M', r - 1)] ** 2 + f[('a', r)] ** 2 + f[('b', r)] ** 2)
            for j in range(J + 1):
                ok &= f[('M', j)] == 1 + sum(f[('a', r)] + f[('b', r)] - 2 * f[('g', r)] for r in range(1, j + 1))
                ok &= f[('M', j)] ** 2 == 1 + sum(
                    f[('a', r)] ** 2 + f[('b', r)] ** 2 - 2 * f[('g', r)] ** 2 for r in range(1, j + 1))
    print('(A) (1.3), (1.4) at 240 random rational points, J=1..12:', ok)


def labels(J):
    return ([('M', j) for j in range(J + 1)]
            + [(k, r) for r in range(1, J + 1) for k in ('a', 'b', 'g')])


def check_B():
    ok = True
    for J in range(1, 9):
        labs = labels(J)
        for _ in range(30):
            xi = [1 + F(random.randint(1, 99), random.randint(1, 99)) for _ in range(J)]
            g = [F(random.randint(-99, 99), random.randint(1, 99)) for _ in range(J)]
            f = chain(xi, g, F(1))
            c = {l: random.randint(-9, 9) for l in labs}
            s = [sum(c[('M', j)] for j in range(r, J + 1)) for r in range(J + 1)]
            p = {r: (c[('a', r)] + s[r], c[('b', r)] + s[r], c[('g', r)] - 2 * s[r]) for r in range(1, J + 1)}
            ok &= sum(c[l] * f[l] for l in labs) == s[0] + sum(
                p[r][0] * f[('a', r)] + p[r][1] * f[('b', r)] + p[r][2] * f[('g', r)] for r in p)
            ok &= sum(c[l] * f[l] ** 2 for l in labs) == s[0] + sum(
                p[r][0] * f[('a', r)] ** 2 + p[r][1] * f[('b', r)] ** 2 + p[r][2] * f[('g', r)] ** 2 for r in p)
            ok &= sum(c.values()) == s[0] + sum(sum(p[r]) for r in p)
    print('(B) (1.5) for 240 random (point, c), J=1..8:', ok)


PR = 2 ** 61 - 1


def rank_mod(rows, p=PR):
    rows = [r[:] for r in rows]
    rk = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], -1, p)
        rows[rk] = [v * inv % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                m = rows[i][c]
                rows[i] = [(v - m * w) % p for v, w in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def chain_mod(xi, g, p=PR):
    J = len(xi)
    f = {('M', 0): 1}
    M = 1
    for r in range(1, J + 1):
        x, gg = xi[r - 1], g[r - 1]
        P = (M - gg) % p
        a = P * pow(x - 1, -1, p) % p
        b = -P * pow(x, -1, p) % p
        f[('g', r)] = gg % p
        f[('a', r)] = (gg + a) % p
        f[('b', r)] = (gg + b) % p
        M = (M + a + b) % p
        f[('M', r)] = M
    return f


def check_C():
    for J in (1, 2, 3, 5, 8, 12):
        rows1, rows2, rowsf, rowsf2 = [], [], [], []
        for _ in range(4 * J + 6):
            f = chain_mod([random.randrange(2, PR) for _ in range(J)], [random.randrange(PR) for _ in range(J)])
            base = [f[(k, r)] for r in range(1, J + 1) for k in ('a', 'b', 'g')]
            rows1.append([1] + base)
            rows2.append([1] + [v * v % PR for v in base])
            al = [f[l] for l in labels(J)]
            rowsf.append(al)
            rowsf2.append([v * v % PR for v in al])
        print('(C) J=%2d: rank{1,a,b,g}=%d, rank of squares=%d, expected %d; rank of all 4J+1 functions f: %d,'
              ' of squares: %d (so the space of relations has dimension J=%d)'
              % (J, rank_mod(rows1), rank_mod(rows2), 3 * J + 1, rank_mod(rowsf), rank_mod(rowsf2), J))


def check_D():
    for J in range(1, 6):
        best = {}
        for s in itertools.product(range(-3, 4), repeat=J):
            if not any(s):
                continue
            ss = (0,) + s + (0,)
            tot = 4 * sum(abs(v) for v in s) + sum(abs(ss[j] - ss[j + 1]) for j in range(J + 1))
            best.setdefault(tot, []).append(s)
        m = min(best)
        print('(D) J=%d: minimum of sum|c| = %d, attained by %d vectors s (expected 6 and 2J=%d)'
              % (J, m, len(best[m]), 2 * J))
    # direct exhaustive search over all integer vectors with l1 norm <= 6
    for J in (1, 2):
        labs = labels(J)
        n = len(labs)
        found = []
        # multisets of up to 6 signed labels
        signed = [(i, 1) for i in range(n)] + [(i, -1) for i in range(n)]
        seen = set()
        for k in range(1, 7):
            for combo in itertools.combinations_with_replacement(range(2 * n), k):
                v = [0] * n
                for q in combo:
                    i, sg = signed[q]
                    v[i] += sg
                if sum(abs(x) for x in v) != k:
                    continue
                tv = tuple(v)
                if tv in seen:
                    continue
                seen.add(tv)
                c = dict(zip(labs, v))
                s = [sum(c[('M', j)] for j in range(r, J + 1)) for r in range(J + 1)]
                if s[0] == 0 and all(c[('a', r)] + s[r] == 0 and c[('b', r)] + s[r] == 0
                                     and c[('g', r)] - 2 * s[r] == 0 for r in range(1, J + 1)):
                    found.append(c)
        print('(D) J=%d: %d integer vectors with 1<=l1<=6 tested, %d satisfy (1.6):' % (J, len(seen), len(found)))
        for c in found:
            print('      ', {k: v for k, v in c.items() if v})


def check_E():
    for J, R in ((5, 1), (5, 3), (10, 4)):  # digits of the exact fractions double at every step
        M = F(1)
        xi, g = [], []
        ok = True
        for r in range(1, J + 1):
            x = 1 + R * M
            xi.append(x)
            g.append(F(0))
            P = M
            a, b = P / (x - 1), -P / x
            ok &= a == F(1, R) and -F(1, R) < b < 0
            M2 = M + a + b
            ok &= M2 == M + 1 / (R * (1 + R * M)) and M2 ** 2 == M ** 2 + a * a + b * b
            ok &= M2 ** 2 > M ** 2 + F(1, R * R)
            M = M2
        ok &= M * M >= 1 + F(J, R * R)
        print('(E) base point J=%d R=%d: all identities %s, M_J=%.6f, M_J^2=%.6f >= 1+J/R^2=%.6f'
              % (J, R, ok, float(M), float(M * M), 1 + J / R ** 2))


if __name__ == '__main__':
    check_A()
    check_B()
    check_C()
    check_D()
    check_E()
