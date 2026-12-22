"""Exact checks for Proposition Z3 (CONSTRUCTOR.md, sec. 7): F_m = {e_1..e_m} u {rows h_1..h_m of the Sylvester
Hadamard matrix H_m} subset Z^m (m = 2^k).

(1) Shattering by the explicit witnesses of the proof: for every (alpha, beta) in {0,1}^m x {0,1}^m the point
    x = pi (alpha + delta), delta = H^{-1} y = H^T y/m, y_i = k_i + 1/4 if k_i = c_i and y_i = k_i + 3/4 if
    k_i = c_i - 1, where c = H 1/2 and k_i in {c_i - 1, c_i} has k_i = beta_i + |alpha| mod 2, is checked in exact
    rational arithmetic: delta in (0,1)^m, sign sin x_j = (-1)^alpha_j, sign sin <h_i, x> = (-1)^beta_i (x/pi is
    rational and not an integer, so the sign is (-1)^floor).
(2) Independent check (m <= 4): distinct patterns at random rational points x = pi p/Q (exact integer arithmetic).
(3) The m vectors (-H_i, e_i) are {-1,0,1}-relations; |det H_m| = m^(m/2); Vol(F_m) = sum over m-subsets of |det|.
(4) |Sigma(F_m)|; number of {-1,0,1}-relations (meet in the middle); qi(F_m) for m <= 4.
"""
import random
from fractions import Fraction
from itertools import combinations, product
from math import log
from sympy import Matrix


def sylvester(m):
    H = [[1]]
    while len(H) < m:
        H = [r + r for r in H] + [r + [-x for x in r] for r in H]
    return H


def family(m):
    return [[int(i == j) for j in range(m)] for i in range(m)] + sylvester(m)


def check_witnesses(m):
    H = sylvester(m)
    c = [sum(r) // 2 for r in H]
    assert all(sum(r) % 2 == 0 for r in H)
    count = 0
    for alpha in product((0, 1), repeat=m):
        par = sum(alpha) % 2
        for beta in product((0, 1), repeat=m):
            y = []
            for i in range(m):
                ki = c[i] if (c[i] - beta[i] - par) % 2 == 0 else c[i] - 1
                y.append(Fraction(4 * ki + 1, 4) if ki == c[i] else Fraction(4 * ki + 3, 4))
            delta = [sum(H[i][j] * y[i] for i in range(m)) / m for j in range(m)]
            assert all(0 < d < 1 for d in delta)
            x = [alpha[j] + delta[j] for j in range(m)]
            for j in range(m):
                assert x[j].denominator != 1 and (x[j].numerator // x[j].denominator) % 2 == alpha[j]
            for i in range(m):
                s = sum(H[i][j] * x[j] for j in range(m))
                assert s.denominator != 1 and (s.numerator // s.denominator) % 2 == beta[i]
            count += 1
    return count


def random_patterns(m, trials, seed):
    F = family(m)
    rng = random.Random(seed)
    Q = 10 ** 6 + 3
    seen = set()
    for _ in range(trials):
        p = [rng.randrange(2 * Q) for _ in range(m)]
        code = 0
        ok = True
        for t, f in enumerate(F):
            s = sum(a * b for a, b in zip(f, p))
            if s % Q == 0:
                ok = False
                break
            if (s // Q) % 2:
                code |= 1 << t
        if ok:
            seen.add(code)
    return len(seen)


def relations(F):
    n, m = len(F), len(F[0])
    h = n // 2
    left = {}
    for k in product((-1, 0, 1), repeat=h):
        s = tuple(sum(c * F[t][j] for t, c in enumerate(k)) for j in range(m))
        left.setdefault(s, []).append(k)
    rels = []
    for k in product((-1, 0, 1), repeat=n - h):
        s = tuple(-sum(c * F[h + t][j] for t, c in enumerate(k)) for j in range(m))
        for k1 in left.get(s, ()):
            if any(k1) or any(k):
                rels.append(k1 + k)
    return rels


def qi(n, rels):
    supports = {sum(1 << t for t in range(n) if k[t]) for k in rels}
    best = 0
    for mask in range(1 << n):
        c = bin(mask).count("1")
        if c > best and not any(s & ~mask == 0 for s in supports):
            best = c
    return best


def main():
    for m in (2, 4, 8):
        H = sylvester(m)
        F = family(m)
        n = 2 * m
        print("m = %d, n = %d" % (m, n))
        print("  (1) witnesses verified for all 2^%d patterns: %d" % (n, check_witnesses(m)), flush=True)
        if m <= 4:
            print("  (2) random rational points: %d distinct patterns of %d" % (random_patterns(m, 200000, m), 2 ** n),
                  flush=True)
        rels = [[-H[i][j] for j in range(m)] + [int(k == i) for k in range(m)] for i in range(m)]
        ok = all(sum(r[t] * F[t][j] for t in range(n)) == 0 for r in rels for j in range(m))
        dH = abs(int(Matrix(H).det()))
        print("  (3) (-H_i, e_i) are relations: %s; |det H| = %d, m^(m/2) = %d" % (ok, dH, round(m ** (m / 2))))
        vol = sum(abs(int(Matrix([F[t] for t in J]).det())) for J in combinations(range(n), m))
        sums = set()
        for mask in range(1 << n):
            sums.add(tuple(sum(F[t][j] for t in range(n) if mask >> t & 1) for j in range(m)))
        S = len(sums)
        allrels = relations(F)
        q = qi(n, allrels) if m <= 4 else None
        print("  (3) Vol(F_m) = %d; (4) |Sigma| = %d (2^n = %d), #{-1,0,1}-relations = %d, qi = %s, "
              "log Vol/log|Sigma| = %.3f" % (vol, S, 2 ** n, len(allrels), q, log(vol) / log(S)), flush=True)


if __name__ == "__main__":
    main()
