#!/usr/bin/env python3
"""Exact check of the per-prime inequality J_p <= 1 for odd primes p with p <= M (all p, report by range),
where J_p = 2 v_p(a_0) - kappa_p - v_p(a_M) + v_p(K) - eta_p,
  a_k = (2l-2k)!/(k!(l-k)!(n-2k)!), kappa_p = min_k v_p(a_k),
  K = M! (d+1/2)_M (r+1)_M (r+d+3/2)_{M-1} / (r+d+3/2)_{2M-1}^2,
  eta_p = min_{0<=j<=2M-1} v_p(mu_j), mu_j = (d+1/2)_j/(r+d+3/2)_j.
Uses Legendre's formula; integer arithmetic only."""
import sys
from bounds import primes_upto

def vfact(N, p):
    s = 0
    while N:
        N //= p; s += N
    return s

def vodd_prod(lo, hi, p):
    """v_p of product of odd integers in [lo, hi] (p odd)."""
    if hi < lo: return 0
    s = 0; q = p
    while q <= hi:
        # odd multiples of q in [lo, hi]
        cnt = (hi // q + 1) // 2 - ((lo - 1) // q + 1) // 2
        s += cnt; q *= p
    return s

def Jp(l, r, p):
    n = l - r; M, d = divmod(n, 2)
    va = [vfact(2*l-2*k, p) - vfact(k, p) - vfact(l-k, p) - vfact(n-2*k, p) for k in range(M+1)]
    kap = min(va)
    # K: (d+1/2)_M = prod_{i<M} (2d+1+2i)/2 ; (r+1)_M ; (r+d+3/2)_j = prod_{i<j}(2r+2d+3+2i)/2 (p odd: ignore 2s)
    vK = vfact(M, p) + vodd_prod(2*d+1, 2*d+2*M-1, p) + vfact(r+M, p) - vfact(r, p) \
         + vodd_prod(2*r+2*d+3, 2*r+2*d+2*(M-1)+1, p) - 2*vodd_prod(2*r+2*d+3, 2*r+2*d+2*(2*M-1)+1, p)
    eta = 0
    for j in range(1, 2*M):
        v = vodd_prod(2*d+1, 2*d+2*j-1, p) - vodd_prod(2*r+2*d+3, 2*r+2*d+2*j+1, p)
        eta = min(eta, v)
    return 2*va[0] - kap - va[M] + vK - eta

L = int(sys.argv[1])
PR = primes_upto(4*L)
worst_big = -99; worst_small = -99; wb = ws = None
viol_big = 0; tot_big = 0
for l in range(2, L+1):
    for r in range(0, l+1):
        n = l - r; M, d = divmod(n, 2)
        if M < 3: continue
        for p in PR[1:]:
            if p > M: break
            J = Jp(l, r, p)
            if p*p > 4*l:
                tot_big += 1
                if J > 1: viol_big += 1
                if J > worst_big: worst_big, wb = J, (l, r, p)
            else:
                if J > worst_small: worst_small, ws = J, (l, r, p)
print(f"l <= {L}: first-power range (p^2 > 4l, p <= M): {tot_big} cases, max J_p = {worst_big} at {wb}, #J_p>1: {viol_big}")
print(f"           small primes (p^2 <= 4l): max J_p = {worst_small} at {ws}")
