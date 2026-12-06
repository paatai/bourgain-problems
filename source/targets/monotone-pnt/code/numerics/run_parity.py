"""Digit-sum parity (Thue-Morse) bias of the primes vs. sieve-model predictions.

beta_n = sum_{p < 2^n odd prime} (-1)^{|p|} / #{odd p < 2^n}   (|p| = binary digit sum)

Sieve-model prediction: the same average over odd x < 2^n coprime to Q, computed exactly by a digit DP over
(x mod Q, |x| mod 2).  Q = 3 isolates the mod-3 mechanism (x mod 3 = (#ones at even positions) - (#ones at odd
positions) mod 3, so 3 | x correlates with the parity of |x|, with strength (sqrt(3)/2)^n); Q = 3*5*7*11*13 adds
the next primes.  Also records the per-layer local ratios (alternating in the parity of k).

Usage: python3 run_parity.py 12 14 ... 28   -> results/parity.json
"""
import json
import math
import os
import sys

import numpy as np

import mpnt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def sieve_model_bias(n, Q):
    """Exact (sum (-1)^{|x|}) / #{x} over odd x < 2^n with gcd(x, Q) = 1, and the ratio of the two parity classes."""
    cnt = np.zeros((2, Q), dtype=np.float64)
    cnt[1, 1 % Q] = 1.0  # x_0 = 1: residue 1, digit-sum parity 1
    for j in range(1, n):
        s = pow(2, j, Q)
        new = cnt.copy()
        new[0] += np.roll(cnt[1], s)
        new[1] += np.roll(cnt[0], s)
        cnt = new
    good = np.array([math.gcd(r, Q) == 1 for r in range(Q)])
    even, odd = cnt[0, good].sum(), cnt[1, good].sum()
    return (even - odd) / (even + odd)


def run(ns):
    rows = []
    for n in ns:
        LD = mpnt.LambdaData(n)
        P = LD.primes
        par = (np.bitwise_count(P) & 1).astype(np.int64)
        nodd = int(par.sum())
        neven = len(P) - nodd
        lam = LD.L[: LD.n_primes]
        lam_bias = float((lam * (1 - 2 * par)).sum() / lam.sum())
        row = dict(n=n, n_odd_primes=len(P), odd_digit_sum=nodd, even_digit_sum=neven,
                   beta=(neven - nodd) / len(P), beta_lambda=lam_bias,
                   model_Q3=sieve_model_bias(n, 3), model_Q15015=sieve_model_bias(n, 3 * 5 * 7 * 11 * 13),
                   sqrt3_over_2_pow_n=(math.sqrt(3) / 2) ** n)
        pc = np.bitwise_count(P).astype(np.int64)
        H = np.bincount(pc, weights=lam, minlength=n + 1)
        C = np.array([math.comb(n - 1, k - 1) if k >= 1 else 0 for k in range(n + 1)], dtype=np.float64)
        row["layer_local_ratio"] = {int(k): float(H[k] / (2 * C[k])) for k in range(1, n + 1) if C[k] > 0}
        rows.append(row)
        print(f"n={n}: beta={row['beta']:+.5f} (Lambda-weighted {lam_bias:+.5f})  "
              f"model Q=3: {row['model_Q3']:+.5f}  model Q=15015: {row['model_Q15015']:+.5f}  "
              f"(sqrt3/2)^n={row['sqrt3_over_2_pow_n']:.5f}", flush=True)
    with open(os.path.join(OUT, "parity.json"), "w") as fh:
        json.dump(rows, fh, indent=1)


if __name__ == "__main__":
    run([int(a) for a in sys.argv[1:]] or list(range(12, 29, 2)))
