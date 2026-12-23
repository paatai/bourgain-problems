# Referee's independent check of (3.5), (3.6) and of the last step of Lemma 3. Exact rational arithmetic, no symbolic algebra:
# the recursion (3.4) is evaluated at random rational data and the coefficients are read off by finite differences.
# q_l is computed in a different way: Chebyshev coefficients and numbers of closed walks in Z^(d-1).
import itertools, random
from fractions import Fraction as F
from math import comb, factorial

random.seed(20261222)
rat = lambda: F(random.randint(-30, 30), random.randint(1, 9))

def nb(w):
    for i in range(len(w)):
        for s in (1, -1):
            yield w[:i] + (w[i] + s,) + w[i + 1:]

def closed_walks(D, n):
    """number of closed walks of length n from 0 in Z^D (D = 0: 1 if n = 0, else 0), by multinomials"""
    if D == 0:
        return 1 if n == 0 else 0
    if n % 2:
        return 0
    tot = 0
    for ks in itertools.product(range(n // 2 + 1), repeat=D):
        if sum(ks) == n // 2:
            t = factorial(n)
            for k in ks:
                t //= factorial(k) ** 2
            tot += t
    return tot

def q_poly(l, D):
    """coefficients (index = power of e) of q_l(e) = <delta_0, U_{l-1}(e - Delta') delta_0>"""
    if l == 0:
        return [0]
    n = l - 1
    out = [0] * (n + 1)
    for j in range(n // 2 + 1):
        c, p = (-1) ** j * comb(n - j, j), n - 2 * j
        for i in range(p + 1):
            out[p - i] += c * comb(p, i) * (-1) ** i * closed_walks(D, i)
    return out

ev = lambda pol, x: sum(c * x ** k for k, c in enumerate(pol))

def psi(d, l, e, a, b, p1, p2):
    """value at z + l u_1 from Psi_{-1} = a, Psi_0 = b, sources p1 at z and p2 at z+u_1"""
    prev, cur = dict(a), dict(b)
    zero = (0,) * (d - 1)
    for i in range(l):
        new = {}
        for w in cur:
            if sum(map(abs, w)) <= l - 1 - i:
                p = p1 if (i == 0 and w == zero) else (p2 if (i == 1 and w == zero) else 0)
                new[w] = (e + p) * cur[w] - prev[w] - sum(cur[y] for y in nb(w))
        prev, cur = cur, new
    return cur[zero]

def random_layer(d, l):
    return {w: rat() for w in itertools.product(range(-l, l + 1), repeat=d - 1) if sum(map(abs, w)) <= l}

def rank(M):
    M = [r[:] for r in M]
    rk = 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

if __name__ == "__main__":
    for d, lmax in [(1, 7), (2, 6), (3, 5), (4, 4)]:
        for l in range(1, lmax + 1):
            ql, ql1 = q_poly(l, d - 1), q_poly(l - 1, d - 1)
            assert len(ql) == l and ql[-1] == 1
            for _ in range(5):
                e, a, b = rat(), random_layer(d, l), random_layer(d, l)
                c = b[(0,) * (d - 1)]
                f = lambda p1, p2: psi(d, l, e, a, b, F(p1), F(p2))
                f00, f10, f01, f11 = f(0, 0), f(1, 0), f(0, 1), f(1, 1)
                A, B1, B2, B12 = f00, f10 - f00, f01 - f00, f11 - f10 - f01 + f00
                x, y = rat(), rat()
                assert f(x, y) == A + B1 * x + B2 * y + B12 * x * y      # degree one in each variable
                assert B1 == ev(ql, e) * c and B12 == ev(ql1, e) * c      # (3.5)
            # (3.6): coefficients of p1^2 and p1^2 p2 in sum_j s_j psi_j^2 for m = 3, random signs, by differences on a 3 x 3 grid
            m = 3
            es = [rat() for _ in range(m)]
            La = [random_layer(d, l) for _ in range(m)]
            Lb = [random_layer(d, l) for _ in range(m)]
            s = [random.choice((1, -1)) for _ in range(m)]
            G = lambda p1, p2: sum(s[j] * psi(d, l, es[j], La[j], Lb[j], F(p1), F(p2)) ** 2 for j in range(m))
            second = lambda p2: (G(2, p2) - 2 * G(1, p2) + G(0, p2)) / 2          # coefficient of p1^2 as a function of p2
            s0, s1, s2 = second(0), second(1), second(2)
            quad = (s2 - 2 * s1 + s0) / 2
            lin = s1 - s0 - quad
            cj = [Lb[j][(0,) * (d - 1)] for j in range(m)]
            assert s0 == sum(s[j] * ev(ql, es[j]) ** 2 * cj[j] ** 2 for j in range(m))
            assert lin == 2 * sum(s[j] * ev(ql, es[j]) * ev(ql1, es[j]) * cj[j] ** 2 for j in range(m))
        print("d=%d: (3.5) and (3.6) exact for l = 1..%d; q_l = %s" % (d, lmax, [q_poly(l, d - 1) for l in range(1, lmax + 1)]))
    # last step: the (2 r_0 - 1) x m matrix (q_l(e_j)^2 ; q_l q_{l-1}(e_j)) has rank m for different e_j
    for d in (1, 2, 3):
        for m in range(1, 9):
            r0 = (m + 2) // 2
            for _ in range(20):
                es = []
                while len(es) < m:
                    x = rat()
                    if x not in es:
                        es.append(x)
                rows = [[ev(q_poly(l, d - 1), x) ** 2 for x in es] for l in range(1, r0 + 1)]
                rows += [[ev(q_poly(l, d - 1), x) * ev(q_poly(l - 1, d - 1), x) for x in es] for l in range(2, r0 + 1)]
                assert rank(rows) == m
    print("rank m for m = 1..8, d = 1, 2, 3 (20 random choices each): the squares c_j^2 must vanish")
