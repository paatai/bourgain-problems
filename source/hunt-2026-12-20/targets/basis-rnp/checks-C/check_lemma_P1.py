"""Sanity check of Lemma P1 (PCP-PARTIAL.md): basis constant of the space E.

E = F^N with ||a||_E = N(a) + H(a)/D, F = R^D with the sup norm in a skew basis.
We estimate sup ||R_{k,m} a||_E / ||a||_E from below by random search and a
simple coordinate ascent.  One thread, small sizes.  This only looks for a
violation of the bound of the lemma; it proves nothing.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(1)


def make(p, D, n):
    alpha = min((p - 1) / 2, p / 8) if p > 1 else None
    N = 2 ** n
    A = np.linalg.qr(rng.normal(size=(D, D)))[0]

    def fnorm(v):
        # F-norm: max of the coordinate norm and a rotated, scaled l_1-norm; unit vectors have norm 1
        return np.maximum(np.abs(v).max(axis=-1), np.abs(v @ A).sum(axis=-1) / np.abs(A).sum(axis=1).max())

    def norm(a):
        tot, h = 0.0, 0.0
        for j in range(n + 1):
            b = a.reshape(2 ** j, 2 ** (n - j), D).sum(axis=1)
            if p > 1:
                tot += 2 ** (j * alpha) * (fnorm(b) ** p).sum()
            elif j == n:
                tot = fnorm(b).sum()
            h += 2 ** (j / 2) * (b ** 2).sum()
        return tot ** (1 / p) + np.sqrt(h) / D

    return N, norm


def partial(a, k, m):
    b = np.zeros_like(a)
    b[:k] = a[:k]
    b[k, :m] = a[k, :m]
    return b


for p in (1.0, 1.5, 2.0, 3.0):
    for D, n in ((2, 5), (4, 6)):
        N, norm = make(p, D, n)
        best = 0.0
        for trial in range(60):
            kind = trial % 4
            if kind == 0:
                a = rng.normal(size=(N, D))
            elif kind == 1:
                a = np.repeat(rng.normal(size=(2, D)), N // 2, axis=0) / N
            elif kind == 2:
                x = rng.normal(size=D)
                a = np.outer(np.where(np.arange(N) < N // 2, 1.0, -1.0), x)
            else:
                a = np.zeros((N, D))
                a[rng.integers(N)] = rng.normal(size=D)
                a[rng.integers(N)] -= rng.normal(size=D)
            k, m = int(rng.integers(N)), int(rng.integers(1, D + 1))
            if kind == 2:
                k = N // 2 - 1
            val = norm(partial(a, k, m)) / norm(a)
            step = np.abs(a).max()
            for it in range(400):
                b = a.copy()
                i = rng.integers(N)
                w = 2 ** int(rng.integers(0, n))
                i0 = (i // w) * w
                b[i0:i0 + w] += step * rng.normal(size=D) / w
                v = norm(partial(b, k, m)) / norm(b)
                if v > val:
                    a, val = b, v
                elif it % 40 == 39:
                    step *= 0.7
            best = max(best, val)
        al = min((p - 1) / 2, p / 8) if p > 1 else None
        cstop = 1.0 if p == 1 else 1 + 1 / (1 - 2 ** (-al / p))
        print(f"p={p} D={D} N={N}: largest ratio found {best:.3f}, bound of the lemma {max(cstop, 8) + 3:.1f}")
