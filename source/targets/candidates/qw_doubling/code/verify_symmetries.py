"""Exact checks of the symmetry operators used in SCOUT.md and of the predicted doubled eigenspaces of R.
Condition for W = Q (gauge e^{i theta.x}) (point-group map) to satisfy W U W^{-1} = lam U:
    Q D_theta C Q^{-1} = lam C,   D_theta = diag(e^{i theta.v_j}).
R is taken from the saved converged first-return amplitudes (run_table.py 1024)."""
import itertools
import numpy as np
from qwR import *

np.set_printoptions(precision=4, suppress=True, linewidth=150)
w = np.exp(2j * np.pi / 3)


def perm_matrix(p):
    d = len(p)
    P = np.zeros((d, d))
    for j in range(d):
        P[p[j], j] = 1
    return P


def R_conv(name):
    R = R_partial(np.load("/agent/work/qw_doubling/a_%s_M1024.npy" % name))[-1]
    return 0.5 * (R + R.conj().T)


def doubled_space(R):
    ev, Y = np.linalg.eigh(R)
    i = np.argmin(np.diff(ev))
    return ev[i:i + 2], Y[:, i:i + 2]


def angle_to(Y, B):
    """largest principal angle between span(Y) and span(B)."""
    qb, _ = np.linalg.qr(B)
    s = np.linalg.svd(qb.conj().T @ Y, compute_uv=False)
    return np.arccos(np.clip(s.min(), -1, 1))


def check(label, Q, Dt, C, lam):
    print("   %-58s residual %.1e" % (label, np.abs(Q @ Dt @ C @ np.linalg.inv(Q) - lam * C).max()))


print("C_G^4: commutes with every permutation of (E,N,W,S):",
      max(np.abs(perm_matrix(p) @ CG4 - CG4 @ perm_matrix(p)).max() for p in itertools.permutations(range(4))))
ev, Y = doubled_space(R_conv("CG4"))
print("   doubled eigenvalue", ev, " angle to span{E-W, N-S}:", angle_to(Y, np.array([[1, 0], [0, 1], [-1, 0], [0, -1]], float)))

print("C_F^4 (order E,N,W,S):")
Qr = np.zeros((4, 4), dtype=complex)
Qr[1, 0], Qr[2, 1], Qr[3, 2], Qr[0, 3] = -1j, -1, 1j, 1          # E->-iN, N->-W, W->iS, S->E (rotation by +90 deg)
Dr = np.diag([-1, 1, -1, 1]).astype(complex)                       # gauge (-1)^{x_1}: theta = (pi, 0)
check("rotation: Q_r D_(pi,0) C_F Q_r^-1 = i C_F", Qr, Dr, CF4, 1j)
Qs = perm_matrix([0, 3, 2, 1]).astype(complex)                     # reflection x_2 -> -x_2 (N <-> S)
check("reflection: Q_s C_F Q_s^-1 = C_F", Qs, np.eye(4), CF4, 1)
ev, Y = doubled_space(R_conv("CF4"))
B = np.array([[1, 0], [0, 1], [1, 0], [0, -1]], float)
print("   doubled eigenvalue", ev, " angle to span{E+W, N-S}:", angle_to(Y, B))
u1, u2 = B[:, 0] / np.sqrt(2), B[:, 1] / np.sqrt(2)
Bn = np.stack([u1, u2], 1)
print("   Q_r on span{E+W,N-S}:\n", Bn.T @ Qr @ Bn, "\n   Q_s on span{E+W,N-S}:\n", Bn.T @ Qs @ Bn)

print("C_G^3: commutes with every permutation:",
      max(np.abs(perm_matrix(p) @ CG3 - CG3 @ perm_matrix(p)).max() for p in itertools.permutations(range(3))))
ev, Y = doubled_space(R_conv("CG3"))
print("   doubled eigenvalue", ev, " angle to {sum-zero vectors}:", angle_to(Y, np.array([[1, 0], [-1, 1], [0, -1]], float)))

print("C_F^3 (directions v0=(1,0), v1=(0,1), v2=(-1,-1)):")
Qt = perm_matrix([0, 2, 1]).astype(complex)                        # lattice reflection swapping v1 <-> v2
check("transposition v1<->v2: Q_t C_F3 Q_t^-1 = C_F3", Qt, np.eye(3), CF3, 1)
Qc = np.zeros((3, 3), dtype=complex)
Qc[1, 0], Qc[2, 1], Qc[0, 2] = w.conjugate(), w, 1                 # v0 -> v1 -> v2 -> v0 (rotation by 120 deg) with phases
th = np.array([-2 * np.pi / 3, 2 * np.pi / 3])
Dc = np.diag(np.exp(1j * (TRI @ th)))
check("rotation: Q_c D_theta C_F3 Q_c^-1 = w C_F3, theta=(-2pi/3,2pi/3)", Qc, Dc, CF3, w)
ev, Y = doubled_space(R_conv("CF3"))
print("   doubled eigenvalue", ev)
G = [Qt, Qc]
comm = np.abs(Qt @ Qc - Qc @ Qt).max()
print("   Q_t Q_c - Q_c Q_t =", "%.2f" % comm, "; doubled eigenspace invariant under Q_t, Q_c:",
      ["%.1e" % np.abs((np.eye(3) - Y @ Y.conj().T) @ Qx @ Y).max() for Qx in G])

print("C_0^3: charge q = a + [coin = 2] conserved; R block structure (coins 0,1 | 2):")
c = np.array([0, 0, 1])
ok = all(abs(TRI[k, 0] - (c[j] - c[k])) == 0 for j in range(3) for k in range(3) if abs(C03[k, j]) > 1e-12)
R = R_conv("C03")
print("   pattern ok:", ok, " |R_{01,2}| =", "%.1e" % np.abs(R[:2, 2]).max(), " R_{01,01} =\n", R[:2, :2], "\n   R_22 =", R[2, 2].real,
      "  2/pi =", 2 / np.pi, " 8/pi-2 =", 8 / np.pi - 2)
