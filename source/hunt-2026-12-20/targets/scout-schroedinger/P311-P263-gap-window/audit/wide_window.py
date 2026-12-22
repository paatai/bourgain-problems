"""Audit experiment on Corollary A' = Theorem 1 of the paper (floating point): the sum over many dyadic blocks.

D2(s; N1, N2) = min ( |f-rho_u f|^2 + |f-rho_v f|^2 ) / |f|^2 over f with spectrum in N1 <= n <= N2, n even.
gap_scan.py looks at one block [N, 4N].  Here the window [N1, N2] contains up to 9 blocks.
Proposition 9 of the paper says that the sum over the blocks costs at most a power of log N2.
An almost invariant function that is spread over many scales would show up as a decay in the number of blocks.
Method: banded Cholesky and Lanczos on the inverse, as in gap_scan.py.  One core.
"""
import sys
import time

import numpy as np
from scipy.linalg import cho_solve_banded, cholesky_banded
from scipy.sparse.linalg import LinearOperator, eigsh

T0 = time.time()


def band_matrix(s, N1, N2):
    ns = np.arange(N1 + (N1 % 2), N2 + 1, 2)
    m = len(ns)
    nm = ns[-1]
    M = 1
    while M < 2.6 * nm * (1 + s) + 512:
        M *= 2
    M //= 2                                            # pi-periodic functions: half of the circle is enough
    th = np.pi * np.arange(M) / M
    b = min(int(0.5 * s * nm * (1 + s) + 6 * nm ** (1 / 3) + 30), m - 1)
    ab = np.zeros((b + 1, m), complex)
    leak = 0.0
    for a11, a12, a21, a22 in ((1, -s, 0, 1), (1, 0, -s, 1)):
        x = a11 * np.cos(th) + a12 * np.sin(th)
        y = a21 * np.cos(th) + a22 * np.sin(th)
        dt = np.angle((x + 1j * y) * np.exp(-1j * th))
        r = np.hypot(x, y)
        for j, n in enumerate(ns):
            F = np.fft.fft(np.exp(1j * n * dt) / r) / M   # F[q]: coefficient of e_{n+2q}
            q = np.arange(0, min(b, m - 1 - j) + 1)
            ab[q, j] -= F[q]
            k = np.arange(0, min(b, j) + 1)
            ab[k, j - k] -= np.conj(F[(-k) % M])
            if j % 500 == 0:
                inside = np.sum(np.abs(F[np.arange(-b, b + 1) % M]) ** 2)
                leak = max(leak, abs(np.sum(np.abs(F) ** 2) - inside))
    ab[0] = ab[0].real + 4.0
    return ns, ab, leak


def smallest(ab):
    c = cholesky_banded(ab, lower=True)
    m = ab.shape[1]
    op = LinearOperator((m, m), matvec=lambda x: cho_solve_banded((c, True), x), dtype=complex)
    v0 = np.random.default_rng(0).normal(size=m) + 0j
    w, v = eigsh(op, k=1, which="LM", v0=v0, tol=1e-6)
    return 1 / w[0].real, v[:, 0]


if __name__ == "__main__":
    ns, ab, leak = band_matrix(0.1, 1024, 4096)
    print("check with gap_scan.py, s=0.1, [1024,4096]: 0.4421; here %.4f" % smallest(ab)[0], flush=True)
    for s, N1, jmax in ((0.4, 50, 8), (0.2, 50, 8), (0.1, 100, 7), (0.05, 400, 5)):
        ns, ab, leak = band_matrix(s, N1, N1 * 2 ** jmax)
        row = []
        for j in range(2, jmax + 1):
            m = int(np.sum(ns <= N1 * 2 ** j))
            d, v = smallest(ab[:, :m])
            p = np.abs(v) ** 2
            med = ns[np.searchsorted(np.cumsum(p), 0.5)]
            row.append("%d:%.4f(%d)" % (N1 * 2 ** j, d, med))
        # the best value of a single block [N, 4N] inside the window, for comparison
        single = []
        for i in range(0, jmax - 1):
            lo = int(np.sum(ns < N1 * 2 ** i))
            hi = int(np.sum(ns <= N1 * 2 ** (i + 2)))
            single.append("%.4f" % smallest(ab[:, lo:hi])[0])
        print("s=%g N1=%d: N2:D2(median frequency of the minimizer): %s" % (s, N1, "  ".join(row)))
        print("      single blocks [N,4N], N = N1*2^i: %s   leak %.0e [%ds]" % ("  ".join(single), leak, time.time() - T0), flush=True)
        if time.time() - T0 > 900:
            sys.exit("time limit")
