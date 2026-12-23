"""Referee check C: the homological equation (4.8)-(4.12) and Taylor's formula in Step 3, in exact rational arithmetic.

Two angles, three normal modes. All series are finite sums  c e^{ik.theta} y^l z^a zbar^b  with c in Q(i).
The bracket is coded from formula (3.2) only. Tested:
 1. formula for {N,F} after (4.8);
 2. the solution of (4.10)-(4.12), with the signs given in the text, satisfies {N,F}+R = [R] exactly;
 3. F is real and gauge invariant, has purely imaginary coefficients, B^{++} and B^{--} are symmetric;
 4. brackets {real coefficients, F} have real coefficients;
 5. (N+P) o X_F^1 = N+[R]+P_+ with the formula for P_+ of Step 3, order by order up to order 5 in F;
 6. {zeta, conj zeta} = -i for zeta = (rho+y)^{1/2} e^{-i theta}, as a power series in y.
"""
from fractions import Fraction as Fr
import itertools
import math
import random

nS, nX = 2, 3
random.seed(7)


class C:                                       # Gaussian rational
    __slots__ = ("r", "i")

    def __init__(s, r=0, i=0):
        s.r, s.i = Fr(r), Fr(i)

    def __add__(s, o): return C(s.r+o.r, s.i+o.i)
    def __sub__(s, o): return C(s.r-o.r, s.i-o.i)
    def __mul__(s, o): return C(s.r*o.r-s.i*o.i, s.r*o.i+s.i*o.r)
    def scale(s, q): return C(s.r*q, s.i*q)
    def zero(s): return s.r == 0 and s.i == 0
    def conj(s): return C(s.r, -s.i)


def key(k, l, a, b): return (tuple(k), tuple(l), tuple(a), tuple(b))


def add(P, Q, q=Fr(1)):
    R = dict(P)
    for m, c in Q.items():
        v = R.get(m, C())+c.scale(q)
        if v.zero():
            R.pop(m, None)
        else:
            R[m] = v
    return R


def mul(P, Q):
    R = {}
    for (k, l, a, b), c in P.items():
        for (k2, l2, a2, b2), c2 in Q.items():
            m = key([x+y for x, y in zip(k, k2)], [x+y for x, y in zip(l, l2)], [x+y for x, y in zip(a, a2)], [x+y for x, y in zip(b, b2)])
            v = R.get(m, C())+c*c2
            R[m] = v
    return {m: c for m, c in R.items() if not c.zero()}


def d_theta(P, j): return {m: c*C(0, m[0][j]) for m, c in P.items() if m[0][j]}


def lower(t, j):
    t = list(t)
    t[j] -= 1
    return tuple(t)


def d_y(P, j): return {(m[0], lower(m[1], j), m[2], m[3]): c.scale(m[1][j]) for m, c in P.items() if m[1][j]}
def d_z(P, x): return {(m[0], m[1], lower(m[2], x), m[3]): c.scale(m[2][x]) for m, c in P.items() if m[2][x]}
def d_zb(P, x): return {(m[0], m[1], m[2], lower(m[3], x)): c.scale(m[3][x]) for m, c in P.items() if m[3][x]}


def br(F, G):                                 # formula (3.2)
    R = {}
    for j in range(nS):
        R = add(R, mul(d_theta(F, j), d_y(G, j)))
        R = add(R, mul(d_y(F, j), d_theta(G, j)), Fr(-1))
    T = {}
    for x in range(nX):
        T = add(T, mul(d_z(F, x), d_zb(G, x)))
        T = add(T, mul(d_zb(F, x), d_z(G, x)), Fr(-1))
    return add(R, {m: c*C(0, -1) for m, c in T.items()})


def e(n, *idx):
    v = [0]*n
    for i in idx:
        v[i] += 1
    return tuple(v)


Z0S, Z0X = (0,)*nS, (0,)*nX
rq = lambda: Fr(random.randint(-20, 20), random.randint(1, 9))
omega = [Fr(17, 13), Fr(-23, 31)]
A = [[None]*nX for _ in range(nX)]
for x in range(nX):
    for y in range(x, nX):
        A[x][y] = A[y][x] = Fr(random.randint(-30, 30), 29)
N = {}
for j in range(nS):
    N = add(N, {key(Z0S, e(nS, j), Z0X, Z0X): C(omega[j])})
for x in range(nX):
    for y in range(nX):
        N = add(N, {key(Z0S, Z0S, e(nX, y), e(nX, x)): C(A[x][y])})        # <z,Az> = sum conj(z_x) A_xy z_y


def realpart(P):                              # makes P real at real points; real coefficients are kept
    Q = {(tuple(-t for t in k), l, b, a): c.conj() for (k, l, a, b), c in P.items()}
    return add({m: c.scale(Fr(1, 2)) for m, c in P.items()}, Q, Fr(1, 2))


def is_real(P): return not add(P, {(tuple(-t for t in k), l, b, a): c.conj() for (k, l, a, b), c in P.items()}, Fr(-1))
def gauge(P): return all(sum(m[0]) == sum(m[2])-sum(m[3]) for m in P)
def deg(m): return 2*sum(m[1])+sum(m[2])+sum(m[3])


# random P: real, gauge invariant, real coefficients, degree <= 4, |k_j| <= 2
P = {}
mons = []
for l in itertools.product(range(3), repeat=nS):
    for a in itertools.product(range(4), repeat=nX):
        for b in itertools.product(range(4), repeat=nX):
            if 2*sum(l)+sum(a)+sum(b) <= 4:
                mons.append((l, a, b))
for (l, a, b) in mons:
    for k in itertools.product(range(-2, 3), repeat=nS):
        if sum(k) == sum(a)-sum(b) and (2*sum(l)+sum(a)+sum(b) <= 2 or random.random() < 0.03):
            P[(k, l, a, b)] = C(rq())
P = {m: c for m, c in realpart(P).items() if not c.zero()}
assert is_real(P) and gauge(P) and all(c.i == 0 for c in P.values())
R = {m: c for m, c in P.items() if deg(m) <= 2}
Rav = {m: c for m, c in R.items() if m[0] == Z0S}
print("terms in P:", len(P), " in R:", len(R), " in [R]:", len(Rav))
assert all(deg(m) == 0 or sum(m[1]) == 1 or (sum(m[2]) == 1 and sum(m[3]) == 1) for m in Rav)
print("[R] contains only constants, y_j and z zbar: ok")


def solve(Mat, rhs):
    n = len(rhs)
    T = [row[:]+[rhs[i]] for i, row in enumerate(Mat)]
    for c in range(n):
        p = next(r for r in range(c, n) if T[r][c] != 0)
        T[c], T[p] = T[p], T[c]
        piv = T[c][c]
        T[c] = [t/piv for t in T[c]]
        for r in range(n):
            if r != c and T[r][c] != 0:
                f = T[r][c]
                T[r] = [u-f*v for u, v in zip(T[r], T[c])]
    return [T[i][n] for i in range(n)]


F = {}
symmetric = True
for k in sorted({m[0] for m in R}):
    if k == Z0S:
        continue
    kw = sum(a*b for a, b in zip(k, omega))
    get = lambda l, a, b: R.get((k, l, a, b), C()).r
    put = lambda l, a, b, v: F.update({(k, l, a, b): F.get((k, l, a, b), C())+C(0, v)})        # F^k = i F_*^k
    put(Z0S, Z0X, Z0X, get(Z0S, Z0X, Z0X)/(-kw))
    for j in range(nS):
        put(e(nS, j), Z0X, Z0X, get(e(nS, j), Z0X, Z0X)/(-kw))
    for s in (1, -1):                                                                          # (4.11)
        h = [get(Z0S, e(nX, x), Z0X) if s == 1 else get(Z0S, Z0X, e(nX, x)) for x in range(nX)]
        g = solve([[(-kw if x == y else 0)+s*A[x][y] for y in range(nX)] for x in range(nX)], h)
        for x in range(nX):
            put(Z0S, e(nX, x) if s == 1 else Z0X, Z0X if s == 1 else e(nX, x), g[x])
    for (s, s2) in ((1, 1), (1, -1), (-1, -1)):                                                # (4.12)
        Y = [[None]*nX for _ in range(nX)]
        for x in range(nX):
            for y in range(nX):
                if (s, s2) == (1, 1):
                    v = get(Z0S, e(nX, x, y), Z0X)*(Fr(1) if x == y else Fr(1, 2))
                elif (s, s2) == (-1, -1):
                    v = get(Z0S, Z0X, e(nX, x, y))*(Fr(1) if x == y else Fr(1, 2))
                else:
                    v = get(Z0S, e(nX, x), e(nX, y))
                Y[x][y] = v
        idx = [(x, y) for x in range(nX) for y in range(nX)]
        Mat = [[Fr(0)]*9 for _ in range(9)]
        for r, (x, y) in enumerate(idx):
            Mat[r][idx.index((x, y))] += -kw
            for u in range(nX):
                Mat[r][idx.index((u, y))] += s*A[x][u]
                Mat[r][idx.index((x, u))] += s2*A[u][y]
        B = solve(Mat, [Y[x][y] for (x, y) in idx])
        BB = {idx[t]: B[t] for t in range(9)}
        if s == s2:
            symmetric = symmetric and all(BB[(x, y)] == BB[(y, x)] for (x, y) in idx)
        for (x, y) in idx:
            if (s, s2) == (1, 1):
                put(Z0S, e(nX, x, y), Z0X, BB[(x, y)])
            elif (s, s2) == (-1, -1):
                put(Z0S, Z0X, e(nX, x, y), BB[(x, y)])
            else:
                put(Z0S, e(nX, x), e(nX, y), BB[(x, y)])
F = {m: c for m, c in F.items() if not c.zero()}

# 1. formula for {N,F}
lhs = br(N, F)
rhs = {}
for j in range(nS):
    rhs = add(rhs, d_theta(F, j), -omega[j])
for x in range(nX):
    Az = {key(Z0S, Z0S, e(nX, y), Z0X): C(0, A[x][y]) for y in range(nX) if A[x][y]}
    Azb = {key(Z0S, Z0S, Z0X, e(nX, y)): C(0, -A[x][y]) for y in range(nX) if A[x][y]}
    rhs = add(rhs, mul(Az, d_z(F, x)))
    rhs = add(rhs, mul(Azb, d_zb(F, x)))
print("1. formula for {N,F}:", "ok" if not add(lhs, rhs, Fr(-1)) else "FAIL")
print("2. {N,F}+R = [R]:", "ok (exact)" if not add(add(lhs, R), Rav, Fr(-1)) else "FAIL")
print("3. F real:", is_real(F), " gauge invariant:", gauge(F), " imaginary coefficients:", all(c.r == 0 for c in F.values()), " B++,B-- symmetric:", symmetric)

# 4 and 5
ad = [add(N, P)]
adRav, adR, adH = [Rav], [R], [add(P, R, Fr(-1))]
K = 5
allreal = True
for n in range(K):
    ad.append(br(ad[-1], F))
    adRav.append(br(adRav[-1], F))
    adR.append(br(adR[-1], F))
    adH.append(br(adH[-1], F))
    for S_ in (ad[-1], adRav[-1], adR[-1], adH[-1]):
        allreal = allreal and all(c.i == 0 for c in S_.values()) and is_real(S_) and gauge(S_)
print("4. brackets with F have real coefficients, are real and gauge invariant:", allreal)
# left side: sum_{n<=K} ad^n(N+P)/n!; right side: N+[R]+sum_{n<=K-1} int t^n/n! ad^{n+1}((1-t)[R]+tR) dt + sum_{n<=K} ad^n(P-R)/n!
# The left side contains ad^K N/K! = ad^{K-1}([R]-R)/K!, the right side is cut at the same order; the difference is ad^K R/K! minus terms of the last integral.
L_, R_ = {}, add(N, Rav)
for n in range(K+1):
    L_ = add(L_, ad[n], Fr(1, math.factorial(n)))
    R_ = add(R_, adH[n], Fr(1, math.factorial(n)))
for n in range(K):
    R_ = add(R_, adRav[n+1], Fr(1, math.factorial(n))*(Fr(1, n+1)-Fr(1, n+2)))
    R_ = add(R_, adR[n+1], Fr(1, math.factorial(n))*Fr(1, n+2))
# exact remainder: ad^{K+1} N/(K+1)! = ad^K([R]-R)/(K+1)! is missing on the left side
rem = add({m: c.scale(Fr(1, math.factorial(K+1))) for m, c in adRav[K].items()}, adR[K], -Fr(1, math.factorial(K+1)))
diff = add(add(L_, rem), R_, Fr(-1))
print("5. Taylor's formula for (N+P) o X_F^1 up to order", K, ":", "ok (exact)" if not diff else f"FAIL {len(diff)}")

# 6. {zeta, conj zeta} = -i
rho = Fr(1)
coef = [Fr(1)]
for n in range(1, 12):
    coef.append(coef[-1]*(Fr(1, 2)-(n-1))/n)              # (1+y)^{1/2}
zeta = {key((-1, 0), (n, 0), Z0X, Z0X): C(c) for n, c in enumerate(coef)}
zetab = {key((1, 0), (n, 0), Z0X, Z0X): C(c) for n, c in enumerate(coef)}
B = br(zeta, zetab)
low = {m: c for m, c in B.items() if sum(m[1]) <= 10}
print("6. {zeta,conj zeta} = -i:", "ok" if list(low.keys()) == [key(Z0S, Z0S, Z0X, Z0X)] and low[key(Z0S, Z0S, Z0X, Z0X)].i == -1 and low[key(Z0S, Z0S, Z0X, Z0X)].r == 0 else "FAIL")
