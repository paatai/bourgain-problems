#!/usr/bin/env python3
"""
bb-singular, ALT constructor: stress test of ALT.md Lemmas 7-8 away from octonionic structure.

Input spaces: V = R I + H with H a random integer subspace of Skew_n, dim H = k-1, for
(n, k) = (5, 8) and (9, 16).  Such V is never spanned (every element a I + S with a != 0 has
xi^T X xi = a |xi|^2), and for generic H it has (N) (checked numerically below).

Exact: the construction (imported from alt_perturb_certify.py), the (S) certificate and the
Lemma-5 data.  NUMERICAL only: (N) for the input and output spaces, via
    m(V)^2 = min_{|xi|=1} lambda_min( sum_s (M_s xi)(M_s xi)^T )
for a Frobenius-orthonormalized basis, by multistart local minimization.
"""
import importlib.util
import os
import random
import numpy as np
from scipy.optimize import minimize
from sympy import Matrix, Rational, eye, zeros

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('alt', os.path.join(here, 'alt_perturb_certify.py'))
alt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(alt)

random.seed(7)
rng = np.random.default_rng(7)


def to_np(mats):
    return np.array([[[float(x) for x in M.row(i)] for i in range(M.shape[0])] for M in mats])


def orthonormalize(A):
    k, n, _ = A.shape
    F = A.reshape(k, n * n).T
    Q, _ = np.linalg.qr(F)
    return Q.T.reshape(k, n, n)


def m_N(mats, starts=300):
    A = orthonormalize(to_np(mats))
    n = A.shape[1]

    def f(x):
        x = x / np.linalg.norm(x)
        C = np.einsum('sij,j->si', A, x)
        return np.linalg.eigvalsh(C.T @ C)[0]

    best = np.inf
    for _ in range(starts):
        x0 = rng.standard_normal(n)
        r = minimize(f, x0, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-14, 'maxiter': 4000})
        best = min(best, r.fun)
    return np.sqrt(max(best, 0.0))


def random_skew_space(n, d):
    while True:
        mats = []
        for _ in range(d):
            S = zeros(n, n)
            for i in range(n):
                for j in range(i + 1, n):
                    v = random.randint(-3, 3)
                    S[i, j] = v
                    S[j, i] = -v
            mats.append(S)
        if alt.span_rank(mats) == d:
            return mats


def run(n, k, tau, eps, trials):
    for t in range(trials):
        basis0 = [eye(n)] + random_skew_space(n, k - 1)
        print('=' * 78)
        print('random V = R I + H, n=%d k=%d, trial %d' % (n, k, t))
        sym_ok = all(B + B.T == zeros(n, n) for B in basis0[1:])
        print('  V0 not spanned (sym-part certificate):', sym_ok)
        m0 = m_N(basis0)
        print('  NUMERICAL m(V0) =', '%.3e' % m0)
        V1, M, info = alt.rank_raise(basis0, n, tau)
        print('  Lemma 7:', 'not needed' if info is None else 'USED (rank %d, slot %d)' % info)
        V2, Y, how = alt.repair(V1, M, n, eps)
        print('  Lemma 8:', how)
        print('  dim V2 = k:', alt.span_rank(V2) == k)
        print('  Lemma-5 data exact:', alt.certify_P1(V2, M, Y, n))
        ok, found, _ = alt.certify_S(V2, n)
        print('  (S) exact certificate:', ok, '(%d of %d)' % (len(found), k))
        m2 = m_N(V2)
        print('  NUMERICAL m(V2) =', '%.3e' % m2)


if __name__ == '__main__':
    run(5, 8, Rational(1, 100), Rational(1, 100), trials=3)
    run(9, 16, Rational(1, 100), Rational(1, 100), trials=2)
