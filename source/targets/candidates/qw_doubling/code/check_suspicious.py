import numpy as np
from qwR import *
rng = np.random.default_rng(123)
F4 = np.array([[1j ** (j * k) for k in range(4)] for j in range(4)]) / 2
def perm_matrix(p):
    P = np.zeros((len(p), len(p)))
    for j in range(len(p)): P[p[j], j] = 1
    return P
sx = perm_matrix([0, 3, 2, 1]); sy = perm_matrix([2, 1, 0, 3])
np.set_printoptions(precision=6, suppress=True, linewidth=150)
print("complex C4 circulants: eigenvalues of R in the Fourier (character) basis k=0,1,2,3")
for t in range(4):
    phs = np.exp(2j*np.pi*rng.random(4))
    C = F4.conj().T @ np.diag(phs) @ F4
    for M in [256, 1024]:
        a = first_return(moments(C, SQUARE, M=M)); R = R_partial(a)[-1]
        Rf = F4 @ R @ F4.conj().T
        print("  coin %d M=%4d diag in char basis:" % (t, M), np.diag(Rf).real, " offdiag max %.1e" % np.abs(Rf - np.diag(np.diag(Rf))).max(),
              " min gap %.2e" % np.diff(np.sort(np.diag(Rf).real)).min())
print("V4-invariant coins (basis E+W, N+S, E-W, N-S)")
B = np.array([[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, -1, 0], [0, 1, 0, -1]]).T / np.sqrt(2)
for t in range(4):
    U2 = haar_unitary(2, rng); p1, p2 = np.exp(2j*np.pi*rng.random(2))
    Cb = np.zeros((4, 4), complex); Cb[:2, :2] = U2; Cb[2, 2] = p1; Cb[3, 3] = p2
    C = B @ Cb @ B.conj().T
    assert np.allclose(sx @ C @ sx.T, C) and np.allclose(sy @ C @ sy.T, C)
    for M in [256, 1024]:
        a = first_return(moments(C, SQUARE, M=M)); R = R_partial(a)[-1]
        Rb = B.conj().T @ R @ B
        print("  coin %d M=%4d eig R:" % (t, M), eig_R(R), " R(E-W)=%.6f R(N-S)=%.6f" % (Rb[2, 2].real, Rb[3, 3].real),
              " 2x2 block eig:", np.linalg.eigvalsh(0.5*(Rb[:2,:2]+Rb[:2,:2].conj().T)))
