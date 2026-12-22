"""Direct discrepancy computation, d = 2: how small can sup_x |sum chi_j h_j(x)| be made?
Cells, clusters and h_j as in sign_lemma.py (good cells only).  Signs by local search (single flips) on the potential
sum_r cosh(lambda v_r), v = value at the points of a net with spacing 1/2 of the cell side; lambda is increased in
steps.  The sup is then measured on an independent fine grid and divided by D q^{1/2}, q = S M^{1/2}."""
import sys, time
import numpy as np
from partition_s2 import pairs
import sign_lemma as sl


def search(A, chi, lams):
    for lam in lams:
        Cn, Sn = np.cosh(2 * lam * A) - 1, np.sinh(2 * lam * A)
        V = A @ chi
        while True:
            cv, sv = np.cosh(lam * V), np.sinh(lam * V)
            G = cv @ Cn - chi * (sv @ Sn)
            j = int(np.argmin(G))
            if G[j] >= -1e-9 * cv.sum():
                break
            V -= 2 * chi[j] * A[:, j]
            chi[j] = -chi[j]
    return chi


def main(Ms, S, seeds):
    for M in Ms:
        D = M ** -0.5
        norm = D * np.sqrt(S * M ** 0.5)
        fine = sl.halfsphere(min(300000, max(40000, 60 * M)))
        res = []
        for s in range(seeds):
            rng = np.random.default_rng(100 * s + 7)
            t = time.time()
            Y, yc, good, idx = pairs(M, S, sl.L, rng)
            Y = Y[good[idx]]
            side = np.sqrt(4 * np.pi / M)
            X = sl.halfsphere(int(np.ceil(2 * np.pi / (side * 0.5) ** 2 * 1.15)))
            A = sl.hmatrix(X, Y).toarray() / norm
            best = None
            for r in range(3):
                chi = search(A, rng.choice([-1.0, 1.0], A.shape[1]), (3, 6, 12, 24, 40))
                v = np.abs(A @ chi).max()
                if best is None or v < best[0]:
                    best = (v, chi.copy())
            R = rng.choice([-1.0, 1.0], (A.shape[1], 20))
            supc, supr = 0, np.zeros(20)
            for a in range(0, len(fine), 20000):
                H = sl.hmatrix(fine[a:a + 20000], Y)
                supc = max(supc, np.abs(H @ best[1]).max() / norm)
                supr = np.maximum(supr, np.abs(H @ R).max(0) / norm)
            rms = np.sqrt((A ** 2).sum(1).max())
            res.append((supc, supr.mean()))
            print(f'M={M:5d} S={S} seed={s} variables={A.shape[1]} net={len(X)}  max row norm/(D sqrt q)={rms:.3f}  '
                  f'searched: net {best[0]:.3f} sup {supc:.3f}   random signs: mean sup {supr.mean():.3f}  [{time.time()-t:.0f}s]', flush=True)
        r = np.array(res).mean(0)
        print(f'   M={M:5d} S={S}: mean searched {r[0]:.3f}  mean random {r[1]:.3f}  random/sqrt(log M) {r[1]/np.sqrt(np.log(M)):.3f}', flush=True)


if __name__ == '__main__':
    main([int(v) for v in sys.argv[1].split(',')], int(sys.argv[2]), int(sys.argv[3]))
