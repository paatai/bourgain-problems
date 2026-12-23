"""Exact check (rational arithmetic) of the key algebraic fact for the cubic NLS i u_t + u_xx = lam |u|^2 u.

Lie-series normal form with non-resonant generators only.  X = {0, xi, 1-xi}, m = xi^2-xi, N = m+1.
c(I) = coefficient of  conj(v_N) v_m v_+ v_- conj(v_0)^2 * I^alpha  in the resonant part Z,
F(I) = B_N + 2 w_0 - B_m - w_+ - w_-   (amplitude dependent resonance function).
Claim: c = F * w  as formal power series in I = (I_0, I_+, I_-).
Degree 6: c_0 = 0.  Degree 8: c_1 = F_1 w_0.  Degree 10: c_2 = F_2 w_0 + F_1 w_1.
Also: K = sum n^3 |u_n|^2 + K_4 is transformed into a resonant polynomial and w_0 = c'_0 / d_3.
"""
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial
from collections import Counter

sys.setrecursionlimit(10000)
LAM = Fr(1)


def orders(A):
    r = factorial(len(A))
    for k in Counter(A).values():
        r //= factorial(k)
    return r


def Om(A, B, p=2):
    return sum(a**p for a in A) - sum(b**p for b in B)


@lru_cache(None)
def subs(A, k):
    """distinct sub-multisets of size k with complement"""
    if k == 0:
        return (((), A),)
    if k > len(A):
        return ()
    out = {}
    cnt = sorted(Counter(A).items())

    def rec(i, left, chosen):
        if i == len(cnt):
            if left == 0:
                c = tuple(chosen)
                rest = list(A)
                for x in c:
                    rest.remove(x)
                out[c] = tuple(rest)
            return
        x, m = cnt[i]
        for t in range(min(m, left) + 1):
            rec(i + 1, left - t, chosen + [x] * t)

    rec(0, k, [])
    return tuple(out.items())


def ins(A, n):
    return tuple(sorted(A + (n,)))


def bracket(P, a, Q, b):
    """[P,Q] = sum_n dP/dv_n dQ/dvb_n - dP/dvb_n dQ/dv_n ; P has a v's and a vb's, Q has b and b."""

    @lru_cache(None)
    def R(A, B):
        s = Fr(0)
        for AP, AQ in subs(A, a - 1):
            for BP, BQ in subs(B, a):
                n = sum(BP) - sum(AP)
                p = P(ins(AP, n), BP)
                if p:
                    q = Q(AQ, ins(BQ, n))
                    if q:
                        s += p * (AP.count(n) + 1) * q * (BQ.count(n) + 1)
        for AP, AQ in subs(A, a):
            for BP, BQ in subs(B, a - 1):
                n = sum(AP) - sum(BP)
                p = P(AP, ins(BP, n))
                if p:
                    q = Q(ins(AQ, n), BQ)
                    if q:
                        s -= p * (BP.count(n) + 1) * q * (AQ.count(n) + 1)
        return s

    return R


def lin(*terms):
    @lru_cache(None)
    def R(A, B):
        return sum((c * f(A, B) for c, f in terms), Fr(0))

    return R


def res(P):
    return lambda A, B: P(A, B) if Om(A, B) == 0 else Fr(0)


def gen(P):
    return lambda A, B: P(A, B) / Om(A, B) if Om(A, B) else Fr(0)


H4 = lambda A, B: LAM / 2 * orders(A) * orders(B)
K4 = lambda A, B: 3 * LAM / 4 * sum(A) * orders(A) * orders(B)
Z4, c4 = res(H4), gen(H4)
H16 = bracket(lin((Fr(1, 2), H4), (Fr(1, 2), Z4)), 2, c4, 2)
H18 = bracket(bracket(lin((Fr(1, 3), H4), (Fr(1, 6), Z4)), 2, c4, 2), 3, c4, 2)
H110 = bracket(bracket(bracket(lin((Fr(1, 8), H4), (Fr(1, 24), Z4)), 2, c4, 2), 3, c4, 2), 4, c4, 2)
Z6, c6 = res(H16), gen(H16)
H28 = lin((1, H18), (1, bracket(Z4, 2, c6, 3)))
Z8, c8 = res(H28), gen(H28)
H210 = lin((1, H110), (1, bracket(lin((Fr(1, 2), H16), (Fr(1, 2), Z6)), 3, c6, 3)))
H310 = lin((1, H210), (1, bracket(Z4, 2, c8, 4)))
Z10 = res(H310)
# transformed K
K2c4 = lambda A, B: -Om(A, B, 3) * c4(A, B)
K14 = lin((1, K4), (1, K2c4))
K16 = lin((1, bracket(K4, 2, c4, 2)), (Fr(1, 2), bracket(K2c4, 2, c4, 2)))
K26 = lin((1, K16), (1, lambda A, B: -Om(A, B, 3) * c6(A, B)))


def run(xi):
    X = (0, xi, 1 - xi)
    m, N = xi * xi - xi, xi * xi - xi + 1
    gA, gB = tuple(sorted((m, xi, 1 - xi))), tuple(sorted((N, 0, 0)))
    add = lambda A, al: tuple(sorted(A + tuple(al)))
    assert Om(gA, gB) == 0 and sum(gA) == sum(gB)
    # K is resonant after the transformation: random non-resonant monomials of degree 4 and 6
    import random
    rnd = random.Random(1)
    bad = 0
    for _ in range(300):
        A = tuple(sorted(rnd.randint(-6, 6) for _ in range(2)))
        b = rnd.randint(-6, 6)
        B = tuple(sorted((b, sum(A) - b)))
        if Om(A, B) and K14(A, B) != 0:
            bad += 1
        A = tuple(sorted(rnd.randint(-5, 5) for _ in range(3)))
        b = [rnd.randint(-5, 5) for _ in range(2)]
        B = tuple(sorted(b + [sum(A) - sum(b)]))
        if Om(A, B) and K26(A, B) != 0:
            bad += 1
    c0 = Z6(gA, gB)
    d3 = -Om(gA, gB, 3)
    c0p = K26(gA, gB)
    w0 = c0p / d3
    # F_1 and F_2: derivative of the action part
    def Fk(Z, k):
        """polynomial of degree k in I: dict alpha -> coefficient of F from Z of degree 2k+2"""
        out = {}
        for al in combinations_with_replacement(X, k):
            s = Fr(0)
            for n, sg in ((N, 1), (0, 2), (m, -1), (xi, -1), (1 - xi, -1)):
                M = tuple(sorted(al + (n,)))
                s += sg * M.count(n) * Z(M, M)
            out[al] = s
        return out

    F1 = Fk(Z4, 1)
    c1 = {al: Z8(add(gA, al), add(gB, al)) for al in combinations_with_replacement(X, 1)}
    ok1 = all(c1[al] == F1[al] * w0 for al in c1)
    print(f"xi={xi}: c_0={c0}  w_0={w0}  F_1={[str(F1[(x,)]) for x in X]}  c_1={[str(c1[(x,)]) for x in X]}  c_1=F_1 w_0: {ok1}  K non-resonant terms: {bad}", flush=True)
    return X, m, N, gA, gB, w0, F1, Fk, add


if __name__ == "__main__":
    for xi in (3, 4, 5, 6, 7, 9):
        run(xi)
    xi = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    X, m, N, gA, gB, w0, F1, Fk, add = run(xi)
    F2 = Fk(Z6, 2)
    c2 = {al: Z10(add(gA, al), add(gB, al)) for al in combinations_with_replacement(X, 2)}
    # c_2 - F_2 w_0 must be divisible by F_1 = I_+ + I_- - 2 I_0, i.e. vanish for I_+ = 2 I_0 - I_-
    d = {al: c2[al] - F2[al] * w0 for al in c2}
    x0, xp, xm = X

    def ev(poly, I):
        s = Fr(0)
        for al, c in poly.items():
            t = c
            for x in al:
                t *= I[x]
            s += t
        return s

    tests = [(Fr(1), Fr(1)), (Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(2), Fr(-3)), (Fr(5), Fr(7))]
    vals = [ev(d, {x0: a, xm: b, xp: 2 * a - b}) for a, b in tests]
    raw = [ev(c2, {x0: a, xm: b, xp: 2 * a - b}) for a, b in tests]
    print(f"xi={xi}: degree 10: c_2 - F_2 w_0 on the plane F_1=0: {[str(v) for v in vals]}  (c_2 alone: {[str(v) for v in raw]})")
    print("c_2 =", {str(k): str(v) for k, v in c2.items()})
    print("F_2 =", {str(k): str(v) for k, v in F2.items()})
