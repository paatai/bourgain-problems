#!/usr/bin/env python3
"""Discrete W-norm on the torus grid (Z/N)^2 by max-flow / min-cut (one thread).

T = (-Laplace_h)^{1/2} F  (symbol sqrt(4 sin^2 + 4 sin^2), 5-point Laplacian).
norm(F) = min { max_e |Y_e| : div Y = T } = max_A |T(A)| / Per_1(A)      (Hoffman's circulation theorem),
Per_1(A) = number of boundary edges.  This is the grid version of Theorem A of the claim, with the l^1 perimeter
(Per <= Per_1 <= sqrt(2) Per).  The maximal ratio is found by Dinkelbach's iteration, so the printed value is the
ratio of an explicit test set A, and it is maximal up to the integer rounding of the capacities.
"""
import sys, time
import numpy as np
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order


def charge(F):
    N = F.shape[0]
    k = np.fft.fftfreq(N)
    s = 4 * np.sin(np.pi * k) ** 2
    lam = np.sqrt(s[:, None] + s[None, :])
    return np.real(np.fft.ifft2(lam * np.fft.fft2(F)))


def per1(A):
    return int((A != np.roll(A, 1, 0)).sum() + (A != np.roll(A, 1, 1)).sum())


def wnorm(F, scale=None, verbose=False):
    N = F.shape[0]
    T = charge(F)
    if scale is None:
        scale = min(2.0e6, 1.0e9 / np.abs(T).sum())
    Ti = np.rint(T * scale).astype(np.int64)
    Ti.flat[np.argmax(np.abs(Ti))] -= Ti.sum()
    n = N * N
    idx = np.arange(n).reshape(N, N)
    r, d = np.roll(idx, -1, 1), np.roll(idx, -1, 0)
    rows = np.concatenate([idx.ravel(), r.ravel(), idx.ravel(), d.ravel()])
    cols = np.concatenate([r.ravel(), idx.ravel(), d.ravel(), idx.ravel()])
    pos, neg = np.where(Ti.ravel() > 0)[0], np.where(Ti.ravel() < 0)[0]
    S, Z = n, n + 1
    tot = int(Ti[Ti > 0].sum())
    A = T > 0
    t = Ti[A].sum() / per1(A)
    for it in range(60):
        cap = np.full(rows.size, int(np.floor(t)), dtype=np.int64)
        R = np.concatenate([rows, np.full(pos.size, S), neg])
        C = np.concatenate([cols, pos, np.full(neg.size, Z)])
        W = np.concatenate([cap, Ti.ravel()[pos], -Ti.ravel()[neg]]).astype(np.int32)
        G = csr_matrix((W, (R, C)), shape=(n + 2, n + 2), dtype=np.int32)
        res = maximum_flow(G, S, Z)
        fl = int(res.flow[S].sum())
        if fl >= tot:
            break
        resid = (G - res.flow).tocsr()
        resid.data[resid.data < 0] = 0
        resid.eliminate_zeros()
        order = breadth_first_order(resid, S, directed=True, return_predecessors=False)
        B = np.zeros(n + 2, bool)
        B[order] = True
        B = B[:n].reshape(N, N)
        p = per1(B)
        if p == 0:
            break
        tn = Ti[B].sum() / p
        if verbose:
            print("   it", it, "ratio", tn / scale, "per", p, flush=True)
        if tn <= t * (1 + 1e-7) + 1:
            A = B if tn > t else A
            t = max(t, tn)
            break
        t, A = tn, B
    return t / scale, A


def grid(N):
    x = (np.arange(N) + 0.5) / N
    return np.meshgrid(x, x, indexing="ij")


def halfspace(N):
    X, Y = grid(N)
    return (np.abs(X - 0.5) < 0.25).astype(float)


def disc(N):
    X, Y = grid(N)
    return ((X - 0.5) ** 2 + (Y - 0.5) ** 2 < 0.3 ** 2).astype(float)


def koch(N, depth=9):
    """von Koch snowflake, circumradius 0.42; even-odd rule on the rows of the grid."""
    P = [0.5 + 0.5j + 0.42 * np.exp(2j * np.pi * (k / 3 + 0.03)) for k in (0, 2, 1)]
    pts = np.array(P + [P[0]])
    w = np.exp(1j * np.pi / 3)
    for _ in range(depth):
        a, b = pts[:-1], pts[1:]
        e = (b - a) / 3
        q = np.stack([a, a + e, a + e + e * w, a + 2 * e], 1).ravel()
        pts = np.append(q, pts[-1])
        if abs(pts[1] - pts[0]) < 0.3 / N:
            break
    M = np.zeros((N, N + 1), dtype=np.int64)
    for a, b in zip(pts[:-1], pts[1:]):
        lo, hi = min(a.imag, b.imag), max(a.imag, b.imag)
        for i in range(int(np.ceil(lo * N - 0.5)), int(np.ceil(hi * N - 0.5))):
            y = (i + 0.5) / N
            x = a.real + (b.real - a.real) * (y - a.imag) / (b.imag - a.imag)
            M[i, min(max(int(np.ceil(x * N - 0.5)), 0), N)] += 1
    return (np.cumsum(M, 1)[:, :N] % 2).astype(float)


def bump(r):
    """eta(x) = chi0(|x|) log(1/|x|), cut off inside at the grid scale by the caller."""
    c = np.clip((r - 0.5) / 0.5, 0, 1)
    chi = 1 - c * c * (3 - 2 * c)
    return np.where(r < 1, chi * np.log(1 / np.maximum(r, 1e-12)), 0.0)


def whitney(N, J, keep):
    """One logarithm in the cubes of the Whitney layers j = 1..J at the line x = 1/2 that keep(j, i) selects."""
    X, Y = grid(N)
    F = np.zeros((N, N))
    h = 1.0 / N
    for j in range(2, J + 2):
        rho = 2.0 ** (-j - 2)
        for i in range(2 ** j):
            if not keep(j, i):
                continue
            cx, cy = 0.5 + 2.0 ** (-j), (i + 0.5) * 2.0 ** (-j)
            R = np.sqrt((X - cx) ** 2 + (Y - cy) ** 2)
            F += bump(np.maximum(R, 0.5 * h) / rho)
    return F


def cantor_quarter(j, i):
    """dyadic Cantor set of dimension 1/2: binary digits number 2, 4, 6, ... of i are 0."""
    return all(((i >> (j - k)) & 1) == 0 for k in range(2, j + 1, 2))


if __name__ == "__main__":
    which = sys.argv[1]
    Ns = [int(a) for a in sys.argv[2].split(",")]
    if which in ("half", "disc", "koch"):
        f = {"half": halfspace, "disc": disc, "koch": koch}[which]
        prev = None
        for N in Ns:
            t0 = time.time()
            v, A = wnorm(f(N))
            print(f"{which:5s} N={N:5d} norm={v:.5f} increment={'' if prev is None else round(v - prev, 5)} "
                  f"Per1(A)*h={per1(A) / N:.3f} |A|={A.mean():.4f} time={time.time() - t0:.1f}s", flush=True)
            prev = v
    elif which == "whitney":
        N = Ns[0]
        for name, keep in (("all", lambda j, i: True), ("dim1/2", cantor_quarter), ("one", lambda j, i: i == 0)):
            for J in range(1, int(np.log2(N)) - 3):
                t0 = time.time()
                v, A = wnorm(whitney(N, J, keep))
                print(f"whitney {name:7s} N={N} J={J} norm={v:.5f} Per1(A)*h={per1(A) / N:.3f} time={time.time() - t0:.1f}s", flush=True)
