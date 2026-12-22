# Sanity check (not a proof) of the key inequality
#   ||A_N f - A_{RN} f||^2 <= 20 (||A_N f||^2 - ||A_{RN} f||^2)   in L^2(exp(-pi x^2) dx),
# for f with nonnegative Fourier coefficients, using exact Gram sums
#   <V_n f, V_m f> = sum_{k,l} c_k c_l exp(-pi (k th^n - l th^m)^2).
import numpy as np
rng = np.random.default_rng(1)
def gram(c, ks, th, M):
    lam = th ** np.arange(1, M + 1)
    G = np.zeros((M, M))
    for i in range(M):
        for j in range(i, M):
            D = np.subtract.outer(ks * lam[i], ks * lam[j])
            G[i, j] = G[j, i] = (np.outer(c, c) * np.exp(-np.pi * D ** 2)).sum()
    return G
worst = 0.0
bad = 0
for trial in range(400):
    th = rng.choice([1.05, 1.3, 1.5, 2.0, np.sqrt(2), np.e, 1 + rng.random() * 2, 2 + 1e-6])
    K = int(rng.integers(3, 60))
    ks = np.concatenate([np.arange(-K, 0), np.arange(1, K + 1)])
    kind = rng.integers(4)
    if kind == 0:
        c = rng.random(len(ks))
    elif kind == 1:
        c = (rng.random(len(ks)) < 0.1).astype(float) * rng.random(len(ks)) + 1e-9
    elif kind == 2:
        c = 1.0 / np.abs(ks) ** 0.5
    else:
        c = np.zeros(len(ks)); c[np.isin(ks, [1, 2, 4, 8, 16, 32])] = 1.0; c += 1e-9
    N = int(rng.integers(1, 9)); R = int(rng.integers(2, 9))
    M = N * R
    G = gram(c, ks, th, M)
    def norm2(n):
        return G[:n, :n].sum() / n ** 2
    aN, aRN = norm2(N), norm2(M)
    v = np.zeros(M); v[:N] = 1.0 / N; u = np.full(M, 1.0 / M)
    diff = (v - u) @ G @ (v - u)
    if aRN > aN + 1e-9 * aN:
        bad += 1
    ratio = diff / max(aN - aRN, 1e-15)
    if aN - aRN > 1e-10 * aN:
        worst = max(worst, ratio)
    elif diff > 1e-9 * aN:
        bad += 1
print("violations:", bad, " worst ratio ||A_N-A_RN||^2/(||A_N||^2-||A_RN||^2) =", worst)
