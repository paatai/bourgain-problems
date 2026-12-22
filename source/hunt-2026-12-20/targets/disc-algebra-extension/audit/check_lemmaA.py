"""Referee check of Lemma A.

(1) Exhaustive: for small (n, N) all 2^m - 1 subsets F, exact supremum over all weights.
    For fixed budget sigma = sum c_s / N and 0 <= c_s <= 1 the map c -> lambda_max(sum c_s g_s g_s^*) is convex, so its maximum
    over {0<=c<=1, sum c = sigma N} is attained at an extreme point: a 0/1 vector with at most one fractional entry.  Hence
    sup_c lambda_max(c)/(max c + sum c /N) is controlled by subsets; we also test random weights directly.
(2) Larger (n, N): alternating maximisation over (h, F) with many starts, to see whether the constant grows with N (it must not)
    and how it grows with n (at most like log n).
"""
import itertools
import sys
import time
import numpy as np

rng = np.random.default_rng(20261222)


def rows(n, N):
    G = (rng.standard_normal((n * N, N)) + 1j * rng.standard_normal((n * N, N))) / np.sqrt(2)
    return G / np.linalg.norm(G, axis=1, keepdims=True)


def exhaustive(n, N):
    m = n * N
    G = rows(n, N)
    P = np.einsum("sa,sb->sab", G.conj(), G)       # rank one matrices, <h,g_s> = sum h_a conj(g_sa)
    best = np.zeros(m + 1)
    masks = np.arange(1, 2 ** m, dtype=np.int64)
    for chunk in np.array_split(masks, max(1, len(masks) // 20000)):
        bits = ((chunk[:, None] >> np.arange(m)) & 1).astype(float)
        A = np.tensordot(bits, P, axes=(1, 0))
        lam = np.linalg.eigvalsh(A)[:, -1]
        k = bits.sum(1).astype(int)
        np.maximum.at(best, k, lam)
    ratio = best[1:] / (1 + np.arange(1, m + 1) / N)
    # random weights
    w = 0
    for _ in range(4000):
        c = rng.random(m) ** rng.choice([0.2, 1, 3, 10])
        c /= c.max()
        w = max(w, np.linalg.eigvalsh(np.tensordot(c, P, axes=(0, 0)))[-1] / (1 + c.sum() / N))
    L = 16 * np.log(2 * np.e * n) + 96
    print(f"exhaustive n={n} N={N} m={m}: max_F lambda_max/(1+|F|/N) = {ratio.max():.3f} at |F|={ratio.argmax()+1}; "
          f"random weights {w:.3f}; L_n={L:.1f}")
    sys.stdout.flush()


def search(n, N, starts=12, iters=80):
    G = rows(n, N)
    m = n * N
    best = (0, 0)
    for k in sorted({1, max(1, N // 8), N // 4, N // 2, N, 2 * N, 4 * N, 8 * N, m}):
        if k > m:
            continue
        v = 0
        for _ in range(starts):
            h = rng.standard_normal(N) + 1j * rng.standard_normal(N)
            if rng.random() < 0.5:                      # start from a small cluster
                h = G[rng.integers(m)].conj() * 0 + G[rng.integers(m)]
            old = 0
            for _ in range(iters):
                val = np.abs(G.conj() @ h) ** 2
                F = np.argpartition(-val, k - 1)[:k]
                A = G[F].T @ G[F].conj()                 # sum g g^* acting on h
                lam, V = np.linalg.eigh(A)
                h = V[:, -1]
                if lam[-1] <= old * (1 + 1e-7):
                    break
                old = lam[-1]
            v = max(v, old)
        best = max(best, (v / (1 + k / N), k))
    return best


if __name__ == "__main__":
    t = time.time()
    for n, N in ((2, 3), (2, 5), (2, 8), (3, 4), (3, 6), (4, 4), (6, 3), (9, 2)):
        exhaustive(n, N)
    print("time", round(time.time() - t))
    print("dependence on N (n fixed), alternating search:")
    for n in (4, 16):
        for N in (15, 30, 60, 120, 240):
            r = search(n, N, starts=8)
            print(f"  n={n} N={N}: {r[0]:.3f} at |F|={r[1]} (L_n={16*np.log(2*np.e*n)+96:.0f})")
            sys.stdout.flush()
    print("dependence on n (N = 30):")
    for n in (2, 4, 8, 16, 32, 64, 128, 256, 512):
        r = search(n, 30, starts=8)
        print(f"  n={n}: {r[0]:.3f} at |F|={r[1]}, ratio to 1+log n: {r[0]/(1+np.log(n)):.3f}")
        sys.stdout.flush()
    print("time", round(time.time() - t))
