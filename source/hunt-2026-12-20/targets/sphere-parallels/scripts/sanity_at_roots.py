#!/usr/bin/env python3
"""Sanity check of the bounds at ACTUAL roots y0 = 1/c (where the inequalities must hold):
   lowN <= log|N| <= upN, and v_p(N) <= bound for each prime.
Actual roots with y0 = 1/c and M >= 2 are found by exhaustive exact search over small (l, r, c)."""
from math import log
from fractions import Fraction
from bounds import analyse, exact_N, primes_upto, vp, two_adic_bound, Ep_odd, coeffs
from math import gcd
from functools import reduce

PR = primes_upto(10000)
found = 0
bad = 0
for l in range(2, 140):
    for r in range(0, l - 3):
        n, M, d, a = coeffs(l, r)
        if M < 2:
            continue
        # candidate c: 1/c must be a root of Q;  c | a_0/kappa, scan divisors up to bound via exact eval
        kap = reduce(gcd, a)
        a0k = a[0] // kap
        aMk = a[M] // kap
        # integer root u=c of reversed poly R(u)=sum (-1)^k a_k u^k must divide a_0 (constant term of R) ... we use c | a0k
        # scan small odd c only (c up to 400) for speed
        for c in range(3, 400, 2):
            if a0k % c:
                continue
            Qv, N = exact_N(l, r, c)
            if Qv != 0:
                continue
            found += 1
            assert N.denominator == 1 and N != 0
            Nint = int(N)
            res = analyse(l, r, c, PR, want_detail=True)
            if not isinstance(res, dict):
                print("ROOT but analyse says", res, (l, r, c)); bad += 1; continue
            logN = log(abs(Nint))
            ok = res['lowN'] <= logN + 1e-9 and logN <= res['upN'] + 1e-9
            v2 = vp(Nint, 2)
            ok2 = v2 <= res['B2']
            okp = all(vp(Nint, p) <= E for p, E in res['detail'].items())
            # primes outside the support set must not divide N
            supp = set(res['detail']) | {2}
            okq = True
            for p in PR:
                if p > abs(Nint):
                    break
                if Nint % p == 0 and p not in supp:
                    okq = False
            print(f"root l={l} r={r} c={c} M={M}: lowN={res['lowN']:.2f} log|N|={logN:.2f} upN={res['upN']:.2f} "
                  f"v2(N)={v2} B2={res['B2']}  ok={ok and ok2 and okp and okq}")
            if not (ok and ok2 and okp and okq):
                bad += 1
print("roots found:", found, " violations:", bad)
