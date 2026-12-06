#!/usr/bin/env python3
"""Trend of the exceptional set for k-fold sums of Z_{q,A} as q grows (q prime).

For each prime q in a log-spaced sample, each A and k:
  W_{A,k} = middle half of the Archimedean range (k m_A, k M_A) of k-fold sums (in units of q);
  miss_int = fraction of integers b in q*W_{A,k} that are NOT sums of exactly k elements of Z_{q,A};
  miss_mod = fraction of residues mod q that are NOT sums of exactly k elements of Z_{q,A} mod q;
  pois_mod = exp(-|Z|^k / (k! q)), the Poisson prediction for miss_mod.

Usage: python3 trend.py OUT.tsv QMIN QMAX PER_OCTAVE A-list k-list
  e.g. python3 trend.py trend.tsv 1000 200000 12 3,4,5 2,3,4
"""
import sys
import math
import numpy as np
from multiprocessing import Pool
from kenyon_numerics import cf_stats, primes_upto


def periodic_cf(a, b, depth=60):
    x = 0.0
    for t in reversed([a, b] * depth):
        x = 1.0 / (t + x)
    return x


def work(args):
    q, alist, klist = args
    mx, _, _ = cf_stats(q)
    out = []
    for A in alist:
        Z = np.arange(1, q)[mx <= A]
        mA, MA = periodic_cf(A, 1), periodic_cf(1, A)
        kmax = max(klist)
        L = int(kmax * MA * q) + 2
        n = 1
        while n < 2 * L:
            n *= 2
        f = np.zeros(n)
        f[Z] = 1.0
        F = np.fft.rfft(f)
        P = {1: np.zeros(L, dtype=bool)}
        P[1][Z] = True
        for j in range(2, kmax + 1):
            g = np.zeros(n)
            g[:L] = P[j - 1]
            P[j] = np.fft.irfft(np.fft.rfft(g) * F, n)[:L] > 0.5
        gq = np.zeros(q)
        gq[Z] = 1.0
        G = np.fft.fft(gq)
        S = gq > 0.5
        Smod = {1: S}
        for j in range(2, kmax + 1):
            S = np.real(np.fft.ifft(np.fft.fft(S.astype(float)) * G)) > 0.5
            Smod[j] = S
        for k in klist:
            c, hl = k * (mA + MA) / 2, k * (MA - mA) / 4
            lo, hi = int(math.ceil((c - hl) * q)), int(math.floor((c + hl) * q))
            miss_int = 1.0 - P[k][lo:hi + 1].mean()
            miss_mod = 1.0 - Smod[k].mean()
            pois = math.exp(-len(Z) ** k / (math.factorial(k) * q)) if len(Z) else 1.0
            out.append((q, A, k, len(Z), round(c - hl, 4), round(c + hl, 4), miss_int,
                        int(round(miss_int * (hi - lo + 1))), miss_mod, pois))
    return out


def main():
    outfn = sys.argv[1]
    qmin, qmax, per = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    alist = [int(x) for x in sys.argv[5].split(",")]
    klist = [int(x) for x in sys.argv[6].split(",")]
    ps = primes_upto(qmax)
    ps = ps[ps >= qmin]
    rng = np.random.default_rng(1)
    sample = []
    lo = qmin
    while lo < qmax:
        hi = min(2 * lo, qmax)
        cand = ps[(ps >= lo) & (ps < hi)]
        if len(cand):
            sample += list(rng.choice(cand, size=min(per, len(cand)), replace=False))
        lo = hi
    sample = sorted(int(x) for x in sample)
    with Pool(8) as pool:
        res = pool.map(work, [(q, alist, klist) for q in sample], chunksize=1)
    with open(outfn, "w") as fh:
        fh.write("q\tA\tk\tZ\tWlo\tWhi\tmiss_int\tnmiss_int\tmiss_mod\tpois_mod\n")
        for block in res:
            for r in block:
                fh.write("\t".join(str(x) for x in r) + "\n")


if __name__ == "__main__":
    main()
