#!/usr/bin/env python3
"""Witness-free exact Gram-matrix (sum-of-squares type) proof of (N) for the matrices M of a certificate.

Uses ONLY the matrices M^1..M^r (not the normed reference family N, not W, not the
composition identity).  Exact arithmetic only (Python integers / fractions.Fraction).

For a symmetric r x r matrix K put A(xi) = [M^1 xi | ... | M^r xi] (n x r) and
  F(xi, v) = v^T A(xi) K A(xi)^T v = (xi (x) v)^T TT (xi (x) v),
  TT[(j,p),(k,q)] = T_jk[p][q],  T_jk = (A(e_j) K A(e_k)^T + A(e_k) K A(e_j)^T)/2.
If TT (an n^2 x n^2 rational symmetric matrix) is positive definite, then for all nonzero xi, v:
F(xi, v) > 0, hence A(xi)^T v = (v^T M^1 xi, ..., v^T M^r xi) != 0, which is (N).
K is chosen by exact rational least squares (A(xi) K A(xi)^T ~ |xi|^2 I), rounded to a dyadic
grid; any K is admissible, so the rounding cannot invalidate the argument.
Positive definiteness of TT: Sylvester's criterion (all leading principal minors > 0) computed
by fraction-free Bareiss elimination on the integer matrix D*TT.  We also report the largest
mu in {1/2, 1/4, ..., 2^-12} with TT - mu*I > 0 (exact), i.e. F >= mu |xi|^2 |v|^2.

Usage: python3 sos_check.py [--precond lsq|witness|identity] certs/r_n*.json
"""
import json
import math
import sys
import time
from fractions import Fraction

from exact_la import Q, ZERO, ONE, mat, leading_minors_int, fmt_dec
from bnb_check import lsq_preconditioner, precompute_T


def block_matrix(T, n):
    return [[T[j][k][p][q] for k in range(n) for q in range(n)] for j in range(n) for p in range(n)]


def is_pd_shift(TT, mu):
    N = len(TT)
    D = 1
    for row in TT:
        for v in row:
            D = D * v.denominator // math.gcd(D, v.denominator)
    D = D * mu.denominator // math.gcd(D, mu.denominator)
    Ti = [[int((TT[i][j] - (mu if i == j else 0)) * D) for j in range(N)] for i in range(N)]
    mins = leading_minors_int(Ti)
    return len(mins) == N and all(m > 0 for m in mins)


def sos_check(cert, precond="lsq"):
    n = int(cert["n"])
    M = [mat(m) for m in cert["M"]]
    r = len(M)
    if precond == "lsq":
        K = lsq_preconditioner(M, n)
    elif precond == "witness":
        W = mat(cert["witness"]["W"])
        K = [[sum((W[s][a] * W[s][b] for s in range(len(W))), ZERO) for b in range(r)] for a in range(r)]
    else:
        K = [[ONE if a == b else ZERO for b in range(r)] for a in range(r)]
    T = precompute_T(M, K, n)
    TT = block_matrix(T, n)
    N2 = len(TT)
    if any(TT[i][j] != TT[j][i] for i in range(N2) for j in range(i + 1, N2)):
        raise AssertionError("Gram matrix not symmetric")
    pd = is_pd_shift(TT, Fraction(0))
    mu = None
    if pd:
        for k in range(1, 13):
            if is_pd_shift(TT, Fraction(1, 1 << k)):
                mu = Fraction(1, 1 << k)
                break
    return pd, mu


def main(argv):
    precond = "lsq"
    if argv and argv[0] == "--precond":
        precond = argv[1]
        argv = argv[2:]
    allok = True
    for p in argv:
        cert = json.load(open(p))
        t0 = time.time()
        pd, mu = sos_check(cert, precond)
        allok &= pd
        print("%s: n=%s r=%s precond=%s  Gram matrix TT (%dx%d) positive definite: %s; TT - mu I > 0 for mu = %s"
              "  =>  %s  (%.1fs)"
              % (p, cert["n"], cert["r"], precond, cert["n"] ** 2, cert["n"] ** 2, pd,
                 mu if mu is not None else "-", "(N) CERTIFIED (witness-free)" if pd else "not certified",
                 time.time() - t0))
        sys.stdout.flush()
    print("ALL (N) CERTIFIED BY GRAM MATRIX" if allok else "SOME NOT CERTIFIED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
