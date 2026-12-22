#!/usr/bin/env python3
"""Exact verification of the doubling construction (integers / Fractions only).

Convention: theta = pi * x with x rational; x is stored as integer numerators X over a
common denominator q.  sign sin(pi*y) = (-1)^floor(y) for y rational, not an integer.

Pattern code of a set F = [F_0, F_1, ...]: bit i is 1 iff sin(<F_i, theta>) < 0.

Lifting rule (the one in the proof of Statement 1).  E in Z^r has n elements,
W[p] = numerators over q of a witness for pattern p of E, L >= max ||a||_1 (a in E).
    eps = 1/(q(L+1)),  u = W[p_plus]/q,  v = W[p_minus]/q + eps*(1,...,1)
    alpha = (u+v)/2 + k,  beta = (u-v)/2 + k,  k in {0,1}^r chosen to fix sign sin(pi alpha_i)
All coordinates then lie in (1/q')Z with q' = 2q(L+1).
"""
import sys
import time
from collections import Counter
from fractions import Fraction
from itertools import product


def double_set(E, r):
    zero = (0,) * r
    units = [tuple(1 if i == j else 0 for j in range(r)) for i in range(r)]
    return (
        [a + a for a in E]
        + [a + tuple(-t for t in a) for a in E]
        + [e + zero for e in units]
    )


def pattern_int(F, X, q):
    """Pattern from the definition, integer arithmetic; None if some sine vanishes."""
    p = 0
    for i, f in enumerate(F):
        m = 0
        for a, b in zip(f, X):
            m += a * b
        k, rem = divmod(m, q)
        if rem == 0:
            return None
        if k & 1:
            p |= 1 << i
    return p


def pattern_frac(F, x):
    """Same, with Fractions."""
    p = 0
    for i, f in enumerate(F):
        y = sum((a * b for a, b in zip(f, x)), Fraction(0))
        if y.denominator == 1:
            return None
        if (y.numerator // y.denominator) & 1:
            p |= 1 << i
    return p


def lifted_witnesses(W, q, L, n, r):
    """Yield (pattern, numerators over 2q(L+1)) for every pattern of the doubled set."""
    q2 = 2 * q * (L + 1)
    for pm in range(1 << n):
        Xm = W[pm]
        for pp in range(1 << n):
            Xp = W[pp]
            A = [(L + 1) * (a + b) + 1 for a, b in zip(Xp, Xm)]
            B = [(L + 1) * (a - b) - 1 for a, b in zip(Xp, Xm)]
            par = [(t // q2) & 1 for t in A]
            for t in range(1 << r):
                k = [(par[i] ^ (t >> i)) & 1 for i in range(r)]
                X = tuple(A[i] + q2 * k[i] for i in range(r)) + tuple(
                    B[i] + q2 * k[i] for i in range(r)
                )
                yield pp | (pm << n) | (t << (2 * n)), X


def encode(F, D):
    """Injective linear code: every coordinate of any {-1,0,1}-combination is in [-n,n]."""
    base = 2 * len(F) + 1
    return [sum(f[j] * base**j for j in range(D)) for f in F]


def distinct_subset_sums(F, D):
    sums = [0]
    for c in encode(F, D):
        sums += [s + c for s in sums]
    return len(sums), len(set(sums))


def count_relations(F, D):
    """Number of maps c: F -> {-1,0,1} with sum c(f) f = 0 (meet in the middle, exact)."""
    codes = encode(F, D)
    h = len(F) // 2

    def sums3(cs):
        S = [0]
        for c in cs:
            S = [s + e * c for s in S for e in (-1, 0, 1)]
        return S

    left = Counter(sums3(codes[:h]))
    return sum(left[-s] for s in sums3(codes[h:])), 3 ** len(F)


def main():
    ok = True
    E, r, q, W = [(1,)], 1, 2, {0: (1,), 1: (-1,)}
    assert all(pattern_int(E, W[p], q) == p for p in (0, 1))

    for D in (2, 4, 8):
        t0 = time.time()
        n = len(E)
        L = max(sum(abs(t) for t in a) for a in E)
        F = double_set(E, r)
        q2 = 2 * q * (L + 1)
        assert len(set(F)) == len(F) == 2 * n + r
        assert all(len(f) == D and set(f) <= {-1, 0, 1} for f in F)
        print(f"D={D}: |F|={len(F)}, common denominator of the witnesses q={q2}")
        if D <= 4:
            print("   F =", F)

        seen = bytearray(1 << len(F))
        newW = {} if D < 8 else None
        checked = 0
        for p, X in lifted_witnesses(W, q, L, n, r):
            if pattern_int(F, X, q2) != p:
                ok = False
                print("   WITNESS FAILS", p, X)
                break
            if D < 8 or p % 1009 == 0:
                if pattern_frac(F, [Fraction(t, q2) for t in X]) != p:
                    ok = False
                    print("   FRACTION CHECK FAILS", p, X)
                    break
            seen[p] = 1
            checked += 1
            if newW is not None:
                newW[p] = X
            if D == 2:
                signs = "".join("-" if p >> i & 1 else "+" for i in range(len(F)))
                print("   pattern", signs, " x =", tuple(str(Fraction(t, q2)) for t in X))
            if D == 8 and p in (0, 1, 123456, (1 << 20) - 1):
                signs = "".join("-" if p >> i & 1 else "+" for i in range(len(F)))
                print("   sample pattern", signs, " x = (1/%d)*" % q2, X)
        total = sum(seen)
        print(f"   witnesses checked: {checked}; distinct patterns: {total} of {1 << len(F)}")
        ok &= checked == total == 1 << len(F)

        ns, nd = distinct_subset_sums(F, D)
        rel, maps = count_relations(F, D)
        print(f"   subset sums: {ns}, distinct: {nd};  zero-sum maps c: {rel} among {maps} maps")
        ok &= ns == nd and rel == 1
        print(f"   time {time.time() - t0:.1f}s")
        E, r, q, W = F, D, q2, newW

    print("side checks")
    G = [(1, 0), (0, 1), (1, 1), (1, -1)]
    pats = {pattern_int(G, X, 8) for X in product(range(16), repeat=2)} - {None}
    print("   {e1,e2,e1+e2,e1-e2} in Z^2: patterns", len(pats), "of 16; zero-sum maps",
          count_relations(G, 2)[0], "(1 would mean quasi-independent)")
    H = [(1, 0), (0, 1), (1, 1)]
    pats = {pattern_int(H, X, 8) for X in product(range(16), repeat=2)} - {None}
    print("   {e1,e2,e1+e2} in Z^2: patterns", len(pats), "of 8; zero-sum maps",
          count_relations(H, 2)[0])
    pats = {pattern_int([(1,), (-1,)], (X,), 8) for X in range(16)} - {None}
    print("   negative control {1,-1} in Z^1: patterns", len(pats), "of 4")

    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
