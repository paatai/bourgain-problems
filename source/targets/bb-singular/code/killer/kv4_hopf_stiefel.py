"""KILLER: Hopf-Stiefel numbers r o s = min{k : C(k, i) even for all k - s < i < r}
(equivalently (x + y)^k = 0 in F_2[x, y]/(x^r, y^s)), computed two ways, and comparison with cited n # n values.
"""
from math import comb


def hs_binom(r, s):
    k = max(r, s)
    while True:
        if all(comb(k, i) % 2 == 0 for i in range(max(0, k - s + 1), r)):
            return k
        k += 1


def hs_poly(r, s):
    k = 1
    while True:
        # (x+y)^k mod 2 in F2[x,y]/(x^r, y^s): surviving monomials x^i y^(k-i) with i < r, k-i < s, C(k,i) odd
        if not any(comb(k, i) & 1 for i in range(0, k + 1) if i < r and k - i < s):
            return k
        k += 1


CITED = {1: 1, 2: 2, 3: 4, 4: 4, 5: 8, 6: 8, 7: 8, 8: 8, 9: 16, 10: 16, 11: 17, 12: 17, 13: 19, 14: 23, 15: 23,
         16: 23, 17: 32, 18: 32, 19: 33, 21: 35, 22: 39, 23: 39, 24: 39, 32: 54, 33: 64}

if __name__ == "__main__":
    bad = [(r, s) for r in range(1, 40) for s in range(1, 40) if hs_binom(r, s) != hs_poly(r, s)]
    print("two computations agree for r, s < 40:", not bad)
    print("symmetric:", all(hs_poly(r, s) == hs_poly(s, r) for r in range(1, 40) for s in range(1, 40)))
    print("n o n == 2^ceil(log2 n) for n < 200:",
          all(hs_poly(n, n) == 1 << (n - 1).bit_length() for n in range(1, 200)))
    print("4 o 6 =", hs_poly(4, 6), "; 3 o 4 =", hs_poly(3, 4), "; 4 o 3 =", hs_poly(4, 3), "; 8 o 7 =", hs_poly(8, 7))
    print("n : n o n : cited n#n : max(n#n, n+1) : r(n) claimed")
    for n in range(1, 34):
        g = CITED.get(n)
        print(f"{n:2d} : {hs_poly(n, n):2d} : {g if g else '?':>3} : {max(g, n + 1) if g else '?':>3} :"
              f" {'gap ' + str(g - hs_poly(n, n)) if g and g > hs_poly(n, n) else ''}")
    viol = [n for n, g in CITED.items() if g < hs_poly(n, n) or g > max(2 * n - 2, n) and n >= 3]
    print("cited values violating n o n <= n#n <= 2n-2 (n>=3):", viol)
    print("n#n = n exactly for n in", [n for n, g in CITED.items() if g == n])
    # rectangular: l*(n,m) >= max(n o m, m+1); compare with Van Schaftingen's max(n, m+1) for small n, m
    imp = [(n, m, hs_poly(n, m), max(n, m + 1)) for n in range(2, 10) for m in range(1, 10)
           if hs_poly(n, m) > max(n, m + 1)]
    print("(n,m) with n o m > max(n, m+1) (n<10, m<10): ", [(a, b) for a, b, _, _ in imp])
