#!/usr/bin/env python3
"""Exact list of all rational roots y0 = b/c of Q~_{l,r} (the primitive part of Q_{l,r}, where
P_l^{(r)}(x) = 2^{-l} x^delta Q_{l,r}(x^2)), for 0 <= r <= l <= L.

Method: exact factorisation over Z with FLINT (python-flint), keep the linear factors c*y - b.
Output: one line per (l, r, b, c) with M = floor((l-r)/2) >= 1, written to out/rational_roots_L{L}.txt.
Usage: python3 rational_roots.py L
"""
import sys, time
from math import factorial, gcd
from functools import reduce
import flint


def Qcoeffs(l, r):
    """a_k, k=0..M, with Q(y) = sum_k (-1)^k a_k y^(M-k)."""
    n = l - r
    M = n // 2
    return [factorial(2*l - 2*k) // (factorial(k) * factorial(l - k) * factorial(n - 2*k)) for k in range(M + 1)]


def Qtilde_poly(l, r):
    a = Qcoeffs(l, r)
    M = len(a) - 1
    kap = reduce(gcd, a)
    # fmpz_poly takes coefficients in increasing degree: coefficient of y^(M-k) is (-1)^k a_k
    co = [0] * (M + 1)
    for k in range(M + 1):
        co[M - k] = (-1)**k * (a[k] // kap)
    return flint.fmpz_poly(co), kap


def rational_roots(l, r):
    P, kap = Qtilde_poly(l, r)
    if P.degree() < 1:
        return []
    c0, facs = P.factor()
    res = []
    for f, e in facs:
        if f.degree() == 1:
            c1, c0_ = int(f[1]), int(f[0])   # c1*y + c0_ = 0  ->  y = -c0_/c1
            b, c = -c0_, c1
            if c < 0:
                b, c = -b, -c
            res.append((b, c, e))
    return res


if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    L0 = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    t0 = time.time()
    rows = []
    with open(f'../out/rational_roots_L{L0}-{L}.txt' if L0 > 1 else f'../out/rational_roots_L{L}.txt', 'w') as fo:
        fo.write(f"# all rational roots y0=b/c of Q~_(l,r), 0<=r<=l, {L0}<=l<={L}, M=floor((l-r)/2)>=1; columns: l r M b c multiplicity\n")
        for l in range(L0, L + 1):
            for r in range(0, l + 1):
                if (l - r) // 2 < 1:
                    continue
                for (b, c, e) in rational_roots(l, r):
                    rows.append((l, r, b, c, e))
                    fo.write(f"{l} {r} {(l-r)//2} {b} {c} {e}\n")
            fo.flush()
            if l % 50 == 0:
                print(f"  done l={l}, {time.time()-t0:.0f}s", flush=True)
        fo.write(f"# completed: l from {L0} to {L}\n")
    print(f"L={L0}..{L}: {len(rows)} rational roots found in {time.time()-t0:.1f}s")
    big = [(l, r, b, c) for (l, r, b, c, e) in rows if (l - r)//2 >= 2]
    print(f"with M>=2: {len(big)}")
    for row in big[:60]:
        print(row)
