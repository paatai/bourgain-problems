#!/usr/bin/env python3
"""Second implementation of the exact checks, using sympy's own rational arithmetic and algorithms
(Matrix.det, Matrix.rank, Matrix.LDLdecomposition) instead of exact_la.py.

For each certificate it rechecks: det M^t = 0; rank{M^t} = r; the composition identity of the
reference family (polarized form); abI - sum E^T E > 0 (certify.py, method A); and positive
definiteness of the witness-free Gram matrix TT of sos_check.py (method B) for the same K.
"""
import glob
import json
import os
import sys
import time

import sympy as sp

from exact_la import mat
from bnb_check import lsq_preconditioner, precompute_T
from sos_check import block_matrix

HERE = os.path.dirname(os.path.abspath(__file__))


def S(m):
    return sp.Matrix([[sp.Rational(str(v)) for v in row] for row in m])


def pd_ldl(A):
    if A != A.T:
        return False
    L, D = A.LDLdecomposition(hermitian=False)
    return all(D[i, i] > 0 for i in range(A.shape[0]))


def recheck(path):
    c = json.load(open(path))
    n, r = c["n"], c["r"]
    M = [S(m) for m in c["M"]]
    sing = all(m.det() == 0 for m in M)
    rk = sp.Matrix([list(m) for m in M]).rank()
    N = [S(m) for m in c["witness"]["N"]]
    ident = True
    for i in range(n):
        for k in range(i, n):
            acc = sp.zeros(n, n)
            for Ns in N:
                acc += Ns[:, i] * Ns[:, k].T + Ns[:, k] * Ns[:, i].T
            if acc != (2 if i == k else 0) * sp.eye(n):
                ident = False
    W = S(c["witness"]["W"])
    G = sp.zeros(n, n)
    for s, Ns in enumerate(N):
        P = sp.zeros(n, n)
        for t, Mt in enumerate(M):
            P += W[s, t] * Mt
        E = P - Ns
        G += E.T * E
    bound = pd_ldl(sp.eye(n) - G)
    Mf = [mat(m) for m in c["M"]]
    K = lsq_preconditioner(Mf, n)
    TT = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in row]
                    for row in block_matrix(precompute_T(Mf, K, n), n)])
    gram = pd_ldl(TT)
    ok = sing and rk == r and ident and bound and gram
    return ok, sing, rk, ident, bound, gram


def main():
    paths = sys.argv[1:] or sorted(glob.glob(os.path.join(HERE, "certs", "r_n*.json")))
    allok = True
    for p in paths:
        t0 = time.time()
        ok, sing, rk, ident, bound, gram = recheck(p)
        allok &= ok
        print("%s: dets=0 %s, rank=%d, identity %s, I - sum E^T E > 0 %s, Gram TT > 0 %s  => %s (%.1fs)"
              % (os.path.basename(p), sing, rk, ident, bound, gram, "OK" if ok else "FAIL", time.time() - t0))
        sys.stdout.flush()
    print("SYMPY RECHECK: ALL OK" if allok else "SYMPY RECHECK: FAILURES")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
