#!/usr/bin/env python3
"""Exact (LP) best reverse constant K(phi) for tiny systems, over ALL normed spaces.

By the Levy / Pisier domination criterion (Pisier, arXiv:1704.02969, Def. 7 and display (11)):
    K(phi) := sup_{X, x} E||sum r_j x_j|| / E||sum phi_j x_j||
            = min { ||u||_{L1(mu) -> L1(cube)} : u(phi_j) = r_j for all j }.
On finite spaces u is a kernel k(eps, w) and ||u|| = max_w sum_eps nu(eps) |k(eps, w)|.  LP:
    minimize t  s.t.  sum_eps nu(eps) |k(eps,w)| <= t  (all w),   sum_w mu(w) k(eps,w) phi_j(w) = eps_j  (all eps, j).
Only the joint law of (phi_j) matters, so Omega is replaced by the distinct value vectors with weights.
LP duality gives K(phi) = sup over families (z_eps)_{eps in cube} of E max|<z,r>| / E max|<z,phi>|,
i.e. X = l_inf^{2^n} always suffices.  Floating point (HiGHS); tag NUMERICAL.
"""
import itertools
import sys
from fractions import Fraction

import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog

from pisier_pm1_copies import build_block
from walk_exact import threshold


def reverse_constant(values, weights):
    """values: (npts, n) array of phi-values; weights: probabilities (sum 1)."""
    values = np.asarray(values, dtype=float)
    npts, n = values.shape
    cube = np.array(list(itertools.product([1.0, -1.0], repeat=n)))
    nc = len(cube)
    nu = 1.0 / nc
    nv = 2 * nc * npts + 1  # kplus, kminus (index c*npts + w), t
    # equalities: rows (c, j)
    rows, cols, data = [], [], []
    for c in range(nc):
        for j in range(n):
            r = c * n + j
            coef = weights * values[:, j]
            base = c * npts
            rows.extend([r] * npts)
            cols.extend(range(base, base + npts))
            data.extend(coef)
            rows.extend([r] * npts)
            cols.extend(range(nc * npts + base, nc * npts + base + npts))
            data.extend(-coef)
    A_eq = sp.csr_matrix((data, (rows, cols)), shape=(nc * n, nv))
    b_eq = cube.reshape(-1)
    # inequalities: rows w
    rows, cols, data = [], [], []
    for w in range(npts):
        idx = np.arange(nc) * npts + w
        rows.extend([w] * (2 * nc + 1))
        cols.extend(list(idx) + list(nc * npts + idx) + [nv - 1])
        data.extend([nu] * (2 * nc) + [-1.0])
    A_ub = sp.csr_matrix((data, (rows, cols)), shape=(npts, nv))
    b_ub = np.zeros(npts)
    cvec = np.zeros(nv)
    cvec[-1] = 1.0
    res = linprog(cvec, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * nv, method="highs")
    assert res.status == 0, res.message
    return res.fun


def law_from_points(P):
    U, cnt = np.unique(P, axis=0, return_counts=True)
    return U, cnt / cnt.sum()


def copies(U, w, m):
    """Joint law of m independent copies (block-diagonal concatenation)."""
    vals, wts = [np.zeros((1, 0))], [np.ones(1)]
    V, W = np.zeros((1, 0)), np.ones(1)
    for _ in range(m):
        V = np.array([np.concatenate([a, b]) for a in V for b in U])
        W = np.array([x * y for x in W for y in w])
    return V, W


def stopped_walk_points(L, a):
    """Normalized stopped walk phi_k = eps_k 1{|S_{k-1}|<=a} / sqrt(p_k) on {+-1}^L."""
    N = 1 << L
    idx = np.arange(N)
    eps = ((idx[:, None] >> np.arange(L)[None, :]) & 1) * 2 - 1
    S = np.zeros(N)
    F = np.zeros((N, L))
    for k in range(L):
        act = np.abs(S) <= a
        F[:, k] = eps[:, k] * act
        S += F[:, k]
    p = (F ** 2).mean(axis=0)
    return F / np.sqrt(p)


def main():
    print("Rademacher n=4:", round(reverse_constant(*law_from_points(
        np.array(list(itertools.product([1, -1], repeat=4))))), 6))
    Phi, S, *_ = build_block(2, threshold(2))
    U, w = law_from_points(Phi)
    print("pm1 block L=2 (4 functions, Sidon const 2): K =", round(reverse_constant(U, w), 6))
    V, W = copies(U, w, 2)
    print("  2 copies (8 functions):                    K =", round(reverse_constant(V, W), 6))
    for L in [4, 5, 6]:
        P = stopped_walk_points(L, 1)
        U, w = law_from_points(P)
        print("stopped walk a=1, L=%d (single block):       K = %.6f" % (L, reverse_constant(U, w)))
    U, w = law_from_points(stopped_walk_points(3, 1))
    print("stopped walk a=1, L=3:                       K = %.6f" % reverse_constant(U, w))
    V, W = copies(U, w, 2)
    print("  2 copies (6 functions):                    K = %.6f" % reverse_constant(V, W))


if __name__ == "__main__":
    main()
