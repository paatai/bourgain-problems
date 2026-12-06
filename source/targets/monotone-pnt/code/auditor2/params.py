#!/usr/bin/env python3
"""
AUDITOR2 (monotone-pnt): parameter arithmetic of BLIND1 section 3, in log space (n = e^L, natural log).

n0 = ceil(n^{4/7} L^{-2}) - 1,  delta = 3L/n0,  m = n-1.  For each requirement used in section 3, report the
smallest L on a grid from which it holds up to L = 1200 (n up to e^1200).  Also report the asymptotic constant
in |sum Lambda f - 2^{n+1} mu| <= C 2^n n^{-1/14} L^3 and the range where the Theorem beats the trivial bound.
Requirements:
  R1  n0 >= n^{4/7} L^{-2} / 2
  R2  delta < 1
  R3  delta^2 m <= 1             (needed for (1+delta^2)^m - 1 <= 2 delta^2 m)
  R4  2 e^{-n^{3/7}} + 2 n^{-2} <= 3 n^{-2}
  R5  (1/2)(2.1) delta sqrt(2m) + (sqrt 3/2)/n <= 10 n^{-1/14} L^3     (BLIND1's displayed inequality)
  R6  6 n^{-1/14} L^3 < 1          (bound better than trivial)
  R7  n^{-1/14} L^3 <= n^{-1/28} L (BLIND1 rate beats Bourgain's v1 rate)
"""
import mpmath as mp

mp.mp.dps = 60


def quantities(L):
    L = mp.mpf(L)
    n = mp.e ** L
    x = mp.e ** (4 * L / 7) / L ** 2
    n0 = mp.ceil(x) - 1
    if n0 < 1:
        return None
    m = n - 1
    d = 3 * L / n0
    return n, L, x, n0, m, d


def reqs(L):
    q = quantities(L)
    if q is None:
        return None
    n, L, x, n0, m, d = q
    r = {}
    r["R1"] = n0 >= x / 2
    r["R2"] = d < 1
    r["R3"] = d * d * m <= 1
    r["R4"] = 2 * mp.e ** (-(n ** (mp.mpf(3) / 7))) + 2 / n ** 2 <= 3 / n ** 2
    lhs5 = mp.mpf("0.5") * mp.mpf("2.1") * d * mp.sqrt(2 * m) + mp.sqrt(3) / 2 / n
    r["R5"] = lhs5 <= 10 * n ** (-mp.mpf(1) / 14) * L ** 3
    r["R6"] = 6 * n ** (-mp.mpf(1) / 14) * L ** 3 < 1
    r["R7"] = n ** (-mp.mpf(1) / 14) * L ** 3 <= n ** (-mp.mpf(1) / 28) * L
    return r


def main():
    grid = [mp.mpf(k) / 4 for k in range(4, 4 * 1200 + 1)]
    names = ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
    start = {k: None for k in names}
    vals = [(L, reqs(L)) for L in grid]
    for k in names:
        s = None
        for L, r in vals:
            if r is None or not r[k]:
                s = None
            elif s is None:
                s = L
        start[k] = s
    print("smallest L = ln n (grid step 1/4) from which each requirement holds through L = 1200:")
    for k in names:
        print(f"  {k}: L >= {mp.nstr(start[k], 6)}   (n >= e^{mp.nstr(start[k], 6)})")
    # asymptotic constant: C(n) := [2^{n-1} * ((1/2) EG delta sqrt(2m) + sqrt(3)/(2n))] / (2^n n^{-1/14} L^3), EG = 2
    print("effective constant C(n) in |error| <= C 2^n n^{-1/14} L^3 with EG = 2 (BLIND1 claims C = 6):")
    for L in (300, 400, 600, 1000, 1200):
        n, L_, x, n0, m, d = quantities(L)
        c = (mp.mpf(1) / 2) * (mp.mpf(1) / 2 * 2 * d * mp.sqrt(2 * m) + mp.sqrt(3) / (2 * n)) / (n ** (-mp.mpf(1) / 14) * L_ ** 3)
        print(f"  L={L}: C(n) = {mp.nstr(c, 6)}   (limit 3/sqrt(2) = {mp.nstr(3 / mp.sqrt(2), 6)})")
    print("check e^t - 1 <= 2t on [0,1]: max over grid of (e^t-1-2t) =",
          mp.nstr(max(mp.e ** t - 1 - 2 * t for t in [mp.mpf(i) / 1000 for i in range(1001)]), 6))


if __name__ == "__main__":
    main()
