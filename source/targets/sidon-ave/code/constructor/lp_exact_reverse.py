#!/usr/bin/env python3
"""
CONSTRUCTOR: exact reverse-domination constant of small stopped-walk block systems by linear programming
(CONSTRUCTOR.md, Lemma R (reduction) and Section 7 numerics).  Tag: NUMERICAL (floating-point LP, HiGHS).

For a real orthonormal system (phi_j) on a finite probability space (Omega, mu), the best constant K(Phi) in
    E || sum_j r_j x_j ||  <=  K  int || sum_j phi_j x_j || dmu     (all normed X, all x_j)
equals (Lemma R)
    min  max_omega  2^{-n} sum_eps |k(eps, omega)|
    s.t. sum_omega mu(omega) k(eps, omega) phi_j(omega) = eps_j   for all eps in {-1,1}^n, j <= n.
K_+(Phi) is the same minimum over k >= 0 (positive kernels).  We also report the lower bound given by the
Theorem A test vectors x_{R,k} = p_k e_R in l_inf^m and the best positive Riesz-product kernel of Theorem B.
"""
import itertools
import sys
import time
from math import sqrt

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, csr_matrix


def block_system(L, Tint, m):
    """Atoms: all omega in {-1,1}^{mL} (uniform). Returns phi (atoms x n), p (len L), S_L per block."""
    blocks = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=float)
    # single block f and p
    N1 = blocks.shape[0]
    F1 = np.zeros((N1, L))
    S = np.zeros(N1)
    for k in range(L):
        a = (np.abs(S) <= Tint).astype(float)
        F1[:, k] = blocks[:, k] * a
        S = S + F1[:, k]
    p = np.sqrt((F1 ** 2).mean(axis=0))
    Phi1 = F1 / p
    S1 = S.copy()
    # m independent blocks: atoms = product
    idx = np.array(list(itertools.product(range(N1), repeat=m)))
    Phi = np.concatenate([Phi1[idx[:, R]] for R in range(m)], axis=1)
    SL = np.stack([S1[idx[:, R]] for R in range(m)], axis=1)
    return Phi, p, SL


def solve_lp(Phi, positive=False):
    A, n = Phi.shape  # atoms, functions
    E = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
    NE = E.shape[0]
    mu = 1.0 / A
    nk = NE * A  # variable k(e, w) at index e*A + w
    # equality: for each (e, j): sum_w mu phi[w, j] k(e, w) = E[e, j]
    rows, cols, vals = [], [], []
    for e in range(NE):
        for j in range(n):
            r = e * n + j
            rows.extend([r] * A)
            cols.extend(range(e * A, e * A + A))
            vals.extend(mu * Phi[:, j])
    Aeq_k = coo_matrix((vals, (rows, cols)), shape=(NE * n, nk)).tocsr()
    beq = E.reshape(-1)
    # inequality: for each w: (1/NE) sum_e |k(e,w)| - t <= 0
    rows_i = np.repeat(np.arange(A), NE)
    cols_i = (np.arange(NE)[None, :] * A + np.arange(A)[:, None]).reshape(-1)
    Ain_k = coo_matrix((np.full(A * NE, 1.0 / NE), (rows_i, cols_i)), shape=(A, nk)).tocsr()
    tcol = csr_matrix(-np.ones((A, 1)))
    if positive:
        Aeq = hstack([Aeq_k, csr_matrix((NE * n, 1))]).tocsr()
        Aub = hstack([Ain_k, tcol]).tocsr()
        c = np.zeros(nk + 1)
        c[-1] = 1.0
        bounds = [(0, None)] * nk + [(0, None)]
    else:
        Aeq = hstack([Aeq_k, -Aeq_k, csr_matrix((NE * n, 1))]).tocsr()
        Aub = hstack([Ain_k, Ain_k, tcol]).tocsr()
        c = np.zeros(2 * nk + 1)
        c[-1] = 1.0
        bounds = [(0, None)] * (2 * nk) + [(0, None)]
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(A), A_eq=Aeq, b_eq=beq, bounds=bounds, method="highs")
    assert res.status == 0, res.message
    return res.fun


def theoremA_ratio(Phi, p, SL, L, m):
    n = Phi.shape[1]
    E = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
    rad = np.mean(np.max(np.abs(np.stack([E[:, R * L:(R + 1) * L] @ p for R in range(m)], axis=1)), axis=1))
    phi = np.mean(np.max(np.abs(SL), axis=1))
    return rad / phi


def riesz_kernel_K(L, Tint, p):
    """Smallest K for which the positive Riesz-product kernel of Theorem B is feasible (all sign prefixes)."""
    def feasible(K):
        n = 2 * Tint + 3
        off = Tint + 1
        act = np.abs(np.arange(n) - off) <= Tint
        Q = np.zeros((1, n))
        Q[0, off] = 1.0
        for i in range(L):
            Qv = Q[:, act].sum(axis=1)
            c = p[i] / (K * Qv)
            if np.any(c > 1.0):
                return False
            newQ = []
            for s in (1.0, -1.0):
                A = np.zeros_like(Q)
                A[:, ~act] = Q[:, ~act]
                Qa = np.where(act[None, :], Q, 0.0)
                A[:, 1:] += (0.5 * (1 + s * c))[:, None] * Qa[:, :-1]
                A[:, :-1] += (0.5 * (1 - s * c))[:, None] * Qa[:, 1:]
                newQ.append(A)
            Q = np.concatenate(newQ, axis=0)
        return True
    lo, hi = 1e-3, 64.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if feasible(mid):
            hi = mid
        else:
            lo = mid
    return hi


def main():
    configs = [(3, 1, 1), (4, 1, 1), (5, 1, 1), (6, 1, 1), (6, 4, 1), (3, 1, 2), (4, 1, 2)]
    print(" L Tint m   n   p_k^2                    K(Phi) LP    K_+(Phi) LP   Riesz-kernel K   ThmA-vector ratio")
    for (L, Tint, m) in configs:
        t0 = time.time()
        Phi, p, SL = block_system(L, Tint, m)
        G = Phi.T @ Phi / Phi.shape[0]
        assert np.allclose(G, np.eye(Phi.shape[1]))
        K = solve_lp(Phi, positive=False)
        Kp = solve_lp(Phi, positive=True)
        Kr = riesz_kernel_K(L, Tint, p)
        ra = theoremA_ratio(Phi, p, SL, L, m)
        print("%2d  %2d  %d  %2d   %-24s  %9.5f    %9.5f     %9.5f        %9.5f   (%.0fs)" % (
            L, Tint, m, Phi.shape[1], np.round(p ** 2, 4).tolist(), K, Kp, Kr, ra, time.time() - t0), flush=True)
        assert K <= Kp + 1e-7 and Kp <= Kr + 1e-6 and ra <= K + 1e-7
    return 0


if __name__ == "__main__":
    sys.exit(main())
