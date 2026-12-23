"""Numerical illustration for Section 8 (Table 1) of "Spectral gaps of the skew-shift Schroedinger operator at
small coupling".  Floating point, no error bounds, NOT a part of the proof.

alpha = P/N with |P q - p N| = 1, so eps = |alpha-p/q| = 1/(qN) and eta = q^2 eps = q/N;  mu = 9/2, that is
lambda = (9 pi/2) sqrt(q) eps.  For the x for which the potential lambda cos(2 pi (y + n x + n(n-1) alpha/2)) has the
period N, and for 160 values of y, the program computes the top of the 2nd band and the bottom of the 3rd band of the
N-periodic operator H (periodic and antiperiodic eigenvalues of N x N matrices; the periodic Jacobi matrix is folded
into a band matrix).
Printed: t2 = max over y of the top of band 2 and b3 = min over y of the bottom of band 3, in the units
E = -2 + pi eps t.  The limits for eta -> 0 are -0.07969 and -0.07098.

Requirements: Python 3, numpy, scipy.  Usage: python3 lattice_table.py   (about 3 minutes on one core)
"""
import time
from fractions import Fraction as Fr
import numpy as np
from scipy.linalg import eig_banded


def edges(P, N, p, q, Ny):
    al = Fr(P, N); eps = abs(al - Fr(p, q)); assert eps == Fr(1, q * N)
    t = (Fr(N * (N - 1), 2) * al) % 1; x = (-t / N) % 1
    ph = np.array([float((i * x + Fr(i * (i - 1), 2) * al) % 1) for i in range(N)])
    e = float(eps); lam = 4.5 * np.pi * np.sqrt(q) * e
    order = np.empty(N, int); order[0::2] = np.arange((N + 1) // 2); order[1::2] = N - 1 - np.arange(N // 2)
    pos = np.empty(N, int); pos[order] = np.arange(N)
    top = []; bot = []
    for y in (np.arange(Ny) + 0.5) / Ny:
        V = lam * np.cos(2 * np.pi * (y + ph)); E = []
        for s in (1.0, -1.0):
            B = np.zeros((3, N)); B[0, :] = V[order]
            for i in range(N):
                j = (i + 1) % N; a, b = sorted((pos[i], pos[j])); B[b - a, a] += (s if j == 0 else 1.0)
            E.append(eig_banded(B, lower=True, eigvals_only=True, select='i', select_range=(1, 2)))
        top.append(max(E[0][0], E[1][0])); bot.append(min(E[0][1], E[1][1]))
    f = lambda z: (z + 2) / (np.pi * e)
    return float(eps) * q * q, lam, f(max(top)), f(min(bot))


if __name__ == '__main__':
    cases = [(1, 400, 0, 1), (401, 801, 1, 2), (401, 1202, 1, 3), (801, 2002, 2, 5),
             (1, 1600, 0, 1), (1601, 3201, 1, 2), (1601, 4802, 1, 3), (3201, 8002, 2, 5), (1, 6400, 0, 1),
             (134, 401, 1, 3), (1, 160, 0, 1), (1, 180, 0, 1), (1, 1300, 0, 1)]
    for (P, N, p, q) in cases:
        t0 = time.time(); eta, lam, a, b = edges(P, N, p, q, 160)
        print(f"alpha={P}/{N}  p/q={p}/{q}  eta={eta:.6f}  lambda={lam:.6f}  t2={a:.5f}  b3={b:.5f}  "
              f"{'gap' if a < b else 'no gap here'}  ({time.time() - t0:.0f} s)", flush=True)
