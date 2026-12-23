"""Size of d for which the lower bound exceeds 1 (second audit of P027).

log d = log n + (n+1) log 4 for the smallest admissible d = n 4^(n+1).
"""
from math import ceil, log, sqrt


def logd(n):
    return log(n) + (n + 1) * log(4)


def first(bound, lo=2, hi=10 ** 13):
    """smallest n with bound(n) > 1; the bounds are increasing for n >= 1000."""
    lo = 1000
    assert bound(lo) <= 1 < bound(hi)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if bound(m) > 1:
            hi = m
        else:
            lo = m
    return hi


def nu(n):
    k = 1
    while 4 ** k < n:
        k += 1
    return k


J = lambda n: sqrt(48 + 8 * log(n))          # bound for ||J_n|| before rounding
J7 = lambda n: 7 * sqrt(1 + log(n))          # as in Lemma 3

rows = [
    ("(4.2) as printed: (sqrt(n)/(2(1+log n)) - 4)/(42 sqrt(1+log n))",
     lambda n: (sqrt(n) / (2 * (1 + log(n))) - 4) / (3 * 2 * J7(n))),
    ("same proof, exact nu, ||J_n|| <= sqrt(48+8 log n)",
     lambda n: (sqrt(n) / (2 * nu(n)) - 4) / (3 * 2 * J(n))),
    ("bound after n_0: sqrt(n)/(168 (1+log n)^(3/2))",
     lambda n: sqrt(n) / (168 * (1 + log(n)) ** 1.5)),
    ("Lemma 6 with 2^(-nu) <= 2 n^(-1/2) (allowed, since M = 2), ||J_n|| <= sqrt(48+8 log n)",
     lambda n: (sqrt(n) / (2 * nu(n / 4)) - 4) / (3 * 2 * J(n))),
    ("Remark 7(2), one amplitude a = n^(-1/6), ||J_n|| <= 7 sqrt(1+log n)",
     lambda n: (n ** (1 / 3) - 4) / (3 * 2 * J7(n))),
    ("Remark 7(2), one amplitude a = 2 n^(-1/6) (M = 2), ||J_n|| <= 7 sqrt(1+log n)",
     lambda n: (2 * n ** (1 / 3) - 4) / (3 * 2 * J7(n))),
    ("Remark 7(2), one amplitude a = 2 n^(-1/6) (M = 2), ||J_n|| <= sqrt(48+8 log n)",
     lambda n: (2 * n ** (1 / 3) - 4) / (3 * 2 * J(n))),
    ("Remark 7(2), two products a = n^(-1/4), M = 4, ||J_n|| <= 7 sqrt(1+log n)",
     lambda n: (n ** 0.25 - 8) / (3 * 4 * J7(n))),
]
for name, b in rows:
    n = first(b)
    print(f"{name}\n      first n with bound > 1: {n:.4e}   log d = {logd(n):.4e}")

# the final formula in the proof of (ii): (log d / 2)^(1/2) / (168 (1+log log d)^(3/2))
f = lambda L: sqrt(L / 2) / (168 * (1 + log(L)) ** 1.5)
L = first(f)
print(f"last displayed formula of the proof of (ii): exceeds 1 for log d > {L:.4e}")
n0 = max(n for n in range(1, 200000) if sqrt(n) < 16 * (1 + log(n))) + 1
print("smallest n_0 with sqrt(n) >= 16(1+log n) for all n >= n_0:", n0)

# an explicit admissible constant c in Theorem 1(ii)
g = lambda L: sqrt(L) * log(L) ** -1.5
Ld0 = logd(n0)
big = f(Ld0) / g(Ld0)            # f/g increases with L
small = 1 / g(log(3))            # g decreases first and is largest at d = 3 on [3, d_0)
Ls = [log(3) + i * (Ld0 - log(3)) / 200000 for i in range(200001)]
print(f"log d_0 = {Ld0:.1f};  f/g at d_0 = {big:.6f} = 1/{1/big:.1f};  max of g on [3,d_0] = {max(g(x) for x in Ls):.2f} (at d=3: {g(log(3)):.2f})")
print("so c = 1/300 is admissible:", 1 / 300 < min(big, small))
