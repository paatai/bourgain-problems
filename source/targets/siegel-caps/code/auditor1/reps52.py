"""AUDITOR1: (m,n) = (5,2) checks (pairs, Sec. 8.2 and Cor. 2.6(ii) of CONSTRUCTOR.md).

 (S2) Siegel's formula for (5,2) (epsilon = 1) reads A(I_5,T) = (4 pi^4/3) det T prod_p alpha_p(T)
      = 128 det T alpha_2(T) prod_{q | det T odd} alpha_q/(1-q^-4).  For o_2(det T) <= 1 all 2-adic solutions are
      primitive and alpha_2 = 2^{n-2D} M_2 = M_2/2^12 (Lemma 2(a), p = 2), where M_2 counts Y in M_{5x2}(Z/4) with
      |y_i|^2 = T_ii mod 8, y_1.y_2 = T_12 mod 4.  For q || det T the rank-1 count mod q gives
      alpha_q/(1-q^-4) = 1 + eta(d)/q, d = a nonzero diagonal entry of T mod q.  Exact equality is tested.
 (B2) Cor. 2.6(ii): max A/(det T g1(T)) over a grid of 2x2 T.
 (P)  pairs: T_2(lam) = sum_{1<=a<L} A(I_5, M_2(a)), M_2(a) = [[lam,-a],[-a,2a]], compared with nd_count.c's T2,
      and T_2 / (lam L^2) (the bound of Sec. 8.2 is lam^{O(eps)} lam L^2).
Run: python3 reps52.py   (needs /tmp/rep5_aud1)
"""
import math
import subprocess
from fractions import Fraction
from itertools import product

import numpy as np
from sympy import factorint, legendre_symbol


def m2_table():
    Y = np.array(list(product(range(4), repeat=5)), dtype=np.int64)
    n1 = (Y * Y).sum(1) % 8
    cnt = {}
    # pairs (y1, y2): key (|y1|^2 mod 8, |y2|^2 mod 8, y1.y2 mod 4)
    D = (Y @ Y.T) % 4
    for i in range(len(Y)):
        keys = n1[i] * 32 + n1 * 4 + D[i]
        c = np.bincount(keys, minlength=256)
        for k in np.nonzero(c)[0]:
            cnt[int(k)] = cnt.get(int(k), 0) + int(c[k])
    return cnt


def run(lines):
    out = subprocess.run(["/tmp/rep5_aud1"], input="\n".join(lines) + "\n", capture_output=True, text=True,
                         check=True).stdout.split()
    return [int(x) for x in out]


def main():
    M2 = m2_table()
    assert sum(M2.values()) == 4 ** 10
    grid = []
    for a in range(1, 121):
        for c in range(a, 121):
            r = math.isqrt(a * c)
            for b in range(-r, r + 1):
                if a * c - b * b > 0:
                    grid.append((a, b, c))
    A = run([f"{a} {b} {c}" for a, b, c in grid])
    nS = ok = 0
    worst = (0, None)
    for (a, b, c), x in zip(grid, A):
        D = a * c - b * b
        g1 = math.gcd(math.gcd(a, b), c)
        if x > 0:
            r = Fraction(x, D * g1)
            if r > worst[0]:
                worst = (r, (a, b, c, x))
        fac = factorint(D)
        if fac.get(2, 0) <= 1 and all(e == 1 for q, e in fac.items() if q != 2):
            nS += 1
            pred = 128 * D * Fraction(M2[(a % 8) * 32 + (c % 8) * 4 + (b % 4)], 4096)
            for q in fac:
                if q == 2:
                    continue
                d = a if a % q else c
                pred *= 1 + Fraction(legendre_symbol(d % q, q), q)
            if pred == x:
                ok += 1
            else:
                print("  MISMATCH", (a, b, c), x, pred)
    print(f"(S2) 2x2 grid (diag <= 120): {len(grid)} matrices; Siegel (5,2) + p=2 device exact: {ok}/{nS}")
    print(f"(B2) max A/(det g1) = {float(worst[0]):.3f} at T=[[{worst[1][0]},{worst[1][1]}],[{worst[1][1]},{worst[1][2]}]]"
          f" A={worst[1][3]}")
    nd = {}
    try:
        for line in open("nd_count.out"):
            d = dict(tok.split("=", 1) for tok in line.split() if "=" in tok)
            nd[int(d["lam"])] = int(d["T2"])
    except FileNotFoundError:
        pass
    print("(P) pairs: lam, L, T_2 via Siegel-side sum, T_2 from nd_count, T_2/(lam L^2)")
    for lam in (50, 100, 257, 300, 350, 400):
        L = lam ** 0.25 / 2
        amax = math.ceil(L) - 1
        lines = [f"{lam} {-a} {2 * a}" for a in range(1, amax + 1)]
        T2 = sum(run(lines))
        print(f"    {lam:5d} {L:.3f} {T2:8d} {nd.get(lam, '-')!s:>8} {T2 / (lam * L * L):.3f}")


if __name__ == "__main__":
    main()
