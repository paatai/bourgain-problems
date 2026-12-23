"""
Audit P412, item 7: is E = u inside the non-interacting spectrum on the line theta_2 = theta_1 + 1/2 ?

sigma(H_0) = Sigma - Sigma, Sigma = sigma(h), h = Delta + 2 lam cos 2 pi (n w + theta).
Sigma is approximated by the union over theta of the spectra for w = p/q (Fibonacci).  By Chambers' formula the
2q band edges are the eigenvalues of the two q x q matrices (k = 0, theta = 0) and (k = pi, theta = 1/(2q)).
1. |Sigma| against 4 |1 - lam| (Jitomirskaya-Krasovsky, math/0107061, Theorem 2).
2. The set Sigma - Sigma: which |u| does it contain, and does it contain [0, 4 lam - 12) for lam > 3 ?
"""
import numpy as np


def edges(p, q, lam, k, theta):
    n = np.arange(q)
    H = np.diag(2 * lam * np.cos(2 * np.pi * (p * n / q + theta))).astype(complex)
    for i in range(q - 1):
        H[i, i + 1] += 1
        H[i + 1, i] += 1
    H[0, q - 1] += np.exp(-1j * k)
    H[q - 1, 0] += np.exp(1j * k)
    return np.linalg.eigvalsh(H)


def bands(p, q, lam):
    # the sign of the leading coefficient and of cos(2 pi q theta) depend on q; take the pair of extreme values of the
    # discriminant, i.e. the two (k, theta) combinations that enclose all others
    combos = [(k, t) for k in (0.0, np.pi) for t in (0.0, 1.0 / (2 * q))]
    ev = np.array([edges(p, q, lam, k, t) for k, t in combos])
    return ev.min(axis=0), ev.max(axis=0)


def merge(lo, hi):
    o = np.argsort(lo)
    out = []
    for a, b in zip(lo[o], hi[o]):
        if out and a <= out[-1][1] + 1e-13:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return np.array(out)


def difference_set(B):
    lo = (B[:, None, 0] - B[None, :, 1]).ravel()
    hi = (B[:, None, 1] - B[None, :, 0]).ravel()
    return merge(lo, hi)


for lam in (1.5, 3.5, 5.0):
    for p, q in ((55, 89), (89, 144), (144, 233)):
        lo, hi = bands(p, q, lam)
        B = merge(lo, hi)
        D = difference_set(B)
        around0 = [iv for iv in D if iv[0] <= 0 <= iv[1]][0]
        inside = {u: any(a < u < b for a, b in D) for u in (0.3, 1.0)}
        print(f"lam={lam} p/q={p}/{q}: |Sigma|={np.sum(B[:,1]-B[:,0]):.5f} (4|1-lam|={4*abs(1-lam):.1f}), hull=[{B[0,0]:.4f},{B[-1,1]:.4f}], "
              f"Sigma-Sigma has {len(D)} components, the one of 0 is ({around0[0]:.4f},{around0[1]:.4f}), bound 4lam-12={4*lam-12:.1f}, inside: {inside}")
