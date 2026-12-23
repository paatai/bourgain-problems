#!/usr/bin/env python3
"""AUDIT (sign-converse, P028).  Exact upper bounds for V(D), to compare with the lower bounds of recursion_exact.py.

If F in {-1,0,1}^D is sign-shattered, |F| = n, rank F = d, then (project to d coordinates that are independent on span F; the
relation lattice and hence the sign patterns do not change)
    2^n <= #cells <= 2^d sum_{|J|=d} |det F_J| <= 2^d C(n,d)^{1/2} det(M)^{1/2},   M = sum f f^T,   det M <= (tr M / d)^d.
Cell count: a generic linear form attains its minimum on every (bounded) cell at one vertex; perturbing the hyperplanes through a vertex
shows that a vertex is the minimum of at most as many cells as there are bases J through it; J has 2^d |det F_J| vertices on the torus.
Integer arithmetic only."""
from math import comb

def max_trace(n, d):
    """largest sum of |f|^2 over n vectors of {-1,0,1}^d minus {0}, distinct up to sign"""
    t = 0
    for w in range(d, 0, -1):
        k = min(n, comb(d, w) * 2 ** (w - 1))
        t += k * w
        n -= k
        if n == 0:
            return t
    return None                                   # fewer than n such vectors exist

def possible(n, D):
    for d in range(1, min(D, n) + 1):
        t = max_trace(n, d)
        if t is not None and 4 ** n * d ** d <= 4 ** d * comb(n, d) * t ** d:
            return True
    return False

def upper(D):
    n = 1                                         # subsets of shattered sets are shattered, so the first impossible n is a bound
    while possible(n + 1, D):
        n += 1
    return n

def lower(N):
    V = {0: 0, 1: 1, 2: 4, 3: 8, 4: 12}
    for D in range(5, N + 1):
        V[D] = max(V[r] + V[D - r] + min(r, D - r) for r in range(1, D // 2 + 1))
    return V

if __name__ == "__main__":
    L = lower(64)
    print("   D   lower   upper   (D/2)log2(D)")
    from math import log2
    for D in list(range(1, 17)) + [32, 64]:
        print(f"{D:5d} {L[D]:7d} {upper(D):7d}   {D / 2 * log2(D):9.1f}")
