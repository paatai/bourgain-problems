"""Coins with partial symmetry: which symmetry classes force a multiple eigenvalue of R?"""
import numpy as np
import sys
from qwR import *
from symmetries import find_symmetries, forced_multiplicities

M = int(sys.argv[1]) if len(sys.argv) > 1 else 256
ntr = int(sys.argv[2]) if len(sys.argv) > 2 else 8
rng = np.random.default_rng(11)


def ph():
    return np.exp(2j * np.pi * rng.random())


def perm_matrix(p):
    d = len(p)
    P = np.zeros((d, d))
    for j in range(d):
        P[p[j], j] = 1
    return P


def random_in_commutant(gens, d):
    """Haar-ish random unitary commuting with the given unitary matrices: exp(iH), H random in commutant."""
    A = []
    for G in gens:
        A.append(np.kron(np.eye(d), G) - np.kron(G.T, np.eye(d)))   # vec(GH - HG) = (I(x)G - G^T(x)I) vec(H)
    A = np.vstack(A)
    u, s, vt = np.linalg.svd(A)
    null = vt[np.sum(s > 1e-10):].conj()
    h = null.T @ (rng.standard_normal(null.shape[0]) + 1j * rng.standard_normal(null.shape[0]))
    H = h.reshape(d, d, order="F")
    H = H + H.conj().T
    w, X = np.linalg.eigh(H)
    return X @ np.diag(np.exp(1j * 3 * w)) @ X.conj().T


F4 = np.array([[1j ** (j * k) for k in range(4)] for j in range(4)]) / 2
w3 = np.exp(2j * np.pi / 3)
F3 = np.array([[w3 ** (j * k) for k in range(3)] for j in range(3)]) / np.sqrt(3)
rot4 = perm_matrix([1, 2, 3, 0]); sx = perm_matrix([0, 3, 2, 1]); sy = perm_matrix([2, 1, 0, 3])
rot3 = perm_matrix([1, 2, 0]); s12 = perm_matrix([0, 2, 1])


def fam_square():
    yield "D4-invariant (commutes with all D4 perms)", lambda: random_in_commutant([rot4, sx], 4)
    yield "C4 circulant, complex", lambda: F4.conj().T @ np.diag([ph() for _ in range(4)]) @ F4
    yield "C4 circulant, real orthogonal", lambda: np.real_if_close(
        F4.conj().T @ np.diag([np.sign(rng.standard_normal()), (z := ph()), np.sign(rng.standard_normal()), z.conjugate()]) @ F4).astype(complex)
    yield "V4 = {1,s_x,s_y,r^2}-invariant", lambda: random_in_commutant([sx, sy], 4)
    yield "Z2 = {1,s_x}-invariant", lambda: random_in_commutant([sx], 4)
    yield "decoupled 1D walks (E,W) + (N,S)", lambda: _decoupled()
    yield "Kramers-type: Theta = D Pi_{r^2} K, Theta^2=-1", lambda: _kramers4()
    yield "D*Fourier, D generic diagonal", lambda: np.diag([ph() for _ in range(4)]) @ F4
    yield "D*Fourier, D = momentum-type diag(e^{it1},e^{it2},e^{-it1},e^{-it2})", lambda: _mom_fourier()


def _decoupled():
    C = np.zeros((4, 4), complex)
    for (i, j) in [(0, 2), (1, 3)]:
        U2 = haar_unitary(2, rng)
        C[np.ix_([i, j], [i, j])] = U2
    return C


def _mom_fourier():
    t1, t2 = 2 * np.pi * rng.random(2)
    return np.diag(np.exp(1j * np.array([t1, t2, -t1, -t2]))) @ F4


def _kramers4():
    # antiunitary Theta = D Pi K with Pi = rotation by pi (j -> j+2), D = diag(1,1,-1,-1): Theta^2 = D Pi conj(D) Pi = -I.
    # Coins with Theta C Theta^{-1} = C, i.e. D Pi conj(C) Pi^T D^{-1} = C: average a Haar coin's generator.
    Pi = perm_matrix([2, 3, 0, 1]); D = np.diag([1, 1, -1, -1]).astype(complex)
    X = rng.standard_normal((4, 4)) + 1j * rng.standard_normal((4, 4))
    H = X + X.conj().T
    # Theta (iH) Theta^{-1} = -i D Pi conj(H) Pi^T D^{-1}; need it = iH  <=>  H = -D Pi conj(H) Pi^T D^{-1}
    H = 0.5 * (H - D @ Pi @ H.conj() @ Pi.T @ np.linalg.inv(D))
    w, Y = np.linalg.eigh(H)
    C = Y @ np.diag(np.exp(1j * 2 * w)) @ Y.conj().T
    assert np.abs(D @ Pi @ C.conj() @ Pi.T @ np.linalg.inv(D) - C).max() < 1e-10
    return C


def fam_tri():
    yield "S3-invariant", lambda: random_in_commutant([rot3, s12], 3)
    yield "C3 circulant, complex", lambda: F3.conj().T @ np.diag([ph() for _ in range(3)]) @ F3
    yield "C3 circulant, real orthogonal", lambda: np.real_if_close(
        F3.conj().T @ np.diag([np.sign(rng.standard_normal()), (z := ph()), z.conjugate()]) @ F3).astype(complex)
    yield "Z2 (swap e1,e2)-invariant", lambda: random_in_commutant([s12], 3)
    yield "Kollar quasi-1D class [[0,0,*],[*,*,0],[*,*,0]]", lambda: _kollar()
    yield "D*Fourier3, D generic diagonal", lambda: np.diag([ph() for _ in range(3)]) @ F3


def _kollar():
    C = np.zeros((3, 3), complex)
    C[0, 2] = ph()
    C[1:, :2] = haar_unitary(2, rng)
    return C


def run(lat, V, fams):
    for name, gen in fams:
        gaps = []
        forced = None
        for t in range(ntr):
            C = gen()
            assert np.abs(C @ C.conj().T - np.eye(C.shape[0])).max() < 1e-10
            a = first_return(moments(C, V, M=M))
            ev = eig_R(R_partial(a)[-1])
            g = np.sort(np.diff(ev[::-1]))
            gaps.append(g)
            if t == 0:
                syms = find_symmetries(C, V, starts=12)
                forced = forced_multiplicities(syms, C.shape[0], trials=2)[1][0]
            if t < 3:
                print("      sample eig R:", np.round(ev, 5))
        gaps = np.array(gaps)
        print("%-6s %-62s smallest gap per coin: median %.2e  max %.2e | 2nd smallest gap: median %.2e | lattice-gauge forced mult (coin #0): %s"
              % (lat, name, np.median(gaps[:, 0]), gaps[:, 0].max(), np.median(gaps[:, 1]) if gaps.shape[1] > 1 else np.nan, forced), flush=True)


run("square", SQUARE, fam_square())
run("tri", TRI, fam_tri())
