#!/usr/bin/env python3
"""AUDITOR1, bdfkk-c0: exhaustive checks over ALL nonempty A in F_p and ALL nonempty B in F_p^*, small primes.

Independent of the constructor's code.  E(A, bA) is computed from the difference function
D(d) = #{(a, a') in A^2 : a - a' = d} as E(A, bA) = sum_d D(d) D(d b^{-1})   (a1 - a3 = b (a4 - a2)),
vectorised over all subsets A at once.  For fixed A and k, max_{|B| = k} sum_{b in B} E(A, bA) is the sum S_k of
the k largest E_b, so checking S_k for every k covers every B.

Exact integer checks, for every nonempty A and every k = 1..p-1:
  (BKT) sum_{b != 0} E_b = N^4 - 2N^3 + pN^2;
  (T1)  S_k <= 167 N^3 k^(1/2) + 8 N^3 + 2 N^2 k + 2 N^4 k / p             (constructor's Theorem 1);
  (C1)  S_k <= 179 min(N, k, p/N)^(-1/2) N^3 k                             (constructor's Corollary 1, all k);
  (DIAG) S_k >= N^2 k and S_k >= N^4 k / p                                  (lower bounds quoted in Remark 3.7(a)).
Proof internals, for p <= 13, every A and every k, with B = the top-k dilates and L_B = {l_{b,c}: b in B}:
  (LAYER) sum_{l in L_B} i(l)^2 == S_k and sum_j (2j-1) n_j == S_k;
  (LOW)   sum_{j < T} (2j-1) n_j <= (T-1) k N^2,  T = ceil(2(1 + N^2/p));
  (HIGH)  for j >= T: n_j <= K N^2 / j and n_j <= 1728 N^4/j^3 + 4 N^2/j  (Lemma 2 with m = N^2).
IT on Cartesian products, for p <= 13 and every A: for every n, the n richest of all p^2 + p lines satisfy
  I <= 3 (mn)^(2/3) + m + n + mn/p, m = N^2  (this covers every family of n distinct lines).
Display only: the largest ratio S_k / RHS(T1) and S_k / (N^3 k^(1/2) + N^2 k + N^4 k/p) over everything.
Run: python3 aud1_exhaustive_small_p.py   (deterministic; needs numpy).
"""
import math
import sys

import numpy as np

PRIMES = [2, 3, 5, 7, 11, 13, 17]
INTERNALS_MAX_P = 13


def subsets_matrix(p):
    """rows = indicator vectors of all nonempty subsets of F_p (bit i of the row index <-> element i)."""
    idx = np.arange(1, 2 ** p, dtype=np.int64)
    return ((idx[:, None] >> np.arange(p)[None, :]) & 1).astype(np.int64)


def diff_functions(X, p):
    """D[s, d] = #{(a, a') in A_s^2 : a - a' = d mod p}."""
    D = np.zeros((X.shape[0], p), dtype=np.int64)
    for d in range(p):
        D[:, d] = (X * np.roll(X, -d, axis=1)).sum(axis=1)
    # np.roll(X, -d)[:, a] = X[:, a + d], so column d counts pairs (a + d, a): difference d.
    return D


def energies(D, p):
    """E[s, b-1] = E(A_s, b A_s) for b = 1..p-1."""
    E = np.zeros((D.shape[0], p - 1), dtype=np.int64)
    for b in range(1, p):
        binv = pow(b, -1, p)
        perm = [(d * binv) % p for d in range(p)]
        E[:, b - 1] = (D * D[:, perm]).sum(axis=1)
    return E


def check_T1(S, N, k, p):
    lhs = p * S - 8 * p * N ** 3 - 2 * p * N ** 2 * k - 2 * N ** 4 * k
    return lhs <= 0 or lhs * lhs <= 167 ** 2 * p * p * N ** 6 * k


def check_C1(S, N, k, p):
    return S * S * min(N * N, k * N, p) <= 179 ** 2 * N ** 7 * k * k


def line_counts_all(A, p):
    """i(l) for the p^2 + p lines of F_p^2: x + b y = c (b, c in F_p) and y = c, for P = A x A."""
    Aset = set(A)
    out = {}
    for b in range(p):
        for c in range(p):
            out[("x+by", b, c)] = sum(1 for y in A if (c - b * y) % p in Aset)
    for c in range(p):
        out[("y", c)] = len(A) if c in Aset else 0
    return out


def it_ok(I, m, n, p):
    lhs = p * I - p * m - p * n - m * n
    return lhs <= 0 or lhs ** 3 <= 27 * p ** 3 * (m * n) ** 2


def internals(A, p, Es_sorted_b, counts, Crow):
    """proof-internal checks of Theorem 1 for B = top-k dilates, every k."""
    N = len(A)
    T = -((-2 * (p + N * N)) // p)  # ceil(2(1 + N^2/p)), exact
    ok = T >= 3
    for k in range(1, p):
        B = Es_sorted_b[:k]
        ivals = [counts[("x+by", b, c)] for b in B for c in range(p)]
        S = sum(v * v for v in ivals)
        ok &= S == int(Crow[k - 1])
        ok &= sum(ivals) == k * N * N and max(ivals) <= N
        n = [0] * (N + 2)
        for v in ivals:
            for j in range(1, v + 1):
                n[j] += 1
        layer = sum((2 * j - 1) * n[j] for j in range(1, N + 1))
        ok &= layer == S
        low = sum((2 * j - 1) * n[j] for j in range(1, min(T - 1, N) + 1))
        ok &= low <= (T - 1) * k * N * N
        for j in range(T, N + 1):
            ok &= n[j] * j <= k * N * N
            ok &= n[j] * j ** 3 <= 1728 * N ** 4 + 4 * N * N * j * j
    return ok


def main():
    all_ok = True
    worst_T1 = (0.0, None)
    worst_shape = (0.0, None)
    print("p | #A | BKT | T1 | C1 | DIAG | internals | IT(AxA, all n) | max S_k/RHS(T1) | max S_k/(N^3k^.5+N^2k+N^4k/p)")
    for p in PRIMES:
        X = subsets_matrix(p)
        Ns = X.sum(axis=1)
        D = diff_functions(X, p)
        E = energies(D, p)
        ok_bkt = bool(np.all(E.sum(axis=1) == Ns ** 4 - 2 * Ns ** 3 + p * Ns ** 2))
        order = np.argsort(-E, axis=1, kind="stable")
        Es = np.take_along_axis(E, order, axis=1)
        C = np.cumsum(Es, axis=1)
        ok_t1 = ok_c1 = ok_diag = True
        for s in range(X.shape[0]):
            N = int(Ns[s])
            for k in range(1, p):
                S = int(C[s, k - 1])
                ok_t1 &= check_T1(S, N, k, p)
                ok_c1 &= check_C1(S, N, k, p)
                ok_diag &= S >= N * N * k and S * p >= N ** 4 * k
                r1 = S / (167 * N ** 3 * k ** 0.5 + 8 * N ** 3 + 2 * N * N * k + 2 * N ** 4 * k / p)
                r2 = S / (N ** 3 * k ** 0.5 + N * N * k + N ** 4 * k / p)
                if r1 > worst_T1[0]:
                    worst_T1 = (r1, (p, N, k))
                if r2 > worst_shape[0]:
                    worst_shape = (r2, (p, N, k))
        ok_int = ok_it = True
        if p <= INTERNALS_MAX_P:
            for s in range(X.shape[0]):
                A = [i for i in range(p) if X[s, i]]
                counts = line_counts_all(A, p)
                bs = [int(b) + 1 for b in order[s]]
                ok_int &= internals(A, p, bs, counts, C[s])
                m = len(A) ** 2
                vals = sorted(counts.values(), reverse=True)
                I = 0
                for n_, v in enumerate(vals, start=1):
                    I += v
                    ok_it &= it_ok(I, m, n_, p)
        int_s = str(ok_int) if p <= INTERNALS_MAX_P else "skipped"
        it_s = str(ok_it) if p <= INTERNALS_MAX_P else "skipped"
        all_ok &= ok_bkt and ok_t1 and ok_c1 and ok_diag and ok_int and ok_it
        print(f"{p} | {X.shape[0]} | {ok_bkt} | {ok_t1} | {ok_c1} | {ok_diag} | {int_s} | {it_s} | "
              f"{worst_T1[0]:.4f} at (p,N,k)={worst_T1[1]} | {worst_shape[0]:.4f} at {worst_shape[1]}")
        sys.stdout.flush()
    print("ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
