"""KILLER check 1 (NUMERICAL; the integer parts are exact for the given n).

(a) Exact integer check of the Walsh identities (S3) for U and D, for integer test functions g:
      2 hatU g(S) = (n - 2|S|) hat g(S) + sum_{j notin S} hat g(S+j) - sum_{j in S} hat g(S-j)
      2 hatD g(S) = (n - 2|S|) hat g(S) - sum_{j notin S} hat g(S+j) + sum_{j in S} hat g(S-j)
    (multiplied through by 2^n, so everything is an integer).
(b) The substitution identity behind S1/S2 and the two comparison inequalities, for monotone f:
      2^n <U Lam, f> = sum_x Lam(x) sum_{j: x_j=0} f(x+2^j) >= sum_x Lam(x)(n-|x|) f(x)
      2^n <D Lam, f> = sum_x Lam(x) sum_{j: x_j=1} f(x-2^j) <= sum_x Lam(x)|x| f(x)
    and that x + 2^j (x_j = 0) / x - 2^j (x_j = 1) computed by integer arithmetic equals the digit flip.
"""
import sys
import numpy as np
from common import (fwht, popcount_array, up_shadow, down_shadow, von_mangoldt, is_monotone,
                    up_closure)

rng = np.random.default_rng(12345)


def check_walsh_identity(g, n):
    N = 1 << n
    S = np.arange(N, dtype=np.int64)
    pc = popcount_array(n)
    Hg = fwht(g.astype(np.int64))
    HU = fwht(up_shadow(g.astype(np.int64), n))
    HD = fwht(down_shadow(g.astype(np.int64), n))
    plus = np.zeros(N, dtype=np.int64)   # sum_{j notin S} Hg(S + j)
    minus = np.zeros(N, dtype=np.int64)  # sum_{j in S} Hg(S - j)
    for j in range(n):
        b = 1 << j
        nb = Hg[S ^ b]
        inS = (S & b) != 0
        plus += np.where(inS, 0, nb)
        minus += np.where(inS, nb, 0)
    rhsU = (n - 2 * pc) * Hg + plus - minus
    rhsD = (n - 2 * pc) * Hg - plus + minus
    return int(np.max(np.abs(2 * HU - rhsU))), int(np.max(np.abs(2 * HD - rhsD)))


def check_flips(n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    bad = 0
    for j in range(n):
        b = 1 << j
        m0 = (x & b) == 0
        bad += int(np.sum((x[m0] + b) != (x[m0] | b)))
        bad += int(np.sum((x[m0] + b) >= N))
        m1 = ~m0
        bad += int(np.sum((x[m1] - b) != (x[m1] ^ b)))
        bad += int(np.sum((x[m1] - b) < 0))
    return bad


def random_monotone_on_odd(n, kind):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    odd = (x & 1) == 1
    pc = popcount_array(n)
    if kind == 'closure':
        seed = (rng.random(N) < 3.0 / N * 2 ** (n / 2)) & odd
        f = up_closure(seed, n)
    elif kind == 'wthresh':
        w = rng.random(n)
        val = ((x[:, None] >> np.arange(n)) & 1) @ w
        f = (val >= np.quantile(val, rng.uniform(0.3, 0.9))) & odd
    elif kind == 'majodd':
        f = (pc >= (n + 1) // 2) & odd
    elif kind == 'lowjunta':
        f = ((x & 7) == 7)
    else:
        raise ValueError(kind)
    return f.astype(np.int64)


def main():
    print("(a) exact integer Walsh identities for U and D (max |lhs - rhs|, should be 0)")
    for n in (8, 12, 16, 18):
        g1 = rng.integers(-5, 6, size=1 << n)
        lam, isp = von_mangoldt(n)
        g2 = isp.astype(np.int64)
        print(f"  n={n}: random ints -> {check_walsh_identity(g1, n)}; prime indicator -> "
              f"{check_walsh_identity(g2, n)}")
    print("(b) digit flips vs integer arithmetic (number of mismatches / out of range, should be 0)")
    for n in (10, 20):
        print(f"  n={n}: {check_flips(n)}")
    print("(c) substitution identity and comparison inequalities on monotone f supported on odd x")
    for n in (14, 18, 20):
        lam, isp = von_mangoldt(n)
        N = 1 << n
        x = np.arange(N, dtype=np.int64)
        pc = popcount_array(n)
        UL = up_shadow(lam, n)
        DL = down_shadow(lam, n)
        for kind in ('closure', 'wthresh', 'majodd', 'lowjunta'):
            f = random_monotone_on_odd(n, kind)
            assert is_monotone(f, n)
            # direct physical-space sums
            upsum = np.zeros(N)
            dnsum = np.zeros(N)
            for j in range(n):
                b = 1 << j
                m0 = (x & b) == 0
                upsum[m0] += f[x[m0] | b]
                dnsum[~m0] += f[x[~m0] ^ b]
            lhsU = float(np.dot(UL, f))
            physU = float(np.dot(lam, upsum))
            lhsD = float(np.dot(DL, f))
            physD = float(np.dot(lam, dnsum))
            cmpU = float(np.dot(lam, (n - pc) * f))
            cmpD = float(np.dot(lam, pc * f))
            print(f"  n={n} {kind:9s} mu={f.mean():.4f}: |<UL,f>-phys|={abs(lhsU-physU):.2e} "
                  f"U-slack={(physU-cmpU)/N:+.4f} (>=0)  |<DL,f>-phys|={abs(lhsD-physD):.2e} "
                  f"D-slack={(cmpD-physD)/N:+.4f} (>=0)")
    sys.stdout.flush()


if __name__ == '__main__':
    main()
