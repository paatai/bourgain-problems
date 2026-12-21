#!/usr/bin/env python3
"""Check every inequality of the proof at the actual rational roots y0 = b/c (M >= 2) found by
rational_roots.py.  Exact integer/rational arithmetic; logarithms with mpmath (60 digits) only in
the archimedean comparisons.

For each root:
  N = c^(M-2) Q~'(y0)                                   (nonzero integer)
  [R]  root identity  s(y0) H'(y0) Q_H(y0) = at_0^2 K   (exact, H = Q~)
  [A]  Sonine lower bound  lowN <= log|N|
  [2]  v2(N) <= v2(K) - g - eta_S - e2 + 2   (e2 >= 2)   /   v2(K) - g - eta_S - M   (e2 = 1)
       and both <= B2 = (M-1)min(e2,2) + 1 + max_{j<2M} s(r+j)
  [p]  odd p <= M or p | bc(c-b):  v_p(N) <= E_p - v_p(c)  (p | c)  /  E_p - v_p(b(c-b))  (p !| c)
  [P]  no odd prime p > M with p !| bc(c-b) divides N   (cofactor = 1)
  [F]  final inequality  LHS_core + sum_{odd p not in S} v_p(at_M) log p  <=  B2 log 2 + sum_{p in S} J'_p log p
Usage: python3 chain_at_roots.py roots_file [roots_file ...]
"""
import sys
from fractions import Fraction as Fr
from math import factorial, gcd
from functools import reduce
import mpmath
from mpmath import mpf, log
mpmath.mp.dps = 60

sys.path.insert(0, '.')
from lemmas_exact import primes_upto, v, s2, data, K_exact, mu_exact, poch


def check_root(l, r, b, c, verbose=True):
    n, M, d, a, kap, at = data(l, r)
    assert M >= 2
    y0 = Fr(b, c)
    # H = Q~ by degree
    H = [0]*(M+1)
    for k in range(M+1):
        H[M-k] = (-1)**k * at[k]
    Hy = sum(Fr(H[i]) * y0**i for i in range(M+1))
    assert Hy == 0, "not a root"
    Hp = sum(Fr(i*H[i]) * y0**(i-1) for i in range(1, M+1))
    Nq = Fr(c)**(M-2) * Hp
    assert Nq.denominator == 1 and Nq != 0
    N = Nq.numerator
    out = {}
    # [R] root identity
    K = K_exact(M, d, r)
    mu = [mu_exact(j, d, r) for j in range(2*M)]
    QH = sum(Fr(H[i]) * sum(y0**(i-1-j) * mu[j] for j in range(i)) for i in range(1, M+1))
    sig = y0*(1 - y0)
    out['R'] = (sig*Hp*QH == Fr(at[0])**2 * K)
    # [A] Sonine
    T1num = l*(l+1)*(c-b) - c*r*r
    assert T1num >= 1
    lowN = ((M - 2 + mpf(d)/2)*log(c) - mpf(d+1)/2*log(b) - log(2) + log(T1num)/2
            + mpf(r+2)/2*log(mpf(c)/(c-b)) + log(at[M]) - mpf(d)/2*log(l*(l+1) - r*r))
    logN = log(abs(N))
    out['A'] = (lowN <= logN, float(logN - lowN))
    # [2] 2-adic
    e2 = v(c - b, 2)
    q = H
    from math import comb
    W = [sum(q[i]*comb(i, k) for i in range(k, M+1)) * (-1)**k for k in range(M+1)]
    g = min(v(W[k], 2) + 2*k for k in range(M+1) if W[k] != 0)
    vK2 = v(K, 2)
    etaS = min(s2(r) - s2(r + j) for j in range(2*M))
    fine = vK2 - g - etaS - e2 + 2 if e2 >= 2 else vK2 - g - etaS - M
    B2 = (M-1)*min(e2, 2) + 1 + max(s2(r + j) for j in range(2*M))
    v2N = v(N, 2)
    out['2'] = (v2N <= fine <= B2, v2N, fine, B2)
    # odd primes in S
    S = set(p for p in primes_upto(M) if p > 2)
    for x in (b, c, c - b):
        for p in primes_upto(abs(x)) if abs(x) > 1 else []:
            if p > 2 and x % p == 0:
                S.add(p)
    rest = abs(N) >> v2N
    okp = True
    RHS = B2*log(2)
    detail = []
    for p in sorted(S):
        eta = min(v(m, p) for m in mu)
        Ep = 2*v(at[0], p) + v(K, p) - eta
        Epr = Ep - v(c, p) if c % p == 0 else Ep - v(b*(c-b), p)
        vpN = v(N, p)
        if vpN > Epr:
            okp = False
        rest //= p**vpN
        Jp = Epr - v(at[M], p)
        RHS += Jp*log(p)
        if vpN:
            detail.append((p, vpN, Epr))
    out['p'] = (okp, detail)
    out['P'] = (rest == 1, rest)
    # [F] final inequality: LHS_core + sum_{odd p not in S} v_p(at_M) log p
    LHS = lowN - log(at[M])
    rem = at[M]
    for p in S:
        while rem % p == 0:
            rem //= p
    assert rem % 2 == 1
    LHS += log(rem)          # = sum over odd p not in S of v_p(at_M) log p
    out['F'] = (LHS <= RHS, float(RHS - LHS), float(LHS), float(RHS))
    return N, out


if __name__ == '__main__':
    files = sys.argv[1:]
    roots = []
    for fn in files:
        for line in open(fn):
            if line.startswith('#') or not line.strip():
                continue
            l, r, M, b, c, e = map(int, line.split())
            if M >= 2:
                roots.append((l, r, b, c))
    print(f"{len(roots)} rational roots with M >= 2")
    allok = True
    for (l, r, b, c) in roots:
        N, o = check_root(l, r, b, c)
        ok = o['R'] and o['A'][0] and o['2'][0] and o['p'][0] and o['P'][0] and o['F'][0]
        allok &= ok
        print(f"(l,r)=({l},{r}) M={(l-r)//2} y0={b}/{c}: N={N}  identity:{o['R']}  "
              f"Sonine margin log|N|-lowN={o['A'][1]:.3f}  v2(N)={o['2'][1]}<=fine {o['2'][2]}<=B2 {o['2'][3]}  "
              f"odd p in S [p,v_p(N),bound]: {o['p'][1]} ok={o['p'][0]}  cofactor(P>)={o['P'][1]}  "
              f"final: RHS-LHS={o['F'][1]:.3f} (LHS={o['F'][2]:.3f}, RHS={o['F'][3]:.3f})  ALL OK={ok}")
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
