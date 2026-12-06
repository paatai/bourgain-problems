"""KILLER check 4 (NUMERICAL): named monotone test functions supported on [x_0 = 1].

For each f prints mu, ratio = <Lambda,f>/(2 mu) (Theorem A predicts -> 1), excess = <Lambda,f> - 2mu,
total influence I, and the shadow pairings against the claimed main terms
   <U Lam, f> ~ (n-1)mu + (1/2) sum_{j>=1} Inf_j f,   <D Lam, f> ~ (n-1)mu - (1/2) sum_{j>=1} Inf_j f.
usage: python3 test_functions.py n [n ...]
"""
import sys
import numpy as np
from common import von_mangoldt, up_shadow, down_shadow, popcount_array, up_closure, influences, \
    is_monotone

rng = np.random.default_rng(99)


def families(n, lam, isp):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    odd = (x & 1) == 1
    pc = popcount_array(n)
    bit = lambda j: ((x >> j) & 1).astype(bool)
    F = {}
    F['1_odd'] = odd
    F['x0*x_{n-1}'] = odd & bit(n - 1)
    for a in (0.25, 0.5, 0.75, 0.9):
        F[f'interval [{a}*2^n,2^n) odd'] = odd & (x >= int(a * N))
    F['x0x1x2 (=7 mod 8)'] = odd & bit(1) & bit(2)
    F['x0(x1 or x2)'] = odd & (bit(1) | bit(2))
    F['x0(x1x2 or x3)'] = odd & ((bit(1) & bit(2)) | bit(3))
    F['x0 x1..x6 (=127 mod 128)'] = odd & np.all([bit(j) for j in range(1, 7)], axis=0)
    F['x0 maj(x1..x9)'] = odd & (sum(bit(j).astype(int) for j in range(1, 10)) >= 5)
    F['x0 x_{n/2}'] = odd & bit(n // 2)
    w = max(2, int(np.log2(n)))
    tribes = np.zeros(N, dtype=bool)
    for start in range(1, n - w + 1, w):
        tribes |= np.all([bit(j) for j in range(start, start + w)], axis=0)
    F[f'x0 tribes(width {w})'] = odd & tribes
    sd = np.sqrt(n) / 2
    for a in (0.0, 1.0, 2.0, 3.0):
        k = int(np.ceil((n + 1) / 2 + a * sd))
        F[f'x0 [|x|>={k}] (n/2+{a:.0f}sd)'] = odd & (pc >= k)
    wts = rng.random(n)
    val = ((x[:, None] >> np.arange(n)) & 1) @ wts
    F['x0 weighted threshold'] = odd & (val >= np.median(val))
    # up-closures of sparse sets of primes
    for k in (3, 4, 5):
        seed = isp & (pc == k)
        F[f'upclosure(primes with |p|={k})'] = up_closure(seed, n) & odd
    L = (n + 1) // 2 + int(sd)
    F[f'upclosure(primes with |p|={L})'] = up_closure(isp & (pc == L), n) & odd
    L2 = (n + 1) // 2 + int(2 * sd)
    F[f'upclosure(primes with |p|={L2})'] = up_closure(isp & (pc == L2), n) & odd
    # primes with many 1s among high digits
    hi = sum(bit(j).astype(int) for j in range(n // 2, n))
    F['upclosure(primes, high half all ones)'] = up_closure(isp & (hi == n - n // 2), n) & odd
    return F


def run(n):
    lam, isp = von_mangoldt(n)
    N = 1 << n
    UL = up_shadow(lam, n)
    DL = down_shadow(lam, n)
    print(f"\n=== n = {n} ===")
    print(f"{'f':44s} {'mu':>9s} {'ratio':>8s} {'excess':>9s} {'I':>6s} | {'<UL,f>-pred':>11s} "
          f"{'<DL,f>-pred':>11s} {'(n-1)mu':>8s}")
    for name, fb in families(n, lam, isp).items():
        f = fb.astype(np.int64)
        assert is_monotone(f, n), name
        mu = f.mean()
        S = float(np.dot(lam, f)) / N
        inf = influences(f, n)
        I1 = inf[1:].sum()
        U = float(np.dot(UL, f)) / N
        D = float(np.dot(DL, f)) / N
        print(f"{name:44s} {mu:9.6f} {S / (2 * mu):8.4f} {S - 2 * mu:+9.5f} {inf.sum():6.3f} | "
              f"{U - ((n - 1) * mu + 0.5 * I1):+11.5f} {D - ((n - 1) * mu - 0.5 * I1):+11.5f} "
              f"{(n - 1) * mu:8.4f}", flush=True)


if __name__ == '__main__':
    for a in sys.argv[1:]:
        run(int(a))
