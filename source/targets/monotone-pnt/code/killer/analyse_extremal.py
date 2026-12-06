"""KILLER check 6 (NUMERICAL): structure of the extremal monotone functions.

For the maximizer f+ (and minimizer f-) of 2^{-n} sum (Lambda - 2) f over up-sets of the odd subcube:
level profile P(f = 1 | x odd, |x| = k), fraction of primes among f at each level, and comparison with
the explicit one-layer families
   A_L = up-closure(primes with |p| = L)          (expected excess ~ +P(|x| = L) ~ +0.8/sqrt(n))
   B_L = {x odd : |x| >= L} minus {primes with |p| = L}   (expected excess ~ -P(|x| = L))
usage: python3 analyse_extremal.py n
"""
import sys
import numpy as np
from common import von_mangoldt, popcount_array, up_closure, is_monotone
from closure_driver import max_closure

SCALE = 1 << 16


def stats(f, lam, N):
    mu = f.mean()
    S = float(np.dot(lam, f)) / N
    return mu, S / (2 * mu), S - 2 * mu


def main(n):
    lam, isp = von_mangoldt(n)
    N = 1 << n
    pc = popcount_array(n)
    x = np.arange(N)
    odd = (x & 1) == 1
    res = {}
    for sign, name in ((1, 'max'), (-1, 'min')):
        w = np.rint(sign * SCALE * (lam[1::2] - 2)).astype(np.int64)
        mask, val, _ = max_closure(w)
        f = np.zeros(N, dtype=bool)
        f[1::2] = mask
        res[name] = f
        mu, r, e = stats(f.astype(float), lam, N)
        print(f"\nf_{name}: mu={mu:.5f} ratio={r:.4f} excess={e:+.5f}")
        print("  level k: P(f=1 | odd,|x|=k)   P(prime | f=1,|x|=k)   P(prime | odd,|x|=k)")
        for k in range(1, n + 1):
            m = odd & (pc == k)
            if m.sum() == 0:
                continue
            pf = f[m].mean()
            pp_f = isp[m & f].mean() if (m & f).sum() else float('nan')
            pp = isp[m].mean()
            if 0.0005 < pf < 0.9995 or (k > 0 and abs(pf - (1 if k > n // 2 else 0)) > 0.0005):
                print(f"   {k:2d}: {pf:8.4f}   {pp_f:8.4f}   {pp:8.4f}")
    print("\none-layer families:")
    best = {}
    for L in range(n // 2 - 3, n // 2 + 5):
        A = up_closure(isp & (pc == L), n) & odd
        B = odd & (pc >= L) & ~(isp & (pc == L))
        assert is_monotone(A.astype(int), n) and is_monotone(B.astype(int), n)
        ma, ra, ea = stats(A.astype(float), lam, N)
        mb, rb, eb = stats(B.astype(float), lam, N)
        ja = (A & res['max']).sum() / max(1, (A | res['max']).sum())
        jb = (B & res['min']).sum() / max(1, (B | res['min']).sum())
        print(f"  L={L:2d}: A_L mu={ma:.4f} ratio={ra:.4f} excess={ea:+.5f} Jaccard(A_L,f_max)={ja:.3f} | "
              f"B_L mu={mb:.4f} ratio={rb:.4f} excess={eb:+.5f} Jaccard(B_L,f_min)={jb:.3f}")
        best[L] = (ea, eb)
    from math import comb
    Lm = max(best, key=lambda L: best[L][0])
    print(f"  P(x odd, |x| = L) at the best L={Lm}: {0.5 * comb(n - 1, Lm - 1) / 2 ** (n - 1):.4f};"
          f"  0.8/sqrt(n) = {0.8 / np.sqrt(n):.4f}")


if __name__ == '__main__':
    main(int(sys.argv[1]))
