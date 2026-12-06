#!/usr/bin/env python3
"""Exact certifier for upper bounds r(n) <= r (Bourgain-Brezis, JEMS 2007, Open Problem 3).

Input: JSON certificate(s) (see certs/).  A certificate contains rational n x n
matrices M^1..M^r and a witness for (N).  The certifier checks, in exact rational
arithmetic only (fractions.Fraction / Python integers; no floating point):

 (S)   det M^t = 0 for every t                      [fraction-free Bareiss determinant]
 (I)   M^1..M^r are linearly independent             [exact rank of the r x n^2 matrix]
 (N)   for all nonzero xi, eta in R^n: max_t |eta^T M^t xi| > 0.

Method for (N) ("normed reference + perturbation bound").  The witness gives
rational matrices N^1..N^R, rational symmetric n x n matrices A, B (identity if
omitted) and a rational R x r matrix W.  The certifier checks
 (a) the polynomial identity  sum_s (eta^T N^s xi)^2 = (xi^T A xi)(eta^T B eta)
     via its polarized form: for all column indices i <= k,
        sum_s ( N^s[:,i] N^s[:,k]^T + N^s[:,k] N^s[:,i]^T ) = 2 A_ik B ;
 (b) A - aI > 0 and B - bI > 0 for the given rationals a, b > 0 (Sylvester);
 (c) with P^s = sum_t W_st M^t and E^s = P^s - N^s:
        ab I - G > 0  for G = sum_s E^sT E^s  or  G = sum_s E^s E^sT   (Sylvester).
Proof that (a)-(c) imply (N): for unit xi, eta, |B_N(xi,eta)|^2 = (xi^T A xi)(eta^T B eta) >= ab,
while by Cauchy-Schwarz |B_E(xi,eta)|^2 = sum_s (eta^T E^s xi)^2 <= xi^T (sum E^sT E^s) xi < ab
(resp. <= eta^T (sum E^s E^sT) eta < ab).  Hence B_P(xi,eta) = B_N + B_E != 0, and since
B_P(xi,eta) = W B_M(xi,eta), also B_M(xi,eta) != 0.  Here B_X(xi,eta) := (eta^T X^s xi)_s.

Usage: python3 certify.py certs/*.json
"""
import json
import sys
import time

from exact_la import (Q, ZERO, ONE, mat, eye, shape, transpose, sub, matmul, matvec, lin_comb,
                      flatten, rank, det, is_positive_definite, is_symmetric, trace, fmt_dec, scal)


def check_identity(N, A, B, n):
    """Exact check of sum_s (eta^T N^s xi)^2 == (xi^T A xi)(eta^T B eta) (polarized form)."""
    cols = [transpose(Ns) for Ns in N]  # cols[s][i] = column i of N^s
    for i in range(n):
        for k in range(i, n):
            S = [[ZERO] * n for _ in range(n)]
            for cs in cols:
                ci, ck = cs[i], cs[k]
                for p in range(n):
                    cip, ckp = ci[p], ck[p]
                    if cip == 0 and ckp == 0:
                        continue
                    Sp = S[p]
                    for q in range(n):
                        Sp[q] += cip * ck[q] + ckp * ci[q]
            target = 2 * A[i][k]
            for p in range(n):
                for q in range(n):
                    if S[p][q] != target * B[p][q]:
                        return False, (i, k, p, q)
    return True, None


def certify(cert, verbose=True):
    log = []

    def say(s):
        log.append(s)
        if verbose:
            print("   " + s)

    t0 = time.time()
    n, r = int(cert["n"]), int(cert["r"])
    M = [mat(m) for m in cert["M"]]
    ok = True
    if len(M) != r or any(shape(m) != (n, n) for m in M):
        say("FAIL: shape mismatch")
        return False, log

    # (S) singularity
    dets = [det(m) for m in M]
    sing_ok = all(d == 0 for d in dets)
    say("(S) det M^t = 0 for all t=1..%d: %s" % (r, "OK" if sing_ok else "FAIL %s" % dets))
    ok &= sing_ok
    if "kernel_vectors" in cert:
        kv_ok = True
        for m, x in zip(M, cert["kernel_vectors"]):
            x = [Q(v) for v in x]
            if all(v == 0 for v in x) or any(v != 0 for v in matvec(m, x)):
                kv_ok = False
        say("    explicit kernel vectors M^t x_t = 0, x_t != 0: %s" % ("OK" if kv_ok else "FAIL"))
        ok &= kv_ok

    # (I) independence
    rk = rank([flatten(m) for m in M])
    ind_ok = rk == r
    say("(I) rank of {M^t} = %d (need %d): %s" % (rk, r, "OK" if ind_ok else "FAIL"))
    ok &= ind_ok

    # (N)
    w = cert["witness"]
    assert w["type"] == "normed_reference_perturbation"
    N = [mat(m) for m in w["N"]]
    R = len(N)
    if any(shape(m) != (n, n) for m in N):
        say("FAIL: witness shape")
        return False, log
    A = mat(w["A"]) if w.get("A") is not None else eye(n)
    B = mat(w["B"]) if w.get("B") is not None else eye(n)
    if not (is_symmetric(A) and is_symmetric(B)):
        say("FAIL: A or B not symmetric")
        return False, log
    id_ok, where = check_identity(N, A, B, n)
    say("(N.a) identity sum_s (eta^T N^s xi)^2 = (xi^T A xi)(eta^T B eta), R=%d, A=%s, B=%s: %s"
        % (R, "I" if w.get("A") is None else "given", "I" if w.get("B") is None else "given",
           "OK" if id_ok else "FAIL at %s" % (where,)))
    ok &= id_ok
    if w.get("A") is None:
        a = ONE
        a_ok = True
    else:
        a = Q(w["a"])
        a_ok = a > 0 and is_positive_definite(sub(A, scal(a, eye(n))))
    if w.get("B") is None:
        b = ONE
        b_ok = True
    else:
        b = Q(w["b"])
        b_ok = b > 0 and is_positive_definite(sub(B, scal(b, eye(n))))
    say("(N.b) A - aI > 0, B - bI > 0 with a=%s, b=%s: %s" % (a, b, "OK" if (a_ok and b_ok) else "FAIL"))
    ok &= a_ok and b_ok

    W = mat(w["W"])
    if shape(W) != (R, r):
        say("FAIL: W shape %s, expected %s" % (shape(W), (R, r)))
        return False, log
    E = [sub(lin_comb(W[s], M), N[s]) for s in range(R)]
    G1 = [[ZERO] * n for _ in range(n)]
    G2 = [[ZERO] * n for _ in range(n)]
    for Es in E:
        G1 = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(G1, matmul(transpose(Es), Es))]
        G2 = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(G2, matmul(Es, transpose(Es)))]
    ab = a * b
    abI = scal(ab, eye(n))
    pd1 = is_positive_definite(sub(abI, G1))
    pd2 = pd1 or is_positive_definite(sub(abI, G2))
    e_zero = all(v == 0 for Es in E for row in Es for v in row)
    say("(N.c) E = W M - N: %s; tr(sum E^T E) = %s (ab = %s); abI - sum E^T E > 0: %s; abI - sum E E^T > 0: %s"
        % ("exactly zero" if e_zero else "nonzero", fmt_dec(trace(G1)), ab, pd1,
           pd2 if not pd1 else "(not needed)"))
    n_ok = id_ok and a_ok and b_ok and (pd1 or pd2)
    ok &= n_ok
    say("(N) %s" % ("CERTIFIED" if n_ok else "NOT certified"))
    say("time %.2fs" % (time.time() - t0))
    return ok, log


def main(paths):
    allok = True
    results = []
    for p in paths:
        with open(p) as f:
            cert = json.load(f)
        print("== %s : n=%s r=%s  (%s)" % (p, cert["n"], cert["r"], cert.get("name", "")))
        ok, _ = certify(cert)
        print("   VERDICT: %s  =>  %s" % ("VALID" if ok else "INVALID",
                                         "r(%s) <= %s certified" % (cert["n"], cert["r"]) if ok else "no conclusion"))
        results.append((p, cert["n"], cert["r"], ok))
        allok &= ok
    print()
    print("SUMMARY")
    for p, n, r, ok in results:
        print("  n=%-3s r=%-3s %-8s %s" % (n, r, "VALID" if ok else "INVALID", p))
    print("ALL VALID" if allok else "SOME INVALID")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
