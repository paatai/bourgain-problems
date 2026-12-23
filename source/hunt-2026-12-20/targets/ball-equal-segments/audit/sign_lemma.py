"""Direct discrepancy computation for d = 2 (n = 3): the Sign Lemma for real cells.
For M cells of partition_s2.py take S pairs of clusters with exact barycentre (L points each), form
h_j(x) = L^{-1} sum_i (|<x,y_i>| - |<x,y_i'>|) and look for signs with small sup_x |sum chi_j h_j(x)|.
Signs: (r) random; (c) partial colouring in stages as in Step 3: rows = values on a net N_0 and differences
N_1-N_0, N_2-N_1; stage k solves max <g,delta> subject to |<A_r,delta>| <= c_r |A_r|, x+delta in [-1,1]^J
(a vertex of this polytope has all but #tight rows coordinates at +-1), with
c_r^2 = c0^2 (1 + log(1/K) + i).  This is the polytope of the Lovett-Meka lemma, solved by an LP.
Printed: sup over a fine grid divided by D q^{1/2} = D (S M^{1/2})^{1/2}."""
import sys, time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from partition_s2 import pairs

L = 8
BAD = False


def halfsphere(n):
    i = np.arange(n) + 0.5
    z = i / n
    f = np.pi * (1 + 5 ** 0.5) * i
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(f), r * np.sin(f), z], 1)


def hmatrix(X, Y):
    n = len(Y)
    out = []
    P = Y.reshape(-1, 3).T
    for a in range(0, len(X), 1024):
        V = np.abs(X[a:a + 1024] @ P).reshape(-1, n, 2, L).mean(-1)
        H = V[:, :, 0] - V[:, :, 1]
        H[np.abs(H) < 1e-13] = 0
        out.append(sp.csr_matrix(H))
    return sp.vstack(out).tocsr()


def rows(M, Y, levels):
    side = np.sqrt(4 * np.pi / M)
    A, lev, Xp, Hp = [], [], None, None
    for i in range(levels):
        X = halfsphere(int(np.ceil(2 * np.pi / (side * 2.0 ** -i) ** 2 * 1.15)))
        H = hmatrix(X, Y)
        if i == 0:
            A.append(H)
        else:
            T = cKDTree(np.vstack([Xp, -Xp]))                # h(-x) = h(x)
            near = T.query(X)[1] % len(Xp)
            A.append(H - Hp[near])
        lev += [i] * len(X)
        Xp, Hp = X, H
    return sp.vstack(A).tocsr(), np.array(lev)


def colour(A, lev, rng, c0):
    n = A.shape[1]
    x = np.zeros(n)
    stages = []
    while True:
        J = np.flatnonzero(np.abs(x) < 1 - 1e-7)
        if len(J) == 0:
            return np.sign(x), stages
        K = len(J) / n
        B = A[:, J]
        nr = np.sqrt(np.asarray(B.multiply(B).sum(1)).ravel())
        keep = np.flatnonzero(nr > 1e-12)
        B, nr2 = B[keep], nr[keep]
        cr = c0 * np.sqrt(1 + np.log(1 / K) + lev[keep]) * nr2
        l1 = np.asarray(abs(B) @ (1 + np.abs(x[J]))).ravel()
        need = l1 > cr                                      # rows that can be violated at all
        B, cr = B[need], cr[need]
        g = rng.standard_normal(len(J))
        res = linprog(-g, A_ub=sp.vstack([B, -B]), b_ub=np.concatenate([cr, cr]),
                      bounds=np.stack([-1 - x[J], 1 - x[J]], 1), method='highs')
        x[J] = np.clip(x[J] + res.x, -1, 1)
        x[np.abs(x) > 1 - 1e-7] = np.sign(x[np.abs(x) > 1 - 1e-7])
        left = (np.abs(x[J]) < 1).sum()
        stages.append((len(J), left))
        if left > len(J) / 2:
            c0 *= 1.3                                       # half of the coordinates must be frozen


def main(Ms, S, seeds, levels, c0):
    for M in Ms:
        D = M ** -0.5
        norm = D * np.sqrt(S * M ** 0.5)
        fine = halfsphere(min(400000, max(40000, 60 * M)))
        for s in range(seeds):
            rng = np.random.default_rng(100 * s + 7)
            t = time.time()
            Y, yc, good, idx = pairs(M, S, L, rng)
            if not BAD:
                Y = Y[good[idx]]                            # main term only: leave the O(1) polar cells out
            A, lev = rows(M, Y, levels)
            chi, stages = colour(A, lev, rng, c0)
            R = rng.choice([-1.0, 1.0], (len(chi), 20))
            supc, supr = 0, np.zeros(20)
            for a in range(0, len(fine), 20000):
                H = hmatrix(fine[a:a + 20000], Y)
                supc = max(supc, np.abs(H @ chi).max())
                supr = np.maximum(supr, np.abs(H @ R).max(0))
            print(f'M={M:5d} S={S} seed={s} rows={A.shape[0]:6d} stages={stages}  '
                  f'coloured {supc / norm:.3f}  random mean {supr.mean() / norm:.3f} min {supr.min() / norm:.3f}  [{time.time() - t:.0f}s]', flush=True)


if __name__ == '__main__':
    a = sys.argv
    BAD = len(a) > 6 and a[6] == 'bad'
    main([int(v) for v in a[1].split(',')], int(a[2]), int(a[3]), int(a[4]), float(a[5]))
