# Exact check of the identities in TORAL_REMARK_ODD_TRACE.md (no part of the proof).
# A trigonometric polynomial is a dict {integer row vector k: coefficient}; the key k stands for exp(pi i k.x),
# so frequencies are stored doubled and half-integer frequencies are visible as odd entries.
from collections import defaultdict
from fractions import Fraction as F
import itertools


def mul(a, b):
    r = defaultdict(F)
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            r[(i + k, j + l)] += x * y
    return {k: v for k, v in r.items() if v}


def add(a, b, s=1):
    r = defaultdict(F)
    for k, v in a.items():
        r[k] += v
    for k, v in b.items():
        r[k] += s * v
    return {k: v for k, v in r.items() if v}


def row(k, M):
    return (k[0] * M[0][0] + k[1] * M[1][0], k[0] * M[0][1] + k[1] * M[1][1])


def comp(a, M):
    """x -> a(Mx)"""
    return {row(k, M): v for k, v in a.items()}


def inv(M):
    return [[M[1][1], -M[0][1]], [-M[1][0], M[0][0]]]


def sine(k):
    """2i sin(pi k.x)"""
    return {k: F(1), (-k[0], -k[1]): F(-1)}


def ratio(n, k):
    """sin(n pi k.x) / sin(pi k.x) = U_{n-1}(cos(pi k.x))"""
    s = 1 if n > 0 else -1
    r = defaultdict(F)
    for j in range(abs(n)):
        r[((abs(n) - 1 - 2 * j) * k[0], (abs(n) - 1 - 2 * j) * k[1])] += s
    return {q: v for q, v in r.items() if v}


def odd_example(A, w):
    t = A[0][0] + A[1][1]
    D = t * t - 4
    up, down = row(w, A), row(w, inv(A))
    q = (up[0] - down[0], up[1] - down[1])
    u = mul(sine(w), sine(q))
    a = add(mul(ratio((D + t) // 2, w), ratio((t + 1) // 2, q)),
            mul(ratio((D - t) // 2, w), ratio((t - 1) // 2, q)), -1)
    lhs = add(comp(u, A), comp(u, inv(A)))
    exact = add(lhs, mul(a, u), -1) == {}
    periodic = all(k[0] % 2 == 0 and k[1] % 2 == 0 for k in list(a) + list(u))
    return exact, periodic, a, u


if __name__ == "__main__":
    pairs = 0
    traces = set()
    for a, b, c in itertools.product(range(-6, 7), repeat=3):
        if a == 0:
            if b * c != -1:
                continue
            ds = range(-13, 14)
        else:
            if (1 + b * c) % a:
                continue
            ds = [(1 + b * c) // a]
        for d in ds:
            t = a + d
            if t % 2 == 0 or not 3 <= abs(t) <= 13:
                continue
            for w in [(1, 0), (0, 1), (1, 1), (2, -1), (2, 0)]:
                exact, periodic, pot, u = odd_example([[a, b], [c, d]], w)
                assert exact and periodic and u and len(pot) > 1, ((a, b, c, d), w)
                assert sum(pot.values()) == t * t - 2
                pairs += 1
                traces.add(t)
    print("identity exact, a and u 1-periodic, a non-constant, a(0) = t^2 - 2:", pairs, "pairs (A, w)")
    print("traces:", sorted(traces))
    _, _, pot, u = odd_example([[2, 1], [1, 1]], (1, 0))
    print("cat map, w = (1,0): a =", {(k[0] // 2, k[1] // 2): str(v) for k, v in sorted(pot.items())})
