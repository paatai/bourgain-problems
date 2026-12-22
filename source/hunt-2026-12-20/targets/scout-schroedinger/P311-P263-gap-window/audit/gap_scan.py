"""Audit experiment on Theorems A and D(b) (floating point).

For u=[[1,s],[0,1]], v=[[1,0],[s,1]]:  D2(s,N) = min ( |f-rho_u f|^2 + |f-rho_v f|^2 ) / |f|^2 over f with spectrum in N<=n<=4N, n even.
(The coupling between n > 0 and n < 0 is negligible for these N; checked in lemma234.py for small N.)
Two readings:
  * fixed s, growing N: Theorem A says that D2 cannot be small for s^-m <= N <= exp(s^-a);
  * fixed p, N = s^-p, s -> 0: Theorem D(b) says that D2 -> 0 (slowly) for every fixed p.
Method: the matrix is banded (band about s*n), banded Cholesky plus Lanczos on the inverse.
"""
import numpy as np, sys, time
from scipy.linalg import cholesky_banded, cho_solve_banded
from scipy.sparse.linalg import eigsh, LinearOperator


def band_matrix(s, N):
    ns = np.arange(N + (N % 2), 4 * N + 1, 2); m = len(ns); nm = ns[-1]
    M = 1
    while M < 2.6 * nm * (1 + s) + 512: M *= 2
    th = 2 * np.pi * np.arange(M) / M
    b = int(0.5 * s * nm * (1 + s) + 12 * nm ** (1 / 3) * 0.5 + 30); b = min(b, m - 1)
    ab = np.zeros((b + 1, m), complex); leak = 0.0      # lower form ab[i-j, j]
    for (a11, a12, a21, a22) in ((1, -s, 0, 1), (1, 0, -s, 1)):   # inverses of u and v
        x = a11 * np.cos(th) + a12 * np.sin(th); y = a21 * np.cos(th) + a22 * np.sin(th)
        dt = np.angle((x + 1j * y) * np.exp(-1j * th)); r = np.hypot(x, y)
        for j, n in enumerate(ns):
            F = np.fft.fft(np.exp(1j * n * dt) / r) / M            # coefficient of e_{n+q} is F[q]
            q = 2 * np.arange(0, b + 1); q = q[: m - j]
            ab[: len(q), j] -= F[q % M] + 0  # <rho e_n, e_{n+q}>
            # hermitian conjugate part: conj(<rho e_{n+q}, e_n>) is added below through the negative side
            k = np.arange(0, min(b, j) + 1)                        # rows i=j-k, that is e_{n-2k}
            ab[k, j - k] -= np.conj(F[(-2 * k) % M])
            if j % 500 == 0: leak = max(leak, np.sqrt(max(0.0, np.sum(np.abs(F) ** 2) - np.sum(np.abs(F[(2 * np.arange(-b, b + 1)) % M]) ** 2))))
    ab[0] = ab[0].real + 4.0
    return ns, ab, leak


def D2(s, N):
    ns, ab, leak = band_matrix(s, N)
    c = cholesky_banded(ab, lower=True)
    op = LinearOperator((len(ns), len(ns)), matvec=lambda x: cho_solve_banded((c, True), x), dtype=complex)
    v0 = np.random.default_rng(0).normal(size=len(ns)) + 0j
    w = eigsh(op, k=1, which='LM', return_eigenvectors=False, v0=v0, tol=1e-6)
    return 1 / w[0].real, leak


if __name__ == '__main__':
    t0 = time.time()
    print("compare with the author's dense values: s=0.1: N=64 0.2532, N=1024 0.4421; here:", [round(D2(0.1, n)[0], 4) for n in (64, 1024)], flush=True)
    print("free group with the best possible gap would give 4-2*sqrt(3) =", 4 - 2 * 3 ** 0.5)
    print("fixed p, N = s^-p (rows p, columns s)")
    ss = (0.2, 0.1414, 0.1, 0.0707, 0.05, 0.0354, 0.025, 0.0177, 0.0125)
    for p in (1.0, 1.5, 2.0, 2.5, 3.0):
        row = []
        for s in ss:
            N = int(round(s ** (-p)))
            if N < 8 or 4 * N > 26000: continue
            d, l = D2(s, N); row.append(f"s={s}(N={N}):{d:.4f}")
            if time.time() - t0 > 1000: break
        print(f" p={p}: " + "  ".join(row), flush=True)
        if time.time() - t0 > 1000: break
    print("fixed s, growing N")
    for s in (0.4, 0.2, 0.1, 0.05):
        row = []
        for N in (256, 512, 1024, 2048, 4096, 6000):
            if time.time() - t0 > 1100: break
            d, l = D2(s, N); row.append(f"{N}:{d:.4f}")
        print(f" s={s}: " + "  ".join(row) + f"   (leak {l:.1e})", flush=True)
    print("seconds", round(time.time() - t0))
