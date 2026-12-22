"""Direct look at (*) for n = 3: N = L M points of equal weight 1/N, one cluster with exact barycentre in every good
cell, one point repeated L times in every bad cell (as at the end of Step 2).  For every cell R candidate clusters are
drawn and one of them is chosen: at random, or by coordinate descent on sum_x cosh(lambda err(x)).
Printed: sup_x |N^{-1} sum |<x,z_j>| - 1/2| * M^{5/4} (measured on an independent fine grid) and the same with N."""
import sys, time
import numpy as np
from partition_s2 import partition, cluster, point
import sign_lemma as sl

L, R = 8, 12


def run(M, seed):
    rng = np.random.default_rng(seed)
    phi0, u, z0, w, good = partition(M)
    C = np.zeros((M, R, L, 3))
    for p in range(M):
        for r in range(R):
            if good[p]:
                C[p, r] = cluster((phi0[p], u[p], z0[p], w[p]), L, rng)
            else:
                t = rng.uniform(-1, 1, 2)
                C[p, r] = point(phi0[p] + u[p] * t[0], z0[p] + w[p] * t[1])
    side = np.sqrt(4 * np.pi / M)
    X = sl.halfsphere(int(np.ceil(2 * np.pi / (side * 0.5) ** 2 * 1.15)))
    V = np.zeros((len(X), M, R), np.float32)
    for a in range(0, len(X), 256):
        V[a:a + 256] = np.abs(X[a:a + 256] @ C.reshape(-1, 3).T).reshape(-1, M, R, L).mean(-1)
    scale = M ** 1.25 / M                                  # err * M^{5/4}, err = (1/M) sum_p V - 1/2
    fine = sl.halfsphere(min(200000, max(40000, 60 * M)))

    def sup(c):
        P = C[np.arange(M), c].reshape(-1, 3)
        return max(np.abs(np.abs(fine[a:a + 4000] @ P.T).mean(1) - 0.5).max() for a in range(0, len(fine), 4000)) * M ** 1.25
    c = rng.integers(0, R, M)
    e0 = np.mean([sup(rng.integers(0, R, M)) for _ in range(5)])
    err = (V[:, np.arange(M), c].astype(float).sum(1) - 0.5 * M) * scale
    for lam in (2, 4, 8, 16, 30, 50):
        for sweep in range(12):
            ch = 0
            for p in rng.permutation(M):
                T = err[:, None] + (V[:, p, :] - V[:, p, c[p]][:, None]) * scale
                k = int(np.argmin(np.cosh(lam * T).sum(0)))
                if k != c[p]:
                    err = T[:, k]
                    c[p] = k
                    ch += 1
            if ch == 0:
                break
    e1 = sup(c)
    return e0, np.abs(err).max(), e1


for M in [int(v) for v in sys.argv[1].split(',')]:
    t = time.time()
    r = np.array([run(M, s) for s in (1, 2)]).mean(0)
    print(f'M={M:5d} N={L*M:6d}: err*M^(5/4): random choice {r[0]:.3f} (/sqrt(log M) {r[0]/np.sqrt(np.log(M)):.3f})   '
          f'optimised: net {r[1]:.3f}, fine grid {r[2]:.3f};  err*N^(5/4) = {r[2]*L**1.25:.2f}   [{time.time()-t:.0f}s]', flush=True)
