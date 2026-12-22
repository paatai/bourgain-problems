#!/usr/bin/env python3
"""K^Q(x) (all moduli) at a few points x = (c,...,c) and at random x, compared with
M0(x) := (c_Q/(10Q^2)) * (sum_{Q<=q<=2Q} A_q(lam)) * sum_k W(k) e(k.x)   (the m=0 / singular-series term).
Usage: python3 other_x.py n L Q [Q ...]     (env ONLY=0,1/2 restricts the list of points)"""
import sys, math
import numpy as np
from kq0 import R_array, S_all, hat_eta, mobius_upto, phi_upto, A_q, INT_ETA

n, L = int(sys.argv[1]), int(sys.argv[2])
lam = L * L
N = math.isqrt(lam) + 1
Qs = [int(s) for s in sys.argv[3:]] or [N]
rng = np.random.default_rng(1)
pts = [('0', np.zeros(n))] + [(f'1/{r}', np.full(n, 1.0 / r)) for r in (2, 3, 4, 5, 6)] \
    + [('(1/2,0,..,0)', np.array([0.5] + [0.0] * (n - 1)))] \
    + [(f'rand{i}', rng.random(n)) for i in range(3)]
import os
if os.environ.get('ONLY'):
    keep = os.environ['ONLY'].split(',')
    pts = [p for p in pts if p[0] in keep]
mu, isp = mobius_upto(2 * max(Qs) + 2)
ph = phi_upto(2 * max(Qs) + 2)
for Q in Qs:
    As = sum(A_q(q, lam, n) for q in range(Q, 2 * Q + 1)).real
    NQa = int(ph[Q:2 * Q + 1].sum())
    cQa = 10 * Q * Q * INT_ETA / NQa
    for name, x in pts:
        R = R_array(N, n, x)
        m = np.arange(len(R))
        Rw = R * hat_eta((m - lam) / (10.0 * Q * Q))
        Sa = S_all(Q, lam, len(R) - 1, mu)
        K = cQa / (10 * Q * Q) * float(np.dot(Rw, Sa))
        M0 = cQa / (10 * Q * Q) * float(Rw.sum()) * As
        conj = Q ** ((n - 2) / 2)
        print(f"n={n} L={L} N={N} Q={Q} x={name:14s} K={K: .5g}  M0(x)={M0: .5g}  K/Q^((n-2)/2)={K/conj: .4g}  (K-M0)/Q^((n-2)/2)={(K-M0)/conj: .4g}", flush=True)
