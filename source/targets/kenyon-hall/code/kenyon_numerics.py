#!/usr/bin/env python3
"""Numerics for the Kenyon question (Bourgain, CRAS 350 (2012); MSRI Publ. 61 (2014) p. 19).

Z_{q,A} = { 1 <= b < q : the rational b/q (reduced or not) has all partial quotients <= A }.
Partial quotients are those of the standard expansion b/q = [0; a_1, ..., a_n], a_n >= 2
("strict" convention).  The "semigroup" convention of Bourgain-Kontorovich additionally allows
a_n = A+1 (since [.., A+1] = [.., A, 1]); its size is reported as a check.

For each q and A we compute:
  * |Z_{q,A}| (strict) and |Z^semi_{q,A}|;
  * integer version: r(b) = least k with b a sum of k elements of Z_{q,A} (repetition allowed);
    the least K such that every integer b in [alpha*q, beta*q] has r(b) <= K ("inf" if > kmax);
    the number of b in that window that are not sums of exactly 2 (resp. exactly 3) elements;
  * mod-q version: least k such that every residue mod q is a sum of at most k (resp. exactly k)
    elements of Z_{q,A} ("inf" if > KMOD).
Sumsets are iterated as boolean vectors (S_j = S_{j-1} + Z via FFT, threshold 0.5), so FFT
values never exceed |Z| and rounding is safe.

Usage: python3 kenyon_numerics.py OUT.tsv QMIN QMAX [primes|all] [alpha beta] [kmax] [A-list] [kmod]
  e.g. ... out.tsv 5 5000 primes 1.0 1.5 6 2,3,4,5 300
"""
import sys
import math
import numpy as np
from multiprocessing import Pool

A_LIST = (2, 3, 4, 5)
KMOD = 300
if len(sys.argv) > 8:
    A_LIST = tuple(int(x) for x in sys.argv[8].split(","))
if len(sys.argv) > 9:
    KMOD = int(sys.argv[9])


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for p in range(2, int(n ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = False
    return np.nonzero(s)[0]


def cf_stats(q):
    """For b = 1..q-1 return (max partial quotient, max over all but the last, last partial quotient)."""
    b = np.arange(1, q, dtype=np.int64)
    num = b.copy()
    den = np.full_like(b, q)
    mx = np.zeros_like(b)
    mx_but_last = np.zeros_like(b)
    last = np.zeros_like(b)
    alive = num > 0
    while alive.any():
        idx = np.nonzero(alive)[0]
        n = num[idx]
        d = den[idx]
        a = d // n
        r = d - a * n
        mx_but_last[idx] = np.maximum(mx_but_last[idx], last[idx])
        last[idx] = a
        mx[idx] = np.maximum(mx[idx], a)
        den[idx] = n
        num[idx] = r
        alive[idx] = r > 0
    return mx, mx_but_last, last


def zaremba_sets(q):
    mx, mbl, last = cf_stats(q)
    b = np.arange(1, q)
    strict = {A: b[mx <= A] for A in A_LIST}
    semi = {A: b[(mbl <= A) & (last <= A + 1)] for A in A_LIST}
    return strict, semi


def sumset_presence(Z, k, L):
    """P[j] (j = 1..k): boolean array of length L, P[j][n] = n is a sum of exactly j elements of Z."""
    # Z may contain elements up to q-1 > L; the cyclic convolution must not wrap around.
    n = 1
    while n < L + int(Z.max()) + 1:
        n *= 2
    f = np.zeros(n)
    f[Z] = 1.0
    F = np.fft.rfft(f)
    P = [None, np.zeros(L, dtype=bool)]
    P[1][Z[Z < L]] = True
    for j in range(2, k + 1):
        g = np.zeros(n)
        g[:L] = P[j - 1]
        h = np.fft.irfft(np.fft.rfft(g) * F, n)[:L]
        P.append(h > 0.5)
    return P


def mod_cover(Z, q):
    """Least k with every residue a sum of <= k (resp. exactly k) elements of Z mod q."""
    g = np.zeros(q)
    g[Z % q] = 1.0
    G = np.fft.fft(g)
    S = g > 0.5
    union = S.copy()
    k_atmost = 1 if union.all() else None
    k_exact = 1 if S.all() else None
    j = 1
    while (k_atmost is None or k_exact is None) and j < KMOD:
        j += 1
        h = np.real(np.fft.ifft(np.fft.fft(S.astype(float)) * G))
        S = h > 0.5
        union |= S
        if k_atmost is None and union.all():
            k_atmost = j
        if k_exact is None and S.all():
            k_exact = j
    return ("inf" if k_atmost is None else k_atmost), ("inf" if k_exact is None else k_exact)


def analyse(args):
    q, alpha, beta, kmax = args
    strict, semi = zaremba_sets(q)
    row = [q]
    for A in A_LIST:
        Z = strict[A]
        row.append(len(Z))
        row.append(len(semi[A]))
        if len(Z) == 0:
            row += ["inf", -1, -1, "inf", "inf"]
            continue
        lo, hi = int(math.ceil(alpha * q)), int(math.floor(beta * q))
        L = hi + 1
        P = sumset_presence(Z, kmax, L)
        window = np.arange(lo, hi + 1)
        rb = np.full(len(window), 10 ** 9)
        for j in range(kmax, 0, -1):
            rb[P[j][window]] = j
        K = int(rb.max())
        row.append("inf" if K >= 10 ** 9 else K)
        row.append(int((~P[2][window]).sum()) if kmax >= 2 else -1)
        row.append(int((~P[3][window]).sum()) if kmax >= 3 else -1)
        ka, ke = mod_cover(Z, q)
        row.append(ka)
        row.append(ke)
    return row


def main():
    out = sys.argv[1]
    qmin, qmax = int(sys.argv[2]), int(sys.argv[3])
    which = sys.argv[4] if len(sys.argv) > 4 else "primes"
    alpha = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
    beta = float(sys.argv[6]) if len(sys.argv) > 6 else 1.5
    kmax = int(sys.argv[7]) if len(sys.argv) > 7 else 6
    if which == "primes":
        qs = [int(p) for p in primes_upto(qmax) if p >= qmin]
    else:
        qs = list(range(max(qmin, 2), qmax + 1))
    hdr = ["q"]
    for A in A_LIST:
        hdr += ["Z%d" % A, "Zsemi%d" % A, "Kint%d" % A, "miss2_%d" % A, "miss3_%d" % A,
                "kmodAtMost%d" % A, "kmodExact%d" % A]
    with Pool(8) as pool:
        rows = pool.map(analyse, [(q, alpha, beta, kmax) for q in qs], chunksize=4)
    with open(out, "w") as fh:
        fh.write("# alpha=%g beta=%g kmax=%d which=%s\n" % (alpha, beta, kmax, which))
        fh.write("\t".join(hdr) + "\n")
        for r in rows:
            fh.write("\t".join(str(x) for x in r) + "\n")


if __name__ == "__main__":
    main()
