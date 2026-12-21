#!/usr/bin/env python3
"""Feasibility test (heuristic, not a proof) of a size comparison for a fixed root y0 = 1/c.

If P_l^{(r)}(1/sqrt(c)) = 0 then N = c^{M-2} Qt'(1/c) is a nonzero integer (Qt = primitive part of Q).
 * archimedean lower bound L for log|N| (Sonine monotone quantity, valid at an actual root);
 * p-adic upper bound U = sum_p E_p log p with
     E_p = v_p(lc^2 K) - min_{j<M} v_p(mu_j)   for p not dividing c, p <= M (or p | c-1),
     E_p = v_p(a_0/kappa) - v_p(c)              for p | c,
     E_p = 0                                     for p > M, p not dividing 2c(c-1).
Prints L - U (a positive value would exclude the pair (l, r) for this c, if all bounds are valid).
"""
import sys
from math import factorial, gcd, log, lgamma
from functools import reduce


def primes_upto(N):
    s = bytearray([1]) * (N + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(N**0.5) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N + 1) if s[i]]


def vp(n, p):
    if n == 0:
        return 10**9
    v = 0
    while n % p == 0:
        n //= p; v += 1
    return v


def vfact(n, p):
    v = 0
    while n:
        n //= p; v += n
    return v


def analyse(l, r, c, PR):
    n = l - r
    M, d = divmod(n, 2)
    if M < 2:
        return None
    a = [factorial(2*l-2*k) // (factorial(k)*factorial(l-k)*factorial(n-2*k)) for k in range(M+1)]
    kap = reduce(gcd, a)
    x0sq = 1.0 / c
    T1num = l*(l+1)*(1 - x0sq) - r*r
    if T1num <= 0:
        return 'forbidden'
    # log|f(0)| or log|f'(0)| : 2^{-l} a_M
    logaM = log(a[M]) if a[M] < 10**300 else (len(str(a[M])) - 1) * log(10) + log(int(str(a[M])[:15]) / 1e14)
    def biglog(z):
        sz = str(z)
        if len(sz) < 300:
            return log(z)
        return (len(sz) - 1) * log(10) + log(int(sz[:15]) / 1e14)
    logkap = biglog(kap)
    # log of T2: f(0)^2 + f'(0)^2/(l(l+1)-r^2) >= (2^{-l} a_M)^2 * (1 if d==0 else 1/(l(l+1)-r^2))
    logT2 = 2*(-l*log(2) + logaM) - (log(l*(l+1) - r*r) if d == 1 else 0.0)
    logfp = 0.5*(log(T1num) - (r+2)*log(1 - x0sq) + logT2)
    L = (M-2)*log(c) + (l-1)*log(2) + 0.5*(d+1)*log(c) + logfp - logkap
    # p-adic side
    U = 0.0
    a0k = a[0] // kap
    for p in PR:
        if p > max(M, c):
            break
        if c % p == 0:
            E = vp(a0k, p) - vp(c, p)
            U += max(E, 0) * log(p)
            continue
        if p > M and (c - 1) % p != 0:
            continue
        # v_p(K)
        vK = vfact(M, p)
        vK += sum(vp(2*d+1+2*i, p) for i in range(M))
        vK += sum(vp(r+1+i, p) for i in range(M))
        vK += sum(vp(2*r+2*d+3+2*i, p) for i in range(M-1))
        vK -= 2*sum(vp(2*r+2*d+3+2*i, p) for i in range(2*M-1))
        if p == 2:
            vK += 2*M - 1
        vC = 2*vp(a0k, p) + vK
        mv = 0; cur = 0
        for j in range(1, M):
            i = j - 1
            cur += vp(2*d+1+2*i, p) - vp(2*d+2*r+3+2*i, p)
            mv = min(mv, cur)
        E = vC - mv
        U += max(E, 0) * log(p)
    return L, U


if __name__ == '__main__':
    c = int(sys.argv[1]); Lmax = int(sys.argv[2]); step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    PR = primes_upto(4*Lmax + 10)
    for l in range(20, Lmax + 1, step):
        worst = None
        for r in range(0, l - 3):
            res = analyse(l, r, c, PR)
            if res is None or res == 'forbidden':
                continue
            L, U = res
            if worst is None or L - U < worst[0]:
                worst = (L - U, r, L, U)
        if worst:
            print(f"c={c} l={l} worst r={worst[1]} (r/l={worst[1]/l:.3f}) L-U={worst[0]:.2f} L={worst[2]:.2f} U={worst[3]:.2f}", flush=True)
