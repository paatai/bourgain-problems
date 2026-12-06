"""(i) Check of the 1D excursion formula for walks with displacements (+1, 0,...,0, -1):
       R = C^dag (Pi_0 + P_R Pi_+ + P_L Pi_-) C,  P_R = P_L = P = int |g(e^{it})|^2 dt/2pi,
     g = root of modulus <= 1 of  z b g^2 - (1 - z^2 det Ceff) g + z c = 0,
     Ceff(z) = C_mm + z C_m0 (I - z C_00)^{-1} C_0m   (m = moving channels {+,-}, 0 = lazy channels),
     b = Ceff[+,-], c = Ceff[-,+]  (rows = output channel).
(ii) Square lattice bipartite coins C: {E,N} -> {W,S}, {W,S} -> {E,N} (conserved q = x1 + x2 + [W or S]),
     with and without the extra rotation-by-pi symmetry."""
import sys
import numpy as np
from qwR import *

rng = np.random.default_rng(11)


def excursion_P(C, plus, minus, lazy, nth=1 << 16):
    t = 2 * np.pi * (np.arange(nth) + 0.5) / nth
    z = np.exp(1j * t)
    m = [plus, minus]
    Cmm = C[np.ix_(m, m)]
    if lazy:
        Cm0 = C[np.ix_(m, lazy)]
        C00 = C[np.ix_(lazy, lazy)]
        C0m = C[np.ix_(lazy, m)]
        I0 = np.eye(len(lazy))
        Ceff = np.array([Cmm + zz * Cm0 @ np.linalg.solve(I0 - zz * C00, C0m) for zz in z])
    else:
        Ceff = np.repeat(Cmm[None], nth, axis=0)
    b = Ceff[:, 0, 1]
    c = Ceff[:, 1, 0]
    Dl = Ceff[:, 0, 0] * Ceff[:, 1, 1] - b * c
    A, B_, Cq = z * b, -(1 - z ** 2 * Dl), z * c
    sq = np.sqrt(B_ ** 2 - 4 * A * Cq + 0j)
    r1, r2 = (-B_ + sq) / (2 * A), (-B_ - sq) / (2 * A)
    g = np.where(np.abs(r1) <= np.abs(r2), r1, r2)
    unit_err = np.abs(np.abs(b) - np.abs(c)).max()
    return np.mean(np.abs(g) ** 2), unit_err


print("(i) 1D walks with displacements (+1, 0.., -1): R from moments vs excursion formula")
for d in [2, 3, 4]:
    disp = [1] + [0] * (d - 2) + [-1]
    plus, minus, lazy = 0, d - 1, list(range(1, d - 1))
    for t in range(3):
        C = haar_unitary(d, rng)
        R = R_partial(first_return(moments_1d(C, disp, 1 << 14)))[-1]
        P, ue = excursion_P(C, plus, minus, lazy)
        Pi0 = np.zeros((d, d))
        for j in lazy:
            Pi0[j, j] = 1
        Rpred = C.conj().T @ (Pi0 + P * (np.eye(d) - Pi0)) @ C
        print("  d=%d coin %d: eig R = %s   P(excursion) = %.7f   ||R - C^dag(Pi0 + P Pi_m)C|| = %.1e   max||b|-|c|| = %.1e"
              % (d, t, np.round(eig_R(R), 7), P, np.abs(R - Rpred).max(), ue))

print("\n(ii) square lattice bipartite coins (order E,N,W,S)")
for sym in [False, True]:
    for t in range(4):
        B1 = haar_unitary(2, rng)
        B2 = haar_unitary(2, rng)
        if sym:
            # rotation by pi: E<->W, N<->S; impose C = Pi C Pi
            B2 = B1.copy()
        C = np.zeros((4, 4), dtype=complex)
        C[np.ix_([2, 3], [0, 1])] = B1
        C[np.ix_([0, 1], [2, 3])] = B2
        R = R_partial(first_return(moments(C, SQUARE, M=512)))[-1]
        offb = np.abs(R[np.ix_([0, 1], [2, 3])]).max()
        print("  rot-pi-symmetric=%s coin %d: eig R = %s   |R_{EN,WS}| = %.1e   eig R_EN = %s  eig R_WS = %s"
              % (sym, t, np.round(eig_R(R), 5), offb, np.round(eig_R(R[:2, :2]), 5), np.round(eig_R(R[2:, 2:]), 5)))
