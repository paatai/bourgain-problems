"""Weak L^1 quasi-norms on T^2 of  (multiplier) * (approximate identity of norm about 1).

If an operator is of weak type (1,1) these numbers stay bounded when the frequency cut-off N grows.
Compared: the localized double projection T_12 of the claim, single dyadic shells of it, and the full double projection R1 R2.
One core. Approximate identity: tensor product of Fejer kernels of degree N on a grid with 4N points per variable.
"""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy import fft


def smoothstep(t):
    t = np.clip(t, 0.0, 1.0)
    f = lambda s: np.where(s > 0, np.exp(-1.0 / np.maximum(s, 1e-300)), 0.0)
    return f(t) / (f(t) + f(1 - t))


def psi(r, c):
    """C^infinity: 1 on [c,1/c], 0 outside [c/2,2/c]; smooth in log r"""
    l = np.abs(np.log(r))
    return 1 - smoothstep((l - np.log(1 / c)) / np.log(2.0))


def shell(r, m):
    """C^infinity bump in log2 r around m, support [m-1,m+1]"""
    return 1 - smoothstep(np.abs(np.log2(r) - m))


def weak(f):
    v = np.sort(np.abs(f).ravel())[::-1]
    k = np.arange(1, v.size + 1) / v.size
    return float((v * k).max())


def run(N):
    M = 4 * N
    n = np.arange(1, N)                       # frequencies 1..N-1 in both variables
    w = 1 - n / N                             # Fejer weights
    W = np.outer(w, w)
    r = n[:, None] / n[None, :]
    out = {}

    def weaknorm(sym):
        A = np.zeros((M, M), dtype=np.complex64)
        A[1:N, 1:N] = sym * W
        return weak(fft.ifft2(A, overwrite_x=True, workers=1) * (M * M))

    out["R1R2"] = weaknorm(np.ones_like(r))
    for c in (1.0, 0.5, 0.25, 1 / 16, 1 / 64):
        out[f"T c=1/{round(1/c)}"] = weaknorm(psi(r, c))
    for m in (0, 2, 4, 6):
        out[f"shell 2^{m}"] = weaknorm(shell(r, m))
    return out


rows = {N: run(N) for N in (64, 128, 256, 512, 1024)}
keys = list(next(iter(rows.values())))
print("weak L^1 quasi-norm of the multiplier applied to the Fejer kernel F_N x F_N on T^2")
print("N".rjust(6), *(k.rjust(10) for k in keys))
for N, o in rows.items():
    print(str(N).rjust(6), *(f"{o[k]:10.3f}" for k in keys), flush=True)

# ---------------------------------------------------------------- hypothesis of the multiplier theorem (kappa = 2 on T^2)
print("sup over 0 < |k|_inf <= R of |k|^m |difference of order m of sigma|, sigma(k) = psi(k1/k2) on k1,k2 >= 1, 0 elsewhere")
for c in (1.0, 0.5, 0.1):
    row = []
    for R in (50, 200, 800):
        k = np.arange(-R - 2, R + 3)
        p = k >= 1
        s = np.zeros((k.size, k.size))
        s[np.ix_(p, p)] = psi(k[p][:, None] / k[p][None, :], c)
        r = np.sqrt(k[:, None] ** 2.0 + k[None, :] ** 2.0)
        core = (slice(2, -2), slice(2, -2))
        sh = lambda a, b: np.roll(s, (-a, -b), (0, 1))
        d1 = max(np.abs((r * (sh(a, b) - s))[core]).max() for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1)))
        d2 = max(np.abs((r ** 2 * (sh(a + e, b + f) - sh(a, b) - sh(e, f) + s))[core]).max()
                 for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1)) for e, f in ((1, 0), (0, 1), (-1, 0), (0, -1)))
        row.append(f"R={R}: {d1:.2f}, {d2:.2f}")
    print(f"  c={c}:  (m=1, m=2)  ", "   ".join(row))
