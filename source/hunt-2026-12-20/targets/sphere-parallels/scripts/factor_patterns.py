#!/usr/bin/env python3
"""Exact factorisation patterns of Q~_{l,r} over Z, for 0 <= r <= l <= L with M >= 2.

Consistency check against the irreducibility claims in Xie's Zenodo preprint (Proposition 5.4 and
Corollary 5.5 of "Eventual irreducibility and Galois groups of Gegenbauer polynomials"). Not used
in any proof. Q~_{l,r} is, up to a constant, Xie's H_{m, r+1/2, delta}(Y) with m = M, Y = x^2.

Output (out/factor_patterns_L{L}.txt):
  one line per reducible Q~_{l,r}:  l r M D=2+(2r+1)/M  factor degrees
  (a) reducible cases with no linear factor;
  (b) for each K, the largest M among reducible cases with D <= K;
  (c) irreducible factors of degree >= 2, including the irreducible Q~_{l,r} themselves, that occur
      for two distinct pairs (l, r), i.e. algebraic y0 of degree >= 2 lying in Z(y0) twice.
      Factors are bucketed by (degree, hash of the normalised coefficient tuple); every bucket with
      two or more pairs is then compared exactly, so a hash collision cannot produce a false entry
      and a genuine coincidence cannot be missed.
Usage: python3 factor_patterns.py L [processes]
"""
import sys, time
from fractions import Fraction
from math import factorial, gcd
from functools import reduce
from multiprocessing import Pool
import flint


def Qtilde_poly(l, r):
    n = l - r
    M = n // 2
    a = [factorial(2*l - 2*k) // (factorial(k) * factorial(l - k) * factorial(n - 2*k)) for k in range(M + 1)]
    kap = reduce(gcd, a)
    co = [0] * (M + 1)
    for k in range(M + 1):
        co[M - k] = (-1)**k * (a[k] // kap)
    return flint.fmpz_poly(co)


def normalise(f):
    co = [int(c) for c in f.coeffs()]
    g = reduce(gcd, co)
    co = [c // g for c in co]
    if co[-1] < 0:
        co = [-c for c in co]
    return tuple(co)


def work(l):
    rows, keys = [], []
    for r in range(0, l + 1):
        M = (l - r) // 2
        if M < 2:
            continue
        _, facs = Qtilde_poly(l, r).factor()
        for f, e in facs:
            if f.degree() >= 2:
                keys.append(((f.degree(), hash(normalise(f))), (l, r)))
        if len(facs) == 1 and facs[0][1] == 1:
            continue
        degs = sorted([f.degree() for f, e in facs for _ in range(e)])
        rows.append((l, r, M, degs, None))
    return rows, keys


def exact_factors(l, r):
    _, facs = Qtilde_poly(l, r).factor()
    return {normalise(f) for f, e in facs if f.degree() >= 2}


if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    t0 = time.time()
    allrows, buckets, nfac = [], {}, 0
    with Pool(procs) as pool:
        for rows, keys in pool.imap(work, range(2, L + 1), chunksize=1):
            allrows.extend(rows)
            for key, pair in keys:
                buckets.setdefault(key, []).append(pair)
                nfac += 1
    allrows.sort()
    out = []
    out.append(f"# reducible Q~_(l,r) over Z, 0<=r<=l<={L}, M>=2; columns: l r M D=2+(2r+1)/M factor-degrees")
    for l, r, M, degs, big in allrows:
        D = Fraction(2*r + 1, M) + 2
        out.append(f"{l} {r} {M} {float(D):.4f} {degs}")
    out.append(f"# number of reducible pairs: {len(allrows)}")
    nolin = [(l, r, M, degs) for l, r, M, degs, big in allrows if 1 not in degs]
    out.append(f"# (a) reducible with no linear factor: {len(nolin)}")
    for row in nolin:
        out.append(f"#     {row}")
    for K in (4, 8, 16, 32, 64, 128):
        cand = [(M, l, r) for l, r, M, degs, big in allrows if Fraction(2*r + 1, M) + 2 <= K]
        best = max(cand) if cand else None
        out.append(f"# (b) K={K}: largest M among reducible pairs with D<=K: "
                   + (f"M={best[0]} at (l,r)=({best[1]},{best[2]})" if best else "none"))
    shared = []
    for key, pairs in buckets.items():
        if len(pairs) < 2:
            continue
        exact = {}
        for pair in pairs:
            for f in exact_factors(*pair):
                if (len(f) - 1, hash(f)) == key:
                    exact.setdefault(f, set()).add(pair)
        for f, ps in exact.items():
            if len(ps) >= 2:
                shared.append((sorted(ps), f))
    out.append(f"# (c) irreducible factors of degree >= 2 examined (with multiplicity over pairs): {nfac}")
    out.append(f"# (c) such factors shared by distinct pairs: {len(shared)}")
    for ps, f in sorted(shared):
        out.append(f"#     degree {len(f)-1}, pairs {ps}, coefficients (low to high) {list(f)}")
    out.append(f"# completed L={L} in {time.time()-t0:.1f}s")
    with open(f'../out/factor_patterns_L{L}.txt', 'w') as fo:
        fo.write("\n".join(out) + "\n")
    print("\n".join(out[-25:]))
