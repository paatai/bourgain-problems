"""KILLER check 8 (NUMERICAL illustration of an elementary lower bound for the uniform error).

T_L = {x odd : |x| >= L} and B_L = T_L minus P_L (P_L = primes with digit sum L) are both up-sets of the odd
subcube, and e(T_L) - e(B_L) = 2^{-n} sum_{p in P_L} (log p - 2), where e(f) = <Lambda,f> - 2 mu(f).
So max(|e(T_L)|, |e(B_L)|) >= (1/2) 2^{-n} sum_{p in P_L} (log p - 2) ~ (1/2) sqrt(2/(pi n)) for L ~ n/2.
usage: python3 one_layer.py n [n ...]
"""
import sys
import numpy as np
from common import von_mangoldt, popcount_array


def main(n):
    lam, isp = von_mangoldt(n)
    N = 1 << n
    pc = popcount_array(n)
    odd = (np.arange(N) & 1) == 1
    w = lam - 2.0
    best = None
    print(f"n={n}:  L : e(T_L)      e(B_L)      2^-n sum_(P_L)(log p - 2)   sqrt(2/(pi n)) = {np.sqrt(2/(np.pi*n)):.4f}")
    for L in range(n // 2 - 2, n // 2 + 4):
        T = odd & (pc >= L)
        P = isp & (pc == L)
        B = T & ~P
        eT = float(np.dot(w, T)) / N
        eB = float(np.dot(w, B)) / N
        gap = float(np.sum(np.log(np.nonzero(P)[0]) - 2.0)) / N
        print(f"      {L:2d}: {eT:+.5f}   {eB:+.5f}   {gap:.5f}")
        best = max(best or 0, max(abs(eT), abs(eB)))
    print(f"   max over these L of max(|e(T_L)|,|e(B_L)|) = {best:.4f};  times sqrt(n) = {best*np.sqrt(n):.3f}")


if __name__ == '__main__':
    for a in sys.argv[1:]:
        main(int(a))
