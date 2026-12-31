"""Example of Corollary 5: the union bound for the random code, for n = exp(L) with L large.

log of the bound for fixed j (all terms divided by n):
 large j >= n^{2/7}:  log C(D,j) 2^j <= min(D log 3, j(1+log(D/j)+log 2)), and the probability 2^n base^{n/2},
                      base = (1+4 rho_j/n)/sqrt j;
 small j <  n^{2/7}:  needs rho_j < n/4, then j log(2D) - n/8.
All quantities are computed through logarithms (n itself is far outside of the range of floating point numbers).
"""
import math


def check(L):
    logn = L
    lD = L + math.log(L / 20)                       # log D
    lR = math.log(L)
    ok = True
    worst_large = -1e99
    # large j
    steps = 4000
    lo, hi = 2 * L / 7, lD
    for i in range(steps + 1):
        lj = lo + (hi - lo) * i / steps
        lam = 1 + (lD - lj)
        # 4 rho_j/n / sqrt j = 4 R r sqrt(j) lam / n
        lt = math.log(4) + lR + L / 3 + lj / 2 + math.log(lam) - L
        lb = max(-lj / 2, lt) + math.log1p(math.exp(-abs(-lj / 2 - lt)))
        text = math.log(2) - L / 7                  # 2 n^{-1/7}
        if lb > text + 1e-12:
            ok = False
        # (number of e) * prob, divided by n : D log 3/n + log 2 + lb/2
        val = (L / 20) * math.log(3) + math.log(2) + lb / 2
        worst_large = max(worst_large, val)
    # small j
    lj = 2 * L / 7
    lam = 1 + lD
    lrho = lR + L / 3 + lj + math.log(lam)
    small_ok = lrho < L - math.log(4)
    # j log(2D) << n/8
    small2 = lj + math.log(math.log(2) + lD) < L - math.log(8) - 1
    return ok, worst_large, small_ok, small2


first = None
for L in [30, 50, 80, 100, 150, 200, 300, 350, 390, 400, 402, 403, 405, 410, 450, 600, 1000, 1e4, 1e6]:
    ok, w, s, s2 = check(L)
    print(f'log n = {L:>9}: base <= 2 n^(-1/7) for all large j: {ok};  max log(bound)/n for large j = {w:10.4f};'
          f'  small j: rho_j < n/4: {s}, count negligible: {s2}')
    if ok and w < 0 and s and s2 and first is None:
        first = L
print('first tested L for which every step of the text holds:', first)
