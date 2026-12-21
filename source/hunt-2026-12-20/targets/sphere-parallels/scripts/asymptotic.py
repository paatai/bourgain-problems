#!/usr/bin/env python3
"""Heuristic/asymptotic margin Phi(rho, c) = lim (lower - upper)/l for the size comparison,
computed with the prime number theorem: sum_p F(p/l) log p ~ l * int F(t) dt.
(Exploration only; the rigorous statement is proved separately.)

Scaled variables: l -> 1, r -> rho, n -> 1-rho, M -> m = (1-rho)/2, k -> kk in [0, m].
For a prime p = t*l with p^2 > 2l:
  v_p(a_k)  = fl((2-2kk)/t) - fl(kk/t) - fl((1-kk)/t) - fl((1-rho-2kk)/t)
  v_p(a_M)  = fl((1+rho)/t) - fl(m/t) - fl((1+rho)/2/t)
  v_p(a_0)  = fl(2/t) - fl(1/t) - fl((1-rho)/t)
  O(X)      = number of odd multiples of p in [1, X l] = fl((X/t + 1)/2)
  v_p(K)    = fl(m/t) + O(2m) + fl((rho+m)/t) - fl(rho/t) + O(2rho+2m) - O(2rho) - 2(O(2rho+4m) - O(2rho))
  -eta_p    = max_{j in [0,2m]} [O(2rho+2j) - O(2rho) - O(2j)]
Phi = m log c + (rho/2) log(c/(c-1)) + int_0^inf (v(a_M) - kappa) dt - m*min(e2,2)*log 2
      - int_0^m [2(v(a_0) - kappa) + v(K) - eta] dt
"""
import sys
from math import floor, log
import numpy as np


def fl(x):
    return floor(x + 1e-12)


def O(X, t):
    return fl((X / t + 1) / 2)


def kappa_min(rho, t):
    m = (1 - rho) / 2
    bps = {0.0, m}
    j = 0
    while True:
        added = False
        for b in ((2 - j*t)/2, j*t, 1 - j*t, (1 - rho - j*t)/2):
            if 0 <= b <= m:
                bps.add(b); added = True
        j += 1
        if j*t > 2.5:
            break
    bps = sorted(bps)
    best = None
    pts = [(bps[i] + bps[i+1]) / 2 for i in range(len(bps) - 1)] or [0.0]
    for kk in pts:
        v = fl((2-2*kk)/t) - fl(kk/t) - fl((1-kk)/t) - fl((1-rho-2*kk)/t)
        if best is None or v < best:
            best = v
    return best


def eta_neg(rho, t):
    m = (1 - rho) / 2
    bps = {0.0, 2*m}
    i = 0
    while True:
        for b in (((2*i-1)*t - 2*rho)/2, (2*i-1)*t/2):
            if 0 <= b <= 2*m:
                bps.add(b)
        i += 1
        if (2*i-1)*t/2 > 2*m + 2*rho + 1:
            break
    bps = sorted(bps)
    pts = [(bps[i] + bps[i+1]) / 2 for i in range(len(bps) - 1)] or [0.0]
    best = 0
    for j in pts:
        v = O(2*rho + 2*j, t) - O(2*rho, t) - O(2*j, t)
        best = max(best, v)
    return best


def Phi(rho, c, nt=4000, tmin=1e-3):
    m = (1 - rho) / 2
    e2 = 0
    cc = c - 1
    while cc % 2 == 0:
        cc //= 2; e2 += 1
    ts = np.linspace(tmin, 2.0, nt)
    dt = ts[1] - ts[0]
    I1 = 0.0; I2 = 0.0
    for t in ts:
        kap = kappa_min(rho, t)
        vaM = fl((1+rho)/t) - fl(m/t) - fl((1+rho)/2/t)
        I1 += (vaM - kap) * dt
        if t <= m:
            va0 = fl(2/t) - fl(1/t) - fl((1-rho)/t)
            vK = fl(m/t) + O(2*m, t) + fl((rho+m)/t) - fl(rho/t) + O(2*rho+2*m, t) - O(2*rho, t) - 2*(O(2*rho+4*m, t) - O(2*rho, t))
            I2 += (2*(va0 - kap) + vK + eta_neg(rho, t)) * dt
    main = m*log(c) + (rho/2)*log(c/(c-1)) - m*min(e2, 2)*log(2)
    return main + I1 - I2, dict(main=main, I1=I1, I2=I2)


if __name__ == '__main__':
    c = int(sys.argv[1])
    rhomax = (1 - 1/c) ** 0.5
    for rho in np.linspace(0.0, rhomax, 21):
        ph, parts = Phi(rho, c, nt=int(sys.argv[2]) if len(sys.argv) > 2 else 2000)
        print(f"c={c} rho={rho:.3f}  Phi={ph:.4f}  main={parts['main']:.4f} I1(aM/kappa)={parts['I1']:.4f} I2(p<=M)={parts['I2']:.4f}", flush=True)
