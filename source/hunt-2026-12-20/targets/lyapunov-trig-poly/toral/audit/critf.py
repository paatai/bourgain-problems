"""Second implementation of the criterion (c): complex coefficients, floating point (SVD), any set G of frequencies.
Used (1) against crit.py, (2) with enlarged boxes and other cosets as an attack on Prop. 11 (ii), (iv),
(3) for potentials with complex coefficients (translates; trace < 0)."""
import numpy as np
from fractions import Fraction as Fr
from crit import Aut, extremes, box, zeros, cond_b, cosines


def null(M, tol=1e-9):
    if M.shape[1] == 0:
        return np.zeros((M.shape[1], 0), complex)
    if M.shape[0] == 0:
        return np.eye(M.shape[1], dtype=complex)
    u, s, vh = np.linalg.svd(M, full_matrices=True)
    r = int((s > tol * max(1.0, s[0])).sum())
    return vh[r:].conj().T


def energies_f(A, f, lam, eps, G):
    idx = {k: i for i, k in enumerate(G)}
    n = len(G)
    ext, ent = {}, []
    for j, kap in enumerate(G):
        out = [((kap[0] + k[0], kap[1] + k[1]), lam * complex(c)) for k, c in f.items() if c != 0]
        out += [(A.fwd(kap), eps), (A.bwd(kap), eps)]
        for k, v in out:
            if k in idx:
                ent.append((0, idx[k], j, v))
            else:
                ent.append((1, ext.setdefault(k, len(ext)), j, v))
    B0 = np.zeros((n, n), complex)
    B1 = np.zeros((len(ext), n), complex)
    for w, i, j, v in ent:
        (B0 if w == 0 else B1)[i, j] += v
    V = null(B1)
    while V.shape[1] > 0:
        W = B0 @ V
        N = null(W - V @ (V.conj().T @ W))
        if N.shape[1] == V.shape[1]:
            break
        V = V @ N
        if V.shape[1]:
            V, _ = np.linalg.qr(V)
    if V.shape[1] == 0:
        return []
    ev = np.linalg.eigvals(V.conj().T @ B0 @ V)
    return sorted(float(e.real) for e in ev if abs(e.imag) < 1e-7)


def zeros_f(A, f, lam=1.0, slack=Fr(1), cosets=None):
    ku, ks = extremes(A, f)
    G = box(A, ku, ks, slack, cosets)
    res = []
    for eps in (1, -1):
        for E in energies_f(A, f, lam, eps, G):
            res.append((eps, E))
    return res


def translate(f, al):
    """f(x + al), al rational."""
    return {k: complex(c) * np.exp(2j * np.pi * float((k[0] * al[0] + k[1] * al[1]) % 1)) for k, c in f.items()}


def theorem2(A, w):
    """Potential of Theorem 2 of the paper for the row vector w, from the Fourier side:
    U_m(cos y) = sum_{j=0}^m e^{i(m-2j)y}, U_{-m-2} = -U_m, theta_0 = 2 pi w x, theta_1 = 2 pi w A x."""
    t = A.t
    w1 = A.fwd(w)

    def cheb(m):
        if m >= 0:
            return {m - 2 * j: 1 for j in range(m + 1)}
        if m == -1:
            return {}
        return {k: -c for k, c in cheb(-m - 2).items()}

    f = {}
    for j, c in cheb(t - 2).items():
        for l, d in cheb(t).items():
            # e^{i j (th0+th1)/2} e^{i l (th0-th1)/2}
            p, q = (j + l) // 2, (j - l) // 2
            assert (j + l) % 2 == 0
            k = (p * w[0] + q * w1[0], p * w[1] + q * w1[1])
            f[k] = f.get(k, 0) + Fr(c * d)
    f[(0, 0)] = f.get((0, 0), 0) - 1
    return {k: c for k, c in f.items() if c != 0}
