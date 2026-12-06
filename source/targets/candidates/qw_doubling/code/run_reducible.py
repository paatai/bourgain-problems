"""(A) Random coins sharing the (projective) unitary symmetry group of a reference coin:
     L = {X : lambda_g^{-1} Q_g D_g X Q_g^{-1} = X for all unitary symmetries g of the reference coin};
     the unitary polar factor of an element of L stays in L (because X^dag X then commutes with every Q_g).
(B) Square-lattice coins with the conserved charge q = x_1 + [coin = W]:
     C|W> = e^{i phi}|E>,   C maps span{E,N,S} -> span{W,N,S} by an arbitrary 3x3 unitary B.
     The q = 0 slice is a 1D walk along x_2 with displacements (0,+1,0,-1) for (E,N,W,S), monitored on the
     3-dim subspace span{E,N,S} at x_2 = 0 (the W-state of that slice sits at x_1 = -1, off the origin site).
     Hence R = R_3 (+) r_W, and R_3 is a 1D subspace-recurrence operator computable to high precision."""
import sys
import numpy as np
import finufft
from qwR import *
from symmetries import find_symmetries, forced_multiplicities

rng = np.random.default_rng(99)
M2 = int(sys.argv[1]) if len(sys.argv) > 1 else 512


def invariant_coin_space(C0, V, syms):
    d = C0.shape[0]
    rows = []
    for Q, anti, p, x in syms:
        if anti:
            continue
        Dt = np.diag(np.exp(1j * (V @ x[d:d + 2])))
        lam = np.exp(1j * x[d + 2])
        Qi = np.linalg.inv(Q)
        T = np.zeros((d * d, d * d), dtype=complex)
        for idx in range(d * d):
            E = np.zeros(d * d, dtype=complex)
            E[idx] = 1
            T[:, idx] = (Q @ Dt @ E.reshape(d, d) @ Qi / lam).ravel() - E
        rows.append(T)
    _, s, vh = np.linalg.svd(np.vstack(rows))
    return [v.conj().reshape(d, d) for v in vh[np.sum(s > 1e-9):]]


def polar_unitary(X):
    u, _, vh = np.linalg.svd(X)
    return u @ vh


def mult_pattern(ev, tol):
    w = np.sort(ev)
    out, c = [], 1
    for i in range(1, len(w)):
        if w[i] - w[i - 1] < tol:
            c += 1
        else:
            out.append(c)
            c = 1
    out.append(c)
    return tuple(sorted(out, reverse=True))


print("(A) random coins with the full unitary symmetry group of the reference coin (M=%d)" % M2)
for name, C0, V in [("CF4", CF4, SQUARE), ("CF3", CF3, TRI), ("CG4", CG4, SQUARE), ("CG3", CG3, TRI)]:
    syms = [s for s in find_symmetries(C0, V, starts=8) if not s[1]]
    B = invariant_coin_space(C0, V, syms)
    nfm, pats = forced_multiplicities(syms, C0.shape[0], trials=3)
    print("  %s: %d unitary symmetries found, dim_C(L) = %d, commutant pattern %s" % (name, len(syms), len(B), pats[0]))
    for t in range(6):
        X = sum((rng.standard_normal() + 1j * rng.standard_normal()) * E for E in B)
        C = polar_unitary(X)
        d = C.shape[0]
        res = max(np.abs(Q @ np.diag(np.exp(1j * (V @ x[d:d + 2]))) @ C @ np.linalg.inv(Q) / np.exp(1j * x[d + 2]) - C).max()
                  for Q, _, _, x in syms)
        ev = eig_R(R_partial(first_return(moments(C, V, M=M2)))[-1])
        gaps = np.diff(np.sort(ev))
        print("     coin %d: symmetry residual %.1e  eig R = %s   gaps = %s"
              % (t, res, np.round(ev, 5), np.array2string(gaps, precision=2)))


def oneD_subspace_R(C, disp, sub, M):
    """1D walk U(k) = diag(e^{-i k disp_j}) C on Z, monitored on span{|0,j>: j in sub}; R via mu_n (n < M)."""
    d = C.shape[0]
    ks = 2 * np.pi * np.arange(M) / M
    Uk = np.exp(-1j * np.outer(ks, disp))[:, :, None] * C[None]
    lam, vec = np.linalg.eig(Uk)
    vinv = np.linalg.inv(vec)
    x = np.angle(lam).reshape(-1)
    N = M - 1
    s = len(sub)
    mu = np.zeros((N + 1, s, s), dtype=complex)
    for a_, i in enumerate(sub):
        for b_, j in enumerate(sub):
            W = (vec[:, i, :] * vinv[:, :, j]).reshape(-1)
            m = finufft.nufft1d1(x, W.astype(complex), 2 * N + 1, isign=1, eps=max(1e-12, 4e-16 * (2 * N + 1)))
            mu[:, a_, b_] = m[N:] / M
    a = first_return(mu)
    Rc = R_partial(a)
    return Rc[-1], Rc[(N + 1) // 2]


print("\n(B) square lattice, charge q = x_1 + [W]: C|W> = e^{i phi}|E>, B: {E,N,S} -> {W,N,S} random")
E_, N_, W_, S_ = 0, 1, 2, 3
for t in range(8):
    Bm = haar_unitary(3, rng)
    C = np.zeros((4, 4), dtype=complex)
    C[E_, W_] = np.exp(1j * rng.uniform(0, 2 * np.pi))
    C[np.ix_([W_, N_, S_], [E_, N_, S_])] = Bm
    assert np.allclose(C.conj().T @ C, np.eye(4))
    R2 = R_partial(first_return(moments(C, SQUARE, M=M2)))[-1]
    ev2 = eig_R(R2)
    offblock = np.abs(R2[W_, [E_, N_, S_]]).max()
    R3, R3h = oneD_subspace_R(C, np.array([0, 1, 0, -1]), [E_, N_, S_], M=1 << 14)
    ev3 = eig_R(R3)
    drift = np.abs(eig_R(R3) - eig_R(R3h)).max()
    print("  coin %d: 2D eig R = %s | |R_{W,ENS}| = %.1e | 1D R_3 eig (M=2^14) = %s (drift N/2->N %.1e) | min gap R_3 = %.4f"
          % (t, np.round(ev2, 5), offblock, np.round(ev3, 6), drift, np.diff(np.sort(ev3)).min()))
