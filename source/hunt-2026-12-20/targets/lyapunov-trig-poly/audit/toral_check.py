#!/usr/bin/env python3
"""Audit of TORAL_EXAMPLE.md (second version) and TORAL_REMARK_ODD_TRACE.md: exact checks with own code.

Method (different from the authors' scripts, which multiply out Laurent polynomials):
exponentials exp(pi i k.x) are represented by X^k1 Y^k2 with X, Y random in F_P^*, P = 2^127-1.
An identity between Laurent polynomials with integer coefficients and exponents of size H that fails
is detected at a random point with probability >= 1 - O(H)/P.  Large matrices and large traces are possible.
Periodicity on T^2:  x_1 -> x_1 + 1 is X -> -X,  x_2 -> x_2 + 1 is Y -> -Y.

In a second part the potentials are expanded (small traces) to count frequencies, to test that they are
non-constant, and to compare the two constructions.
"""
import random
from collections import defaultdict

P = 2**127 - 1
random.seed(20261222)


def inv(a):
    return pow(a, P - 2, P)


HALF = inv(2)


def U(m, c):
    """Chebyshev U_m(c) in F_P for every integer m, by the recurrence (not by the sine formula)"""
    if m == -1:
        return 0
    if m < -1:
        return -U(-m - 2, c) % P
    a, b = 0, 1                       # U_{-1}, U_0
    for _ in range(m):
        a, b = b, (2 * c * b - a) % P
    return b


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def rowmul(v, M):
    return (v[0] * M[0][0] + v[1] * M[1][0], v[0] * M[0][1] + v[1] * M[1][1])


def random_matrix(steps, size):
    """random element of SL_2(Z), product of elementary matrices, times +-1"""
    M = [[1, 0], [0, 1]]
    for _ in range(steps):
        k = random.randint(-size, size)
        M = matmul(M, [[1, k], [0, 1]] if random.random() < 0.5 else [[1, 0], [k, 1]])
    if random.random() < 0.5:
        M = [[-x for x in r] for r in M]
    return M


class Point:
    def __init__(self, X, Y):
        self.X, self.Y, self.Xi, self.Yi = X, Y, inv(X), inv(Y)

    def e(self, k):
        """exp(pi i k.x)"""
        a = pow(self.X if k[0] >= 0 else self.Xi, abs(k[0]), P)
        b = pow(self.Y if k[1] >= 0 else self.Yi, abs(k[1]), P)
        return a * b % P

    def cospi(self, k):
        z = self.e(k)
        return (z + inv(z)) * HALF % P

    def isin2(self, k):
        """2 i sin(pi k.x)"""
        z = self.e(k)
        return (z - inv(z)) % P


def add(v, w, s=1):
    return (v[0] + s * w[0], v[1] + s * w[1])


def Ainv(A):
    return [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]


def example_all(pt, A, w):
    """TORAL_EXAMPLE.md: u_n = cos th_n - cos th_{n+1}, th_n = 2 pi w A^n x. returns (u_{-1}, u_0, u_1, a)"""
    t = A[0][0] + A[1][1]
    k = [rowmul(w, Ainv(A)), w, rowmul(w, A), rowmul(rowmul(w, A), A)]
    c = [pt.cospi((2 * v[0], 2 * v[1])) for v in k]
    a = U(t - 2, pt.cospi(add(k[1], k[2]))) * U(t, pt.cospi(add(k[1], k[2], -1))) - 1
    return (c[0] - c[1]) % P, (c[1] - c[2]) % P, (c[2] - c[3]) % P, a % P


def example_even(pt, A, w):
    """TORAL_EXAMPLE.md, even trace: u_n = sin th_n, a = 2 U_{t/2-1}(cos th_0) cos(th_1 - (t/2) th_0)"""
    t = A[0][0] + A[1][1]
    k = [rowmul(w, Ainv(A)), w, rowmul(w, A)]
    s = [pt.isin2((2 * v[0], 2 * v[1])) for v in k]
    v = add(k[2], (t // 2 * w[0], t // 2 * w[1]), -1)
    a = 2 * U(t // 2 - 1, pt.cospi((2 * w[0], 2 * w[1]))) * pt.cospi((2 * v[0], 2 * v[1]))
    return s[0], s[1], s[2], a % P


def example_odd(pt, A, w):
    """TORAL_REMARK_ODD_TRACE.md: u_n = sin(pi p_n) sin(pi q_n), p_n = w A^n x, q_n = p_{n+1} - p_{n-1}"""
    t = A[0][0] + A[1][1]
    D = t * t - 4
    p = [rowmul(rowmul(w, Ainv(A)), Ainv(A)), rowmul(w, Ainv(A)), w, rowmul(w, A), rowmul(rowmul(w, A), A)]
    q = {n: add(p[n + 3], p[n + 1], -1) for n in (-1, 0, 1)}
    u = [pt.isin2(p[n + 2]) * pt.isin2(q[n]) % P for n in (-1, 0, 1)]
    cp, cq = pt.cospi(p[2]), pt.cospi(q[0])
    assert (D + t) % 2 == 0 and (t + 1) % 2 == 0
    a = U((D + t) // 2 - 1, cp) * U((t + 1) // 2 - 1, cq) - U((D - t) // 2 - 1, cp) * U((t - 1) // 2 - 1, cq)
    return u[0], u[1], u[2], a % P


def check(ex, A, w):
    X, Y = random.randrange(2, P - 1), random.randrange(2, P - 1)
    um, u0, up, a = ex(Point(X, Y), A, w)
    ok = (up + um - a * u0) % P == 0 and u0 != 0
    per = all(ex(Point(x, y), A, w)[1::2] == (u0, a) for x, y in ((P - X, Y), (X, P - Y)))
    return ok, per


stat = defaultdict(list)
for trial in range(4000):
    A = random_matrix(random.randint(2, 4), random.choice([2, 3, 4]))
    t = A[0][0] + A[1][1]
    assert A[0][0] * A[1][1] - A[0][1] * A[1][0] == 1
    if not 3 <= abs(t) <= 60:
        continue
    w = (random.randint(-5, 5), random.randint(-5, 5))
    if w == (0, 0):
        continue
    for name, ex, cond in (("TORAL_EXAMPLE, every trace", example_all, True), ("TORAL_EXAMPLE, even trace", example_even, t % 2 == 0),
                           ("TORAL_REMARK, odd trace", example_odd, t % 2 == 1)):
        if cond:
            ok, per = check(ex, A, w)
            assert ok and per, (name, A, w, ok, per)
            stat[name].append(t)
for name, ts in stat.items():
    print(f"{name}: identity and period 1 exact for {len(ts)} random pairs (A, w); {len(set(ts))} different traces, "
          f"from {min(ts)} to {max(ts)}, {sum(t < 0 for t in ts)} of them with negative trace")
# negative control: the same formulas with a wrong sign or a wrong parity must fail
A = [[2, 1], [3, 2]]
um, u0, up, a = example_all(Point(12345, 67891), A, (1, 0))
print("negative control (a + 1 instead of a):", (up + um - (a + 1) * u0) % P != 0)


# ---- second part: expansion of the potentials -----------------------------------------------------------
def Ucoef(m, k):
    """U_m(cos(pi k.x)) as dict exponent (units pi i) -> coefficient"""
    if m == -1:
        return {}
    if m < -1:
        return {e: -c for e, c in Ucoef(-m - 2, k).items()}
    return {(j * k[0], j * k[1]): 1 for j in range(-m, m + 1, 2)}


def pmul(F, G):
    r = defaultdict(int)
    for a, x in F.items():
        for b, y in G.items():
            r[(a[0] + b[0], a[1] + b[1])] += x * y
    return {k: v for k, v in r.items() if v}


def padd(F, G, s=1):
    r = defaultdict(int)
    for a, x in F.items():
        r[a] += x
    for a, x in G.items():
        r[a] += s * x
    return {k: v for k, v in r.items() if v}


def pot_all(A, w):
    t = A[0][0] + A[1][1]
    w1 = rowmul(w, A)
    return padd(pmul(Ucoef(t - 2, add(w, w1)), Ucoef(t, add(w, w1, -1))), {(0, 0): 1}, -1)


def pot_odd(A, w):
    t = A[0][0] + A[1][1]
    D = t * t - 4
    q = add(rowmul(w, A), rowmul(w, Ainv(A)), -1)
    return padd(pmul(Ucoef((D + t) // 2 - 1, w), Ucoef((t + 1) // 2 - 1, q)),
                pmul(Ucoef((D - t) // 2 - 1, w), Ucoef((t - 1) // 2 - 1, q)), -1)


def show(F):
    assert all(a % 2 == 0 and b % 2 == 0 for a, b in F)
    return {(a // 2, b // 2): c for (a, b), c in sorted(F.items()) if (a, b) >= (0, 0)}


cat = [[2, 1], [1, 1]]
print("cat map, TORAL_EXAMPLE, w=(1,0): coefficients of exp(2 pi i k.x), k >= 0:", show(pot_all(cat, (1, 0))))
print("cat map, TORAL_REMARK,  w=(1,0):", show(pot_odd(cat, (1, 0))))
B = [[1, 1], [1, 0]]
sub = {rowmul(k, B): c for k, c in pot_odd(cat, (1, 0)).items()}
print("cat map: a_remark((A-1)x) = a_example(x):", sub == pot_all(cat, (1, 0)))
print("t = 3 and t = -3, all entries <= 6: remark with w = w'(A-1) resp. w'(A+1) equals example with w':", end=" ")
good = True
for a in range(-6, 7):
    for b in range(-6, 7):
        for c in range(-6, 7):
            for t in (3, -3):
                d = t - a
                if a * d - b * c != 1:
                    continue
                A = [[a, b], [c, d]]
                s = 1 if t == 3 else -1
                for w1 in ((1, 0), (0, 1), (2, -1)):
                    good &= pot_odd(A, add(rowmul(w1, A), w1, -s)) == pot_all(A, w1)
print(good)
print("number of frequencies (including 0) of the two potentials, value at 0, number of negative coefficients:")
for t in (3, -3, 5, -5, 7, -7, 9, -9):
    A = [[t, -1], [1, 0]]
    F, G = pot_all(A, (1, 0)), pot_odd(A, (1, 0))
    T = abs(t)
    assert len(F) == T * T and len(G) == T * (T * T - 3) // 2 and sum(F.values()) == sum(G.values()) == t * t - 2
    print(f"  t={t:3d}: example {len(F)}, remark {len(G)};  values at 0: {sum(F.values())}, {sum(G.values())};"
          f"  negative: {sum(c < 0 for c in F.values())}, {sum(c < 0 for c in G.values())}")
for t in (4, -4, 6, -6, 8):
    A = [[t, -1], [1, 0]]
    F = pot_all(A, (1, 0))
    assert sum(F.values()) == t * t - 2 and len(F) > 1
    print(f"  t={t:3d}: example {len(F)} frequencies, value at 0: {sum(F.values())}")
