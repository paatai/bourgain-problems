#!/usr/bin/env python3
"""Exact (integer / rational) checks of the lemmas used in CONSTRUCTOR.md, over finite ranges.
These checks are sanity checks of proved statements; the proofs are in CONSTRUCTOR.md.

Notation: n = l - r = 2M + delta, a_k = (2l-2k)!/(k!(l-k)!(n-2k)!), Q(y) = sum_k (-1)^k a_k y^(M-k),
kappa = gcd(a_k), at_k = a_k/kappa, K = M!(d+1/2)_M (r+1)_M (r+d+3/2)_{M-1} / (r+d+3/2)_{2M-1}^2,
mu_j = (d+1/2)_j/(r+d+3/2)_j, E_p = v_p(at_0^2 K) - eta_p, eta_p = min_{0<=j<=2M-1} v_p(mu_j),
J_p = E_p - v_p(at_M).

 [L1] parity: Q~ = (1+y)^M mod 2, v2(at_0) = v2(at_M) = 0.               (l <= 150)
 [L2] Jacobi ODE 2 s Q'' + ((2d+1)-(2d+2r+3)y) Q' + M(2M+2d+2r+1) Q = 0.  (l <= 80)
 [L3] K = (2M+r+d+1/2) * I[pi_M^2] (pi_M monic orth. poly), I via moments. (l <= 60)
 [L4] J_p <= sum_{q=p^i<=2l} (1 + floor(M/q) - floor(M/q+1/2)) for all odd p < 2l,
      with J_p computed from the exact integers/rationals.               (l <= 70)
      and the per-level piece bounds T1<=-G(M), T3<=F(M)-F(r+M), T4<=F(r)+1 (l <= 300, all odd p^i <= 2l)
 [L5] for primes p in (M, n] with p^2 > 2l:
      v_p(at_M) = 1 - [exists odd multiple of p in [2l-2M+1, 2l-2K0-1]], K0 = floor((n-p)/2);
      and floor((2l-2M)/p) odd  ==>  v_p(at_M) = 1.                      (l <= 200)
 [L6] 2-adic data: W(w) = Q~(1-w) is a constant times 2F1(-M, M+r+d+1/2; r+1; w);
      g = min_k (v2(W_k) + 2k) >= 2M - s(r+M);
      v2(K) = 4M - 1 - s(M) - s(r+M) + s(r);  v2(mu^S_j) = s(r) - s(r+j) where mu^S_j = 4^-j I[(1-y)^j]. (l <= 120)
"""
from fractions import Fraction as Fr
from math import factorial, gcd, comb
from functools import reduce
import sys


def primes_upto(N):
    s = bytearray([1]) * (N + 1); s[0:2] = b'\x00\x00'
    for i in range(2, int(N**0.5) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N + 1) if s[i]]


def v(x, p):
    if x == 0:
        return 10**9
    if isinstance(x, Fr):
        return v(x.numerator, p) - v(x.denominator, p)
    x = abs(x); k = 0
    while x % p == 0:
        x //= p; k += 1
    return k


def s2(x):
    return bin(x).count('1')


def data(l, r):
    n = l - r; M, d = divmod(n, 2)
    a = [factorial(2*l-2*k) // (factorial(k)*factorial(l-k)*factorial(n-2*k)) for k in range(M+1)]
    kap = reduce(gcd, a)
    at = [x // kap for x in a]
    return n, M, d, a, kap, at


def poch(x, k):
    out = Fr(1)
    for i in range(k):
        out *= (x + i)
    return out


def K_exact(M, d, r):
    h = Fr(1, 2)
    return Fr(factorial(M)) * poch(d + h, M) * poch(Fr(r + 1), M) * poch(r + d + 1 + h, M - 1) / poch(r + d + 1 + h, 2*M - 1)**2


def mu_exact(j, d, r):
    h = Fr(1, 2)
    return poch(d + h, j) / poch(r + d + 1 + h, j)


def check_L1(Lmax=150):
    bad = 0; cnt = 0
    for l in range(2, Lmax + 1):
        for r in range(0, l + 1):
            n, M, d, a, kap, at = data(l, r)
            if M < 1:
                continue
            cnt += 1
            for k in range(M + 1):
                if at[k] % 2 != comb(M, k) % 2:
                    bad += 1
            if at[0] % 2 == 0 or at[M] % 2 == 0:
                bad += 1
    return f"[L1] parity: {cnt} polynomials, violations: {bad}"


def check_L2(Lmax=80):
    bad = 0; cnt = 0
    for l in range(2, Lmax + 1):
        for r in range(0, l + 1):
            n, M, d, a, kap, at = data(l, r)
            if M < 1:
                continue
            cnt += 1
            # Q as list by degree: coefficient of y^i is q[i]
            q = [0]*(M+1)
            for k in range(M+1):
                q[M-k] = (-1)**k * a[k]
            # compute 2y(1-y)Q'' + ((2d+1)-(2d+2r+3)y)Q' + M(2M+2d+2r+1)Q coefficientwise
            out = [0]*(M+2)
            for i in range(M+1):
                c = q[i]
                if i >= 2:
                    out[i-1] += 2*c*i*(i-1)      # 2y * i(i-1) y^(i-2)
                    out[i]   -= 2*c*i*(i-1)      # -2y^2 * ...
                if i >= 1:
                    out[i-1] += (2*d+1)*c*i
                    out[i]   -= (2*d+2*r+3)*c*i
                out[i] += M*(2*M+2*d+2*r+1)*c
            if any(out):
                bad += 1
    return f"[L2] Jacobi ODE: {cnt} polynomials, violations: {bad}"


def check_L3(Lmax=60):
    bad = 0; cnt = 0
    for l in range(2, Lmax + 1):
        for r in range(0, l + 1):
            n, M, d, a, kap, at = data(l, r)
            if M < 1:
                continue
            cnt += 1
            mu = [mu_exact(j, d, r) for j in range(2*M + 1)]
            # monic pi_M(y) = Q/a_0 ; I[pi^2] = sum_{i,j} c_i c_j mu_{i+j}
            c = [Fr(0)]*(M+1)
            for k in range(M+1):
                c[M-k] = Fr((-1)**k * a[k], a[0])
            Ipi2 = sum(c[i]*c[j]*mu[i+j] for i in range(M+1) for j in range(M+1))
            lhs = (2*M + r + d + Fr(1, 2)) * Ipi2
            if lhs != K_exact(M, d, r):
                bad += 1
            # orthogonality sanity: I[pi * y^i] = 0 for i < M
            for i in range(M):
                if sum(c[j]*mu[i+j] for j in range(M+1)) != 0:
                    bad += 1
    return f"[L3] K = (2M+alpha+beta+1) I[pi_M^2] and orthogonality: {cnt} cases, violations: {bad}"


def check_L4_exact(Lmax=70):
    """J_p from exact integers/rationals versus the level bound."""
    bad = 0; cnt = 0; maxJ_first = -99; tight = 0
    for l in range(2, Lmax + 1):
        P = [p for p in primes_upto(2*l) if p > 2]
        for r in range(0, l + 1):
            n, M, d, a, kap, at = data(l, r)
            if M < 1:
                continue
            K = K_exact(M, d, r)
            mus = [mu_exact(j, d, r) for j in range(2*M)]
            for p in P:
                cnt += 1
                eta = min(v(m, p) for m in mus)
                J = 2*v(at[0], p) + v(K, p) - eta - v(at[M], p)
                bound = 0; q = p
                while q <= 2*l:
                    bound += 1 + M//q - (2*M + q)//(2*q)
                    q *= p
                if J > bound:
                    bad += 1
                if J == bound:
                    tight += 1
                if p*p > 2*l and p <= M:
                    maxJ_first = max(maxJ_first, J)
    return (f"[L4a] J_p (exact) <= level bound: {cnt} cases (l<={Lmax}, all r, odd p<2l), violations: {bad},"
            f" equality in {tight} cases; max J_p over p<=M, p^2>2l: {maxJ_first}")


def check_L4_pieces(Lmax=300):
    bad = 0; cnt = 0
    for l in range(2, Lmax + 1):
        P = [p for p in primes_upto(2*l) if p > 2]
        for r in range(0, l + 1):
            n = l - r; M, d = divmod(n, 2)
            if M < 1:
                continue
            for p in P:
                q = p
                while q <= 2*l:
                    F = lambda x: x // q
                    G = lambda x: (2*x + q) // (2*q)
                    T1 = -2*F(2*M + d) + 2*F(M) + G(M + d)
                    T3 = max(F(k) + F(n - 2*k) - G(l - k) for k in range(M + 1))
                    T4 = max(G(r + d + j + 1) - G(d + j) for j in range(2*M))
                    cnt += 1
                    if T1 > -G(M) or T3 > F(M) - F(r + M) or T4 > F(r) + 1:
                        bad += 1
                    q *= p
    return f"[L4b] per-level pieces T1<=-G(M), T3<=F(M)-F(r+M), T4<=F(r)+1: {cnt} (l,r,q) cases, violations: {bad}"


def check_L5(Lmax=200):
    bad = 0; cnt = 0; suff_bad = 0; suff_cnt = 0
    for l in range(2, Lmax + 1):
        P = primes_upto(2*l)
        for r in range(0, l + 1):
            n, M, d, a, kap, at = data(l, r)
            if M < 1:
                continue
            for p in P:
                if not (M < p <= n and p*p > 2*l):
                    continue
                cnt += 1
                K0 = (n - p)//2
                lo, hi = 2*l - 2*M + 1, 2*l - 2*K0 - 1
                exists = any(x % p == 0 and x % 2 == 1 for x in range(lo, hi + 1))
                pred = 0 if exists else 1
                act = v(at[M], p)
                if act != pred:
                    bad += 1
                if ((2*l - 2*M)//p) % 2 == 1:
                    suff_cnt += 1
                    if act != 1:
                        suff_bad += 1
    return (f"[L5] v_p(at_M) formula for p in (M,n], p^2>2l: {cnt} cases, violations: {bad};"
            f" sufficient condition floor((2l-2M)/p) odd => v_p(at_M)=1: {suff_cnt} cases, violations: {suff_bad}")


def check_L6(Lmax=120):
    bad = 0; cnt = 0; badg = 0; badK = 0; badmu = 0; badF = 0
    for l in range(2, Lmax + 1):
        for r in range(0, l + 1):
            n, M, d, a, kap, at = data(l, r)
            if M < 1:
                continue
            cnt += 1
            # coefficients of Q~ by degree
            q = [0]*(M+1)
            for k in range(M+1):
                q[M-k] = (-1)**k * at[k]
            # W(w) = Q~(1-w): W_k = sum_i q_i * C(i,k) * (-1)^k
            W = [sum(q[i]*comb(i, k) for i in range(k, M+1)) * (-1)**k for k in range(M+1)]
            # 2F1 ratio check: W_{k+1}/W_k = (k-M)(k+M+r+d+1/2)/((k+r+1)(k+1))
            for k in range(M):
                lhs = Fr(W[k+1]) * (k + r + 1) * (k + 1) * 2
                rhs = Fr(W[k]) * (k - M) * (2*k + 2*M + 2*r + 2*d + 1)
                if lhs != rhs:
                    badF += 1
            if reduce(gcd, W) != 1:
                badF += 1
            g = min(v(W[k], 2) + 2*k for k in range(M+1) if W[k] != 0)
            if g < 2*M - s2(r + M):
                badg += 1
            K = K_exact(M, d, r)
            if v(K, 2) != 4*M - 1 - s2(M) - s2(r + M) + s2(r):
                badK += 1
            for j in range(2*M):
                muS = Fr(1, 4**j) * poch(Fr(r + 1), j) / poch(r + d + Fr(3, 2), j)
                if v(muS, 2) != s2(r) - s2(r + j):
                    badmu += 1
    return (f"[L6] 2-adic data: {cnt} polynomials; 2F1/primitivity violations: {badF}, g-bound violations: {badg},"
            f" v2(K) formula violations: {badK}, v2(mu^S_j) violations: {badmu}")


if __name__ == '__main__':
    for f in (check_L1, check_L2, check_L3, check_L4_exact, check_L4_pieces, check_L5, check_L6):
        print(f(), flush=True)
