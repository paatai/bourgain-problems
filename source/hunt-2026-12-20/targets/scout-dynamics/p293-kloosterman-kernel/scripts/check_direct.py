#!/usr/bin/env python3
"""Sanity check of the Fourier-side formula used in kq0.py against direct numerical integration
of K^Q(0) = int_0^1 G(t,0)^n e(-lambda t) eta_Q(t) dt (all moduli), for small N."""
import numpy as np, math, sys
sys.path.insert(0, '.')
from kq0 import gamma, eta, INT_ETA, run, phi_upto

def direct(N, n, lam, Q):
    ks = np.arange(-2 * N, 2 * N + 1); w = gamma(ks / N)
    ph = phi_upto(2 * Q + 2); NQ = int(ph[Q:2 * Q + 1].sum())
    cQ = 10 * Q * Q * INT_ETA / NQ
    u = np.linspace(-1, 1, 2001); du = u[1] - u[0]; eu = eta(u)
    tot = 0.0 + 0.0j
    for q in range(Q, 2 * Q + 1):
        for a in range(1, q + 1):
            if math.gcd(a, q) != 1:
                continue
            t = a / q + u / (10.0 * Q * Q)
            G = (w[None, :] * np.exp(2j * np.pi * np.outer(t, ks * ks))).sum(1)
            tot += cQ * (eu * G ** n * np.exp(-2j * np.pi * lam * t)).sum() * du / (10.0 * Q * Q)
    return tot

for (L, n, Q) in [(9, 5, 10), (9, 5, 20), (11, 9, 12)]:
    lam = L * L; N = L + 1
    d = direct(N, n, lam, Q)
    f = run(N, n, lam, [Q], prime=False, main=False)[0]['K_all']
    print(f"N={N} n={n} Q={Q}: direct={d.real:.10g}{d.imag:+.3g}i   fourier-side={f:.10g}")
