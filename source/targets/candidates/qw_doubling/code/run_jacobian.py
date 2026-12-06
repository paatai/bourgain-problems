"""Local codimension of the degeneracy set at the tabulated coins.
J: H (Hermitian d x d, d^2 real directions) -> traceless part of Y^dag dR[C0 e^{i eps H}] Y in R^3,
Y = orthonormal basis of the doubled eigenspace of R(C0).  rank J = 3 means that near C0 the coins with a
double eigenvalue form (to first order) a codimension-3 set; rank 0 means first-order protected degeneracy."""
import sys
import numpy as np
from qwR import *

M = int(sys.argv[1]) if len(sys.argv) > 1 else 256
eps = 1e-3


def herm_basis(d):
    B = []
    for i in range(d):
        E = np.zeros((d, d), dtype=complex); E[i, i] = 1; B.append(E)
    for i in range(d):
        for j in range(i + 1, d):
            E = np.zeros((d, d), dtype=complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
            E = np.zeros((d, d), dtype=complex); E[i, j] = 1j / np.sqrt(2); E[j, i] = -1j / np.sqrt(2); B.append(E)
    return B


def expi(H, t):
    w, Y = np.linalg.eigh(H)
    return Y @ np.diag(np.exp(1j * t * w)) @ Y.conj().T


def Rof(C, V):
    R = R_partial(first_return(moments(C, V, M=M)))[-1]
    return 0.5 * (R + R.conj().T)


for name, C0, V in [("CG4", CG4, SQUARE), ("CF4", CF4, SQUARE), ("CG3", CG3, TRI), ("CF3", CF3, TRI), ("C03", C03, TRI)]:
    d = C0.shape[0]
    R0 = Rof(C0, V)
    w, Y = np.linalg.eigh(R0)
    i = np.argmin(np.diff(w))
    Yd = Y[:, i:i + 2]
    rows = []
    for H in herm_basis(d):
        dR = (Rof(C0 @ expi(H, eps), V) - Rof(C0 @ expi(H, -eps), V)) / (2 * eps)
        B = Yd.conj().T @ dR @ Yd
        rows.append([(B[0, 0] - B[1, 1]).real / 2, B[0, 1].real, B[0, 1].imag])
    J = np.array(rows).T
    s = np.linalg.svd(J, compute_uv=False)
    print("%s: doubled eigenvalue %.6f, singular values of the 3 x %d splitting Jacobian: %s"
          % (name, w[i], d * d, np.array2string(s, precision=4)))
