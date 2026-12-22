#!/usr/bin/env python3
"""Singular-series term at x=(1/2,...,1/2):
   M_half = (-1)^lam (c_Q/(10Q^2)) (sum_k W(k)) sum_{Q<=q<=2Q} A_{q'(q)}(lam),
   q'(q) = 2q (q odd), q/2 (q = 2 mod 4), q (4 | q)   [denominator of a/q + 1/2].
Compared with M0 (x = 0).  Usage: python3 main_half.py n L Q [Q ...]"""
import sys, math
import numpy as np
from kq0 import R_array, hat_eta, phi_upto, A_q, INT_ETA

n, L = int(sys.argv[1]), int(sys.argv[2])
lam = L * L
N = math.isqrt(lam) + 1
Qs = [int(s) for s in sys.argv[3:]] or [N]
R = R_array(N, n, None)
m = np.arange(len(R))
ph = phi_upto(2 * max(Qs) + 2)
cache = {}
def A(q):
    if q not in cache:
        cache[q] = A_q(q, lam, n).real
    return cache[q]
for Q in Qs:
    W0 = float((R * hat_eta((m - lam) / (10.0 * Q * Q))).sum())
    cQ = 10 * Q * Q * INT_ETA / int(ph[Q:2 * Q + 1].sum())
    s0 = sum(A(q) for q in range(Q, 2 * Q + 1))
    sh = sum(A(2 * q if q % 2 else (q // 2 if q % 4 == 2 else q)) for q in range(Q, 2 * Q + 1))
    M0 = cQ / (10 * Q * Q) * W0 * s0
    Mh = (-1) ** (lam % 2) * cQ / (10 * Q * Q) * W0 * sh
    print(f"n={n} L={L} N={N} Q={Q}  M0={M0:.5g}  M_half={Mh:.5g}  M_half/M0={Mh/M0:.4f}", flush=True)
