"""Audit (AI-generated): nested pairs of clusters.  B_0 = {0}, B_{j+1} = (delta B_j - 1) u (delta B_j + 1), P(z) = prod_{b in B_k} (z - b/32), n = 2^k zeros in D_{1/16}.

f_beta = Re(e^{i beta} P).  Mean over beta of int_Gamma |k_0| ds = (1/pi) int_{D_{1/2}} |Im(L' conj(L)^2)|/|L|^2 dA,  L = P'/P  (coarea formula for arg P).
The integral is invariant under dilations; it is computed scale by scale: for every subcluster c + delta^{k-j} B_j the region
{|w| < 3} minus {|w-1| < 3 delta} minus {|w+1| < 3 delta} in the coordinate z = c + delta^{k-j} w (|w| < 16 for the whole cluster, |w| < 3 around single zeros).
The family is the one of BLIND.md, Section 5 (scale ratio 12); the method is different.
"""
import sys
import numpy as np


def clusters(k, delta):
    """list over j = 0..k of the centres of the subclusters of level j (unscaled coordinates)"""
    cen = {k: np.array([0j])}
    for j in range(k, 0, -1):
        s = delta ** (k - j)
        cen[j - 1] = np.concatenate([cen[j] - s, cen[j] + s])
    return cen


def integrand(z, b):
    L = np.zeros(z.shape, complex); Lp = np.zeros(z.shape, complex)
    for x in b:
        i = 1 / (z - x); L += i; Lp -= i * i
    return np.abs((Lp * np.conj(L) ** 2).imag) / np.abs(L) ** 2


def mean_K(k, delta, m=500):
    cen = clusters(k, delta); b = cen[0]; per = []
    for j in range(k, -1, -1):
        s = delta ** (k - j); W = 16.0 if j == k else 3.0; tot = 0.0
        # polar grid with logarithmic radial mesh around the centre of the subcluster; the two excluded discs are cut out by a mask and refined separately
        r_edges = np.concatenate([np.linspace(1e-3, 2, 2 * m + 1), np.geomspace(2, W, m // 2 + 1)[1:]]); r = 0.5 * (r_edges[1:] + r_edges[:-1]); dr = np.diff(r_edges)
        th = 2 * np.pi * (np.arange(2 * m) + 0.5) / (2 * m)
        w = (r[:, None] * np.exp(1j * th)[None, :]); area = (r * dr)[:, None] * (2 * np.pi / (2 * m)) * np.ones_like(th)[None, :]
        w, area = w.ravel(), area.ravel()
        if j > 0:
            keep = (np.abs(w - 1) > 3 * delta) & (np.abs(w + 1) > 3 * delta); w, area = w[keep], area[keep]
        for c in cen[j]:
            # differences z - b are formed as (c - b) + s w to avoid cancellation
            L = np.zeros(w.shape, complex); Lp = np.zeros(w.shape, complex)
            for x in b:
                i = 1 / ((c - x) / s + w); L += i; Lp -= i * i
            tot += float((np.abs((Lp * np.conj(L) ** 2).imag) / np.abs(L) ** 2 * area).sum())
        per.append(tot / np.pi)
    return per


def growth(k, delta, beta):
    b = clusters(k, delta)[0] / 32; out = []
    for r in (1.0, 0.25):
        z = r * np.exp(2j * np.pi * (np.arange(4096) + 0.5) / 4096); la = np.zeros(z.shape); ph = np.full(z.shape, beta)
        for x in b:
            la += np.log(np.abs(z - x)); ph += np.angle(z - x)
        out.append(np.max(la + np.log(np.abs(np.cos(ph)))))
    return 1 + out[0] - out[1]


if __name__ == "__main__":
    for delta in (1 / 12, 1 / 40):
        print(f"scale ratio {1/delta:.0f}")
        for k in range(1, 8 if delta > 0.05 else 7):
            n = 2 ** k; m = 300 if k < 6 else 160
            p = mean_K(k, delta, m); K = sum(p); N = growth(k, delta, 0.3)
            print(f"  n={n:4d}  N={N:7.2f}  mean K={K:8.2f}  K/n={K/n:6.3f}  K/(n log2(2n))={K/(n*np.log2(2*n)):6.3f}  K/N={K/N:6.3f}  K/(N log N)={K/(N*np.log(N)):6.3f}   levels k..0: " + " ".join(f"{x:.2f}" for x in p), flush=True)
