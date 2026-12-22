"""Audit experiment on Theorems B and D(a) (floating point).

In the Figotin-Pastur coordinates Q = (rho_{g~+}^{-1} + rho_{g~-}^{-1})/2, g~+- = rot(kappa) exp(+-lam M).
norm(l) = norm of Q^l on pi-periodic functions with spectrum in N <= n <= 4N (P_l differs from Q^l by O(l*lam)
after the change of coordinates).  Two readings:
  * N = lam^-p, p and l fixed, lam -> 0: Theorem D(a) says that norm(l) -> 1;
  * lam fixed, N growing: Theorem B says that norm(l) becomes small for l about lam^-tau.
One core.
"""
import sys
import time

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, eigsh

T0 = time.time()


def band(E, lam, N, lmax):
    kap = np.arccos(E / 2)
    M = np.array([[np.cos(kap)], [-np.sin(kap)]]) @ np.array([[1, np.cos(kap) / np.sin(kap)]])
    nrm = 1 / np.sin(kap)
    lo = max(1, int(N * (1 - 2.2 * lam * nrm) ** (lmax) / 2) - 60)
    hi = int(4 * N * (1 + 2.2 * lam * nrm) ** (lmax) / 2) + 60
    ks = np.arange(lo, hi + 1)                      # n = 2k
    m = len(ks)
    b = int(1.15 * lam * nrm * 2 * hi / 1.0 + 12 * hi ** (1 / 3) + 30)
    G = 1
    while G < 2 * (2 * hi + 2 * b) * 1.3 + 256:
        G *= 2
    th = np.pi * np.arange(G) / G                   # pi-periodic functions: e^{2ik theta}
    rows, cols, vals = [], [], []
    data = []
    for sg in (1, -1):
        h = np.eye(2) + sg * lam * M
        x = h[0, 0] * np.cos(th) + h[0, 1] * np.sin(th)
        y = h[1, 0] * np.cos(th) + h[1, 1] * np.sin(th)
        data.append((np.angle((x + 1j * y) * np.exp(-1j * th)), np.hypot(x, y)))
    leak = 0.0
    for j, k in enumerate(ks):
        F = sum(np.fft.fft(np.exp(2j * k * dt) / r) for dt, r in data) / (2 * G)
        q = np.arange(max(-b, -j), min(b, m - 1 - j) + 1)
        rows.append(j + q)
        cols.append(np.full(len(q), j))
        vals.append(F[q % G] * np.exp(2j * k * kap))
        if j % 300 == 0:
            leak = max(leak, np.sum(np.abs(F) ** 2) - np.sum(np.abs(F[np.arange(-b, b + 1) % G]) ** 2))
    A = csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(m, m))
    win = (2 * ks >= N) & (2 * ks <= 4 * N)
    return A, win, leak


def norms(A, win, ls, tol=1e-4):
    AH = A.conj().T.tocsr()
    idx = np.nonzero(win)[0]
    out = []
    for l in ls:
        def mv(x):
            y = np.zeros(A.shape[0], complex)
            y[idx] = np.ravel(x)
            for _ in range(l):
                y = A @ y
            for _ in range(l):
                y = AH @ y
            return y[idx]
        op = LinearOperator((len(idx), len(idx)), matvec=mv, dtype=complex)
        v0 = np.random.default_rng(1).normal(size=len(idx)) + 0j
        w = eigsh(op, k=1, which="LA", return_eigenvectors=False, v0=v0, tol=tol, maxiter=400)
        out.append(float(np.sqrt(w[0])))
    return out


if __name__ == "__main__":
    ls = (2, 4, 8)
    PART1 = "part2" not in sys.argv
    print("free semigroup bound (l+1) 2^(-l/2):", [round((l + 1) * 2 ** (-l / 2), 3) for l in ls])
    print("norm of Q^l on N<=n<=4N, l = 2, 4, 8")
    for p in (1.5, 2.0) if PART1 else ():
        for E in (0.0, 1.0, 0.5):
            for lam in (0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625):
                N = int(round(lam ** (-p)))
                if N < 8 or 4 * N > 14000:
                    continue
                A, win, leak = band(E, lam, N, max(ls))
                r = norms(A, win, ls)
                print(f"p={p} E={E} lam={lam} N={N}: " + " ".join(f"{x:.4f}" for x in r) + f"  leak {leak:.0e} [{time.time()-T0:.0f}s]", flush=True)
                if time.time() - T0 > 700:
                    break
    print("lam fixed, N growing, l = 4, 8 (tolerance 1e-3)")
    for E, lam in ((1.0, 0.1), (0.0, 0.1), (0.5, 0.1)):
        for N in (50, 200, 800):
            if time.time() - T0 > 1100:
                sys.exit()
            A, win, leak = band(E, lam, N, 8)
            r = norms(A, win, (4, 8), 1e-3)
            print(f"E={E} lam={lam} N={N}: " + " ".join(f"{x:.4f}" for x in r) + f"  leak {leak:.0e} [{time.time()-T0:.0f}s]", flush=True)
