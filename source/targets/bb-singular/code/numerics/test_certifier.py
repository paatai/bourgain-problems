#!/usr/bin/env python3
"""Self-tests of the exact certifier (run: python3 test_certifier.py).

1. Primitives (det, rank, positive definiteness) against sympy on random rational matrices.
2. Composition identities of every certificate re-checked by full symbolic expansion in sympy
   (independent of the polarized check used in certify.py).
3. Negative tests: mutated certificates and a family violating (N) must be rejected.
"""
import copy
import glob
import json
import os
import random
import sys

import sympy as sp

from exact_la import Q, det, rank, is_positive_definite, mat, eye
from certify import certify, check_identity

HERE = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(2026)
fails = 0


def check(cond, msg):
    global fails
    print(("  ok    " if cond else "  FAIL  ") + msg)
    if not cond:
        fails += 1


def rand_q(lo=-5, hi=5):
    return Q(rng.randint(lo, hi)) / rng.choice([1, 1, 2, 3, 7])


def test_primitives():
    print("[1] primitives vs sympy")
    bad = 0
    for trial in range(300):
        n = rng.randint(1, 7)
        A = [[rand_q() for _ in range(n)] for _ in range(n)]
        if trial % 3 == 0 and n > 1:  # force singular: last row = combination of others
            A[-1] = [sum(rng.randint(-2, 2) * A[i][j] for i in range(n - 1)) for j in range(n)]
        SA = sp.Matrix([[sp.Rational(a.numerator, a.denominator) for a in row] for row in A])
        if det(A) != Q(str(SA.det())):
            bad += 1
        if rank(A) != SA.rank():
            bad += 1
        S = [[sum(A[k][i] * A[k][j] for k in range(n)) - (Q(1) if (i == j and trial % 2) else 0)
              for j in range(n)] for i in range(n)]
        SS = sp.Matrix([[sp.Rational(a.numerator, a.denominator) for a in row] for row in S])
        pd_sympy = all(SS[:k, :k].det() > 0 for k in range(1, n + 1))
        if is_positive_definite(S) != pd_sympy:
            bad += 1
    check(bad == 0, "det / rank / positive-definiteness agree with sympy on 300 random cases (mismatches: %d)" % bad)


def symbolic_identity(N, n):
    xi = sp.symbols("x0:%d" % n)
    eta = sp.symbols("y0:%d" % n)
    tot = 0
    for Ns in N:
        form = sum(sp.Rational(Q(Ns[j][i]).numerator, Q(Ns[j][i]).denominator) * eta[j] * xi[i]
                   for i in range(n) for j in range(n) if Q(Ns[j][i]) != 0)
        tot += form ** 2
    target = sum(x ** 2 for x in xi) * sum(y ** 2 for y in eta)
    return sp.expand(tot - target) == 0


def test_identities():
    print("[2] composition identities by symbolic expansion (sympy)")
    for p in sorted(glob.glob(os.path.join(HERE, "certs", "r_n*.json"))):
        cert = json.load(open(p))
        n = cert["n"]
        N = cert["witness"]["N"]
        check(symbolic_identity(N, n), "%s: sum_s (eta^T N^s xi)^2 == |xi|^2 |eta|^2 symbolically" % os.path.basename(p))


def quiet(cert):
    ok, _ = certify(cert, verbose=False)
    return ok


def test_negative():
    print("[3] negative tests")
    base = json.load(open(os.path.join(HERE, "certs", "r_n10.json")))
    check(quiet(base), "unmodified r_n10 certificate accepted")
    c = copy.deepcopy(base)
    c["M"][3][0][0] = str(Q(c["M"][3][0][0]) + 1)
    check(not quiet(c), "r_n10 with one entry of M^4 changed by +1 rejected")
    c = copy.deepcopy(base)
    c["witness"]["N"][0][0][0] = str(Q(c["witness"]["N"][0][0][0]) + Q("1/3"))
    check(not quiet(c), "r_n10 with the reference family N altered (identity broken) rejected")
    c = copy.deepcopy(base)
    c["M"][5] = c["M"][4]
    check(not quiet(c), "r_n10 with a repeated matrix (dependent family) rejected")
    c = copy.deepcopy(base)
    c["witness"]["W"] = [[str(3 * Q(v)) for v in row] for row in c["witness"]["W"]]
    check(not quiet(c), "r_n10 with W scaled by 3 rejected (perturbation bound fails)")
    c = copy.deepcopy(base)
    c["M"][0][0][0] = 0.5
    try:
        quiet(c)
        check(False, "float entry rejected")
    except TypeError:
        check(True, "float entry rejected (TypeError)")

    # A family violating (N): all M^t kill e_1 (common kernel); try the 'best' witness W.
    n, r = 3, 4
    base3 = json.load(open(os.path.join(HERE, "certs", "r_n03.json")))
    Ms = []
    for t in range(r):
        m = [[Q(rng.randint(-3, 3)) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            m[i][0] = Q(0)
        Ms.append(m)
    c = copy.deepcopy(base3)
    c["M"] = [[[str(v) for v in row] for row in m] for m in Ms]
    c.pop("kernel_vectors")
    ok_any = False
    for trial in range(200):
        c["witness"]["W"] = [[str(Q(rng.randint(-4, 4)) / rng.randint(1, 4)) for _ in range(r)] for _ in range(4)]
        ok_any |= quiet(c)
    check(not ok_any, "family with a common kernel vector (violates (N)) never accepted (200 random W)")

    # Swap-in a quaternion-hyperplane family: singular basis of Im H x Im H does not exist; the
    # skew matrices alone (3 of them) plus a 4th singular non-skew matrix: (N) fails (see NUMERICS.md).
    sk = [[[0, 0, 0], [0, 0, -1], [0, 1, 0]], [[0, 0, 1], [0, 0, 0], [-1, 0, 0]], [[0, -1, 0], [1, 0, 0], [0, 0, 0]]]
    fourth = [[1, 0, 0], [0, 1, 0], [0, 0, 0]]  # singular, symmetric part semidefinite with kernel e_3
    c = copy.deepcopy(base3)
    c["M"] = [[[str(v) for v in row] for row in m] for m in sk + [fourth]]
    c.pop("kernel_vectors")
    ok_any = False
    for trial in range(200):
        c["witness"]["W"] = [[str(Q(rng.randint(-4, 4)) / rng.randint(1, 4)) for _ in range(r)] for _ in range(4)]
        ok_any |= quiet(c)
    check(not ok_any, "span(Skew_3, diag(1,1,0)) (violates (N): e3 e3^T is orthogonal to it) never accepted")


def test_sos_negative():
    print("[4] witness-free Gram-matrix check (sos_check.py) on families violating (N)")
    from sos_check import sos_check
    base3 = json.load(open(os.path.join(HERE, "certs", "r_n03.json")))
    pd, _ = sos_check(base3)
    check(pd, "r_n03 accepted by sos_check")
    n, r = 3, 4
    for trial in range(20):
        Ms = []
        for t in range(r):
            m = [[Q(rng.randint(-3, 3)) for _ in range(n)] for _ in range(n)]
            for i in range(n):
                m[i][0] = Q(0)
            Ms.append(m)
        c = copy.deepcopy(base3)
        c["M"] = [[[str(v) for v in row] for row in m] for m in Ms]
        for pre in ("lsq", "identity"):
            pd, _ = sos_check(c, pre)
            if pd:
                check(False, "common-kernel family accepted (trial %d, %s)" % (trial, pre))
                return
    check(True, "20 random common-kernel families (violating (N)) rejected with lsq and identity preconditioners")
    sk = [[[0, 0, 0], [0, 0, -1], [0, 1, 0]], [[0, 0, 1], [0, 0, 0], [-1, 0, 0]], [[0, -1, 0], [1, 0, 0], [0, 0, 0]]]
    c = copy.deepcopy(base3)
    c["M"] = [[[str(v) for v in row] for row in m] for m in sk + [[[1, 0, 0], [0, 1, 0], [0, 0, 0]]]]
    pd, _ = sos_check(c)
    check(not pd, "span(Skew_3, diag(1,1,0)) rejected")


if __name__ == "__main__":
    test_primitives()
    test_identities()
    test_negative()
    test_sos_negative()
    print("ALL TESTS PASSED" if fails == 0 else "%d TEST(S) FAILED" % fails)
    sys.exit(1 if fails else 0)
