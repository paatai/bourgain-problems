#!/usr/bin/env python3
"""Hausdorff dimension delta_A of E_A = {x in (0,1): all partial quotients <= A}.

delta_A is the root s of spectral radius(L_s) = 1, where
    (L_s f)(x) = sum_{a=1}^{A} (a+x)^{-2s} f(1/(a+x))   on [0,1].
L_s is discretised by collocation at N Chebyshev points (barycentric interpolation), which
converges exponentially fast for this analytic operator.  Also prints the threshold
k_A = 1/(2 delta_A - 1) (number of summands at which |Z_{q,A}|^k ~ q^{k(2 delta_A - 1)} reaches q)
and the extreme points m_A = [0; A,1,A,1,...], M_A = [0; 1,A,1,A,...] of E_A.

Usage: python3 hausdorff_dim.py [A_max] [N]
"""
import sys
import numpy as np


def cheb_nodes(N):
    j = np.arange(N)
    x = np.cos((2 * j + 1) * np.pi / (2 * N))
    w = (-1) ** j * np.sin((2 * j + 1) * np.pi / (2 * N))
    return (x + 1) / 2, w


def interp_matrix(nodes, w, y):
    D = y[:, None] - nodes[None, :]
    exact = np.isclose(D, 0.0, atol=1e-15)
    D[exact] = 1.0
    M = w[None, :] / D
    M /= M.sum(axis=1, keepdims=True)
    rows = exact.any(axis=1)
    M[rows] = exact[rows].astype(float)
    return M


def radius(A, s, nodes, w):
    N = len(nodes)
    L = np.zeros((N, N))
    for a in range(1, A + 1):
        y = 1.0 / (a + nodes)
        L += ((a + nodes) ** (-2 * s))[:, None] * interp_matrix(nodes, w, y)
    return max(abs(np.linalg.eigvals(L)))


def delta(A, N=40):
    nodes, w = cheb_nodes(N)
    lo, hi = 0.0 + 1e-9, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if radius(A, mid, nodes, w) > 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def periodic_cf(a, b, depth=60):
    x = 0.0
    seq = [a, b] * depth
    for t in reversed(seq):
        x = 1.0 / (t + x)
    return x


if __name__ == "__main__":
    Amax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    print("A  delta_A(N=%d)       delta_A(N=%d)       2d-1      1/(2d-1)   m_A       M_A" % (N, N + 20))
    for A in range(2, Amax + 1):
        d1 = delta(A, N)
        d2 = delta(A, N + 20)
        mA = periodic_cf(A, 1)
        MA = periodic_cf(1, A)
        print("%-2d %.15f  %.15f  %.6f  %8.4f  %.6f  %.6f" % (A, d1, d2, 2 * d2 - 1, 1 / (2 * d2 - 1), mA, MA))
