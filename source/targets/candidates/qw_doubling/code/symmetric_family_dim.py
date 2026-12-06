"""Dimension of the family of coins near C0 that carry a conjugate of the symmetry group of C0.
Tangent directions H (C0 -> C0 exp(i eps H), H Hermitian):
  (1) coins with exactly the symmetries of C0 (same permutations, phases, gauges, lambda): C0 H in L, where
      L = {X : Q D_theta X Q^-1 = lambda X for every symmetry of C0} (unitary symmetries only);
  (2) gauge and global phase: C0 -> e^{i alpha} D_theta C0, i.e. H = C0^-1 h C0 with h = alpha + theta.v_j;
  (3) diagonal change of the coin basis: C0 -> Delta C0 Delta^-1, i.e. H = C0^-1 h C0 - h, h real diagonal.
All three preserve the spectrum of R.  Compare the rank with the dimension d^2 - 3 of the degenerate set."""
import numpy as np
from qwR import *
from symmetries import find_symmetries


def herm_basis(d):
    B = []
    for i in range(d):
        E = np.zeros((d, d), dtype=complex); E[i, i] = 1; B.append(E)
    for i in range(d):
        for j in range(i + 1, d):
            E = np.zeros((d, d), dtype=complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
            E = np.zeros((d, d), dtype=complex); E[i, j] = 1j / np.sqrt(2); E[j, i] = -1j / np.sqrt(2); B.append(E)
    return B


def herm_coords(H, HB):
    return np.array([np.real(np.trace(E.conj().T @ H)) for E in HB])


for name, C0, V in [("CF4", CF4, SQUARE), ("CF3", CF3, TRI), ("CG4", CG4, SQUARE), ("CG3", CG3, TRI)]:
    d = C0.shape[0]
    HB = herm_basis(d)
    syms = [s for s in find_symmetries(C0, V, starts=30) if not s[1]]
    rows = []
    for Q, anti, p, x in syms:
        Dt = np.diag(np.exp(1j * (V @ x[d:d + 2])))
        lam = np.exp(1j * x[d + 2])
        Qi = np.linalg.inv(Q)
        rows.append(np.array([(Q @ Dt @ (C0 @ E) @ Qi - lam * (C0 @ E)).ravel() for E in HB]).T)
    A = np.vstack(rows)
    A = np.vstack([A.real, A.imag])
    _, s, vt = np.linalg.svd(A)
    T1 = vt[np.sum(s > 1e-9):]
    T2 = []
    for basis_vec in [np.ones(d)] + [V[:, 0].astype(float), V[:, 1].astype(float)]:
        h = np.diag(basis_vec).astype(complex)
        T2.append(herm_coords(np.linalg.inv(C0) @ h @ C0, HB))
    T3 = []
    for i in range(d):
        h = np.zeros((d, d), dtype=complex); h[i, i] = 1
        T3.append(herm_coords(np.linalg.inv(C0) @ h @ C0 - h, HB))
    def rk(X):
        return 0 if len(X) == 0 else np.linalg.matrix_rank(np.array(X), tol=1e-8)
    print("%s: %d unitary symmetries; dim T1 (same symmetries) = %d, dim T2 (gauge+phase) = %d, dim T3 (basis "
          "phases) = %d; dim of span = %d; dimension of the degenerate set (codim 3) = %d"
          % (name, len(syms), rk(T1), rk(T2), rk(T3), rk(list(T1) + T2 + T3), d * d - 3))
