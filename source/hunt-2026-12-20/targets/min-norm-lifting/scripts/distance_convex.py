"""Numerical evidence only (NOT part of the proof).  Direct test of Corollary 3 / inequality (*).

For given lifts f_k = w_k conj(B_k), w_k >= 0, B_k a finite Blaschke product (these are minimum-norm lifts, dual function
u_k = B_k), compute by iteratively reweighted least squares the convex minimum
        N = min { int (sum_k |f_k + h_k|^2)^{1/2} dt :  h_k = sum_{m=1}^{M} c_{km} z^m }
on a grid of size G, and print   ratio = int (sum |f_k|^2)^{1/2} / N.
Corollary 3 says that the ratio is <= 8001 for all data; Bourgain's question is whether it can be unbounded.
Every printed ratio is a LOWER bound for the best constant (up to discretisation), because any h gives an upper bound for N.
"""
import numpy as np
from scipy.linalg import solve_toeplitz

rng = np.random.default_rng(3)


def min_norm(f, M, iters=60):
    n, G = f.shape
    h = np.zeros_like(f)
    base = np.mean(np.sqrt(np.sum(np.abs(f) ** 2, 0)))
    best = base
    for it in range(iters):
        eta = base * max(1e-6, 0.3 * 0.7 ** it)
        om = 1 / np.sqrt(np.sum(np.abs(f + h) ** 2, 0) + eta ** 2)
        # normal equations are Toeplitz with symbol om: entry (a,b) = om^(a-b) (unnormalised DFT); Levinson solver
        oh = np.fft.fft(om)
        col = oh[:M].copy()
        col[0] *= 1 + 1e-12
        rhs = np.fft.fft(om * f, axis=1)[:, 1:M + 1].T
        c = -solve_toeplitz((col, np.conj(col)), rhs)
        F = np.zeros((n, G), complex)
        F[:, 1:M + 1] = c.T
        h = np.fft.ifft(F, axis=1) * G
        val = np.mean(np.sqrt(np.sum(np.abs(f + h) ** 2, 0)))
        if val < best:
            if best - val < 1e-7 * base and it > 25:
                best = val
                break
            best = val
    return base, best


def blaschke(G, deg):
    z = np.exp(2j * np.pi * np.arange(G) / G)
    B = np.ones(G, complex)
    for _ in range(deg):
        a = np.sqrt(rng.uniform(0, 0.97)) * np.exp(2j * np.pi * rng.uniform())
        B *= (z - a) / (1 - np.conj(a) * z)
    return B


def report(name, f, M):
    base, best = min_norm(f, M)
    print("%-46s n=%3d G=%5d M=%5d   ratio %.3f" % (name, f.shape[0], f.shape[1], M, base / best), flush=True)
    return base / best


if __name__ == "__main__":
    print("-- positive functions w (B_k = 1)")
    for n in (2, 4, 6, 8, 10):
        G = max(256, 2 ** (n + 2))
        t = np.arange(G) / G
        tree = np.array([2.0 ** i * ((t >= 2.0 ** (-i)) & (t < 2.0 ** (1 - i))) for i in range(1, n + 1)])
        report("one-sided dyadic tree 2^i 1[2^-i,2^(1-i))", tree.astype(complex), G // 2 - 1)
        nested = np.array([2.0 ** i * (t < 2.0 ** (-i)) for i in range(1, n + 1)])
        report("nested 2^i 1[0,2^-i)", nested.astype(complex), G // 2 - 1)
    for n in (4, 16, 64):
        G = 1024
        t = np.arange(G) / G
        arcs = np.array([((t >= k / n) & (t < (k + 1) / n)) * 1.0 for k in range(n)])
        report("indicators of n consecutive arcs", arcs.astype(complex), G // 2 - 1)
        d = [np.minimum(np.abs(t - k / n), 1 - np.abs(t - k / n)) for k in range(n)]
        bumps = np.array([np.maximum(0, 1 - np.maximum(0, np.log(np.maximum(n * x, 1e-9))) / np.log(n)) for x in d])
        report("logarithmic bumps (l^infinity counterexample)", bumps.astype(complex), G // 2 - 1)
    # full dyadic tree in the lacunary (Riesz product) model is replaced by random dyadic partitions with random heights
    for n in (4, 8, 16, 32):
        G = 1024
        worst = 0
        for trial in range(6):
            w = np.zeros((n, G))
            for k in range(n):
                for _ in range(rng.integers(1, 6)):
                    L = 2 ** rng.integers(1, 8)
                    s = rng.integers(0, G)
                    w[k, (s + np.arange(L)) % G] += rng.choice([1.0, G / L])
            b, m = min_norm(w.astype(complex), G // 2 - 1)
            worst = max(worst, b / m)
        print("%-46s n=%3d G=%5d            worst ratio of 6: %.3f" % ("random positive step functions", n, G, worst), flush=True)
    print("-- general minimal lifts f_k = w_k conj(B_k)")
    for n in (2, 4, 8, 16, 32):
        G = 1024
        worst = 0
        for trial in range(6):
            f = np.zeros((n, G), complex)
            for k in range(n):
                w = np.zeros(G)
                for _ in range(rng.integers(1, 6)):
                    L = 2 ** rng.integers(1, 8)
                    s = rng.integers(0, G)
                    w[(s + np.arange(L)) % G] += rng.choice([1.0, G / L])
                f[k] = w * np.conj(blaschke(G, rng.integers(0, 5)))
            b, m = min_norm(f, G // 2 - 1)
            worst = max(worst, b / m)
        print("%-46s n=%3d G=%5d            worst ratio of 6: %.3f" % ("random w_k conj(B_k)", n, G, worst), flush=True)
    print("-- control: f_1 = 1, f_2 = conj(z), sum over signs (Section 0.4): 4/pi = %.4f, 5/4" % (4 / np.pi))
