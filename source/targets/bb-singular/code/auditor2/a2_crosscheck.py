"""AUDITOR2 second pass, bb-singular: Cor. 4.3 of CONSTRUCTOR.md at n = 10, from Yiu's [10,10,16] formula.

The signed intercalate matrix below is copied from code/killer/kv5_n10_certificate.py (Yiu's [10,10,16]
composition formula).  Everything else is computed here with the auditor2 code:
  (1) the Hurwitz identity sum_k z_k(xi,u)^2 = |xi|^2 |u|^2, checked exactly in polarized form;
  (2) the recipe of Cor. 4.3 with l = 16, m = n = 10: B = (E_1..E_10, E_11 x 6), eps = 1/6,
      (N) from (1) and eps^2 sum |B_s|_F^2 = 25/36 < 1, (S) from Lemma 3.1(b) for the six subtuples (1..10, k),
      certified by full-rank exact evaluation matrices.
This gives r(10) <= 16 by CONSTRUCTOR's own recipe; with 10 o 10 = 16 it gives r(10) = 16.
"""
from fractions import Fraction

from a2_generic_tests import cor43_certificate, hurwitz_identity

YIU = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
       [2, -1, 4, -3, 6, -5, -8, 7, 10, -9],
       [3, -4, -1, 2, 7, 8, -5, -6, 11, 12],
       [4, 3, -2, -1, 8, -7, 6, -5, 12, -11],
       [5, -6, -7, -8, -1, 2, 3, 4, 13, 14],
       [6, 5, -8, 7, -2, -1, -4, 3, 14, -13],
       [7, 8, 5, -6, -3, 4, -1, -2, 15, -16],
       [8, -7, 6, 5, -4, -3, 2, -1, 16, 15],
       [9, -10, -11, -12, -13, -14, -15, -16, -1, 2],
       [10, 9, -12, 11, -14, 13, 16, -15, -2, -1]]


def yiu_matrices():
    """z_k(xi, u) = sum_{i,j} sign * xi_i u_j over entries YIU[i][j] = +-(k+1); M_k[j][i] = sign, so z_k = u^T M_k xi."""
    Ms = [[[0] * 10 for _ in range(10)] for _ in range(16)]
    for i in range(10):
        for j in range(10):
            k, sg = abs(YIU[i][j]) - 1, (1 if YIU[i][j] > 0 else -1)
            Ms[k][j][i] = sg
    return Ms


if __name__ == "__main__":
    A = yiu_matrices()
    hur = hurwitz_identity(A)
    print(f"(1) Yiu [10,10,16]: Hurwitz identity (polarized, exact): {hur}")
    N_ok, frob, S_ok = cor43_certificate(A, 10, 10, Fraction(1, 6))
    print(f"(2) Cor 4.3 at n=10, l=16, eps=1/6, sum|B_s|_F^2={frob}: (N) {N_ok}, (S) {S_ok}")
    print("ALL VALID" if hur and N_ok and S_ok else "SOME FAILED")
