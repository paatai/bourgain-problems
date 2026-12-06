#!/usr/bin/env python3
"""Coverage profile of k-fold sums of Z_{q,A} along b/q, for one modulus q.

For bins of x = b/q of width h, prints the fraction of integers b in the bin that are sums of
exactly k elements of Z_{q,A} (k = 1..kmax), together with the mean number of ordered
2-representations and the Poisson prediction exp(-mean/2) for the fraction of b that are not
2-fold sums.  Also prints the mod-q analogue for k = 2, 3.

Usage: python3 profile.py q A [kmax] [h]
"""
import sys
import numpy as np
from kenyon_numerics import cf_stats


def main():
    q, A = int(sys.argv[1]), int(sys.argv[2])
    kmax = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    h = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05
    mx, _, _ = cf_stats(q)
    Z = np.arange(1, q)[mx <= A]
    L = kmax * q + 1
    n = 1
    while n < 2 * L:
        n *= 2
    f = np.zeros(n)
    f[Z] = 1.0
    F = np.fft.rfft(f)
    r2 = np.rint(np.fft.irfft(F * F, n)[:L])
    P = [None, np.zeros(L, dtype=bool)]
    P[1][Z] = True
    for j in range(2, kmax + 1):
        g = np.zeros(n)
        g[:L] = P[j - 1]
        P.append(np.fft.irfft(np.fft.rfft(g) * F, n)[:L] > 0.5)
    print("q=%d A=%d |Z|=%d  |Z|^2/q=%.2f" % (q, A, len(Z), len(Z) ** 2 / q))
    print(" x-bin          " + "  ".join("k=%d " % k for k in range(1, kmax + 1))
          + "  <=k(all)  mean r2   exp(-r2/2)")
    xs = np.arange(0, kmax + 1e-9, h)
    for a, b in zip(xs[:-1], xs[1:]):
        lo, hi = int(np.ceil(a * q)), int(np.floor(b * q))
        if hi <= lo:
            continue
        seg = slice(lo, min(hi, L - 1))
        fr = [P[k][seg].mean() for k in range(1, kmax + 1)]
        if max(fr) == 0:
            continue
        anyk = np.zeros(seg.stop - seg.start, dtype=bool)
        for k in range(1, kmax + 1):
            anyk |= P[k][seg]
        m2 = r2[seg].mean()
        print(" [%4.2f,%4.2f)  " % (a, b) + "  ".join("%5.3f" % t for t in fr)
              + "   %5.3f   %7.2f   %7.4f" % (anyk.mean(), m2, np.exp(-m2 / 2)))
    g = np.zeros(q)
    g[Z] = 1.0
    G = np.fft.fft(g)
    c2 = np.rint(np.real(np.fft.ifft(G * G)))
    c3 = np.rint(np.real(np.fft.ifft(G * G * G)))
    print("mod q: frac residues not 2-fold sums = %.4f (Poisson exp(-|Z|^2/2q) = %.4f);"
          " not 3-fold = %.5f (Poisson exp(-|Z|^3/6q) = %.5f)" % (
              (c2 < 0.5).mean(), np.exp(-len(Z) ** 2 / (2 * q)), (c3 < 0.5).mean(),
              np.exp(-len(Z) ** 3 / (6 * q))))


if __name__ == "__main__":
    main()
