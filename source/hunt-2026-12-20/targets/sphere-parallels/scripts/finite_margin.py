#!/usr/bin/env python3
"""Exploratory: evaluate the master inequality (9.1) of CONSTRUCTOR.md at finite l, for every r in
the admissible window (r^2 < (1-y0) l(l+1), M >= 2), with
  RHS upper bound: B2 log 2 + sum_{p in S} Jbound_p log p,  Jbound_p = level bound of Lemma 7.1;
  LHS lower bound: (3.1)-terms + sum over p in (M, n], p^2 > 2l, p !| bc(c-b), of v_p(at_M) log p
                    with v_p(at_M) from Lemma 8.1 (other primes of P_> dropped).
If LHS > RHS for every admissible r at a given l, then (9.1) shows Z(y0) has no element at that l
(with M >= 2).  Floating-point logs: margins are reported, not certified.
Usage: python3 finite_margin.py b c l1 l2 [step]
"""
import sys
from math import log, sqrt, gcd
sys.path.insert(0, '.')
from lemmas_exact import primes_upto, s2


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k


def Jbound(p, M, l):
    tot = 0; q = p
    while q <= 2*l:
        tot += 1 + M//q - (2*M + q)//(2*q)
        q *= p
    return tot


def margin(b, c, l, PR, badp):
    y0 = b/c
    e2 = v2(c - b)
    worst = None
    rmax = int(sqrt((1 - y0)*l*(l+1)))
    for r in range(0, min(l, rmax + 1) + 1):
        T = l*(l+1)*(c-b) - c*r*r
        if T < 1:
            continue
        n = l - r; M, d = divmod(n, 2)
        if M < 2:
            continue
        LHS = ((M - 2 + d/2)*log(c) - (d+1)/2*log(b) - log(2) + 0.5*log(T)
               + (r+2)/2*log(c/(c-b)) - d/2*log(l*(l+1) - r*r))
        # primes in (M, n] with p^2 > 2l, p not dividing bc(c-b): Lemma 8.1
        for p in PR:
            if p <= M:
                continue
            if p > n:
                break
            if p*p <= 2*l or p in badp:
                continue
            K0 = (n - p)//2
            lo, hi = 2*l - 2*M + 1, 2*l - 2*K0 - 1
            # odd multiples of p in [lo, hi]
            first = ((lo + p - 1)//p)*p
            if first % 2 == 0:
                first += p
            if first > hi:
                LHS += log(p)
        B2 = (M - 1)*min(e2, 2) + 1 + max(s2(r + j) for j in range(2*M))
        RHS = B2*log(2)
        for p in PR:
            if p == 2:
                continue
            if p > M and p not in badp:
                if p > M:
                    continue
            if p <= M or p in badp:
                RHS += Jbound(p, M, l)*log(p)
        mg = LHS - RHS
        if worst is None or mg < worst[0]:
            worst = (mg, r, M)
    return worst


if __name__ == '__main__':
    b, c, l1, l2 = map(int, sys.argv[1:5])
    step = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    PR = primes_upto(2*l2 + 10)
    badp = set(p for p in PR if p > 2 and (b*c*(c-b)) % p == 0)
    fails = []
    for l in range(l1, l2 + 1, step):
        w = margin(b, c, l, PR, badp)
        if w is None:
            continue
        if w[0] <= 0:
            fails.append((l, w[1], w[2], round(w[0], 3)))
        if l % max(step, (l2 - l1)//10 or 1) == 0:
            print(f"y0={b}/{c} l={l}: min over r of LHS-RHS = {w[0]:.3f} at r={w[1]} (M={w[2]})", flush=True)
    print(f"y0={b}/{c}, l in [{l1},{l2}] step {step}: #l where (9.1) does not exclude all r: {len(fails)}")
    if fails:
        print("last such l:", fails[-10:])
