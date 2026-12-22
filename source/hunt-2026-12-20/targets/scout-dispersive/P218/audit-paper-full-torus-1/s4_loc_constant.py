"""Remark R12 (condition 32 d^2 D_0 |eps| < 1 in Prop. 1(a)): own check of the constants (own script).

(1) sup over densities <= D0 of E|V-v|^(-1/2) is (8 D0)^(1/2)   (bathtub), compared with 1+4 D0 of v02.
(2) Fractional moments E|G(x,y)|^(1/2) <= D1 q^|x-y|, D1=(8D0)^(1/2), q=(32 d^2 D0 |eps|)^(1/2):  Monte Carlo.
(3) E sum_n |psi_n(x)||psi_n(y)| <= D0 (2V*+4d|eps|) q^|x-y| for x != y:  Monte Carlo.
V uniform on [-1,1]: D0 = 1/2, V* = 1.
In (2) the integral over V_x is done exactly: G(x,x) = 1/(V_x-v) with v independent of V_x, G(x,y)/G(x,x) is
independent of V_x, and E|V_x-v|^(-1/2) = c(v) = (1/2) int_{-1}^{1} |t-v|^(-1/2) dt.  (A first version sampled V_x, too, and
gave ratios up to 1.03 for x = y; |V_x-v|^(-1/2) has infinite variance and the bound is attained for v = 0.)
"""
import numpy as np
from math import sqrt

rng = np.random.default_rng(11)


def c(v):
    p = lambda s: 2 * np.sign(s) * np.sqrt(np.abs(s))
    return 0.5 * (p(1 - v) - p(-1 - v))


D0, Vs = 0.5, 1.0
print("(1) bathtub: 4 D0 (2 D0)^(-1/2) =", 4 * D0 / sqrt(2 * D0), " (8D0)^(1/2) =", sqrt(8 * D0), " v02: 1+4D0 =", 1 + 4 * D0)
for D in (0.1, 0.5, 3.0):
    a = 1 / (2 * D)
    t = (np.arange(400000) + 0.5) / 400000 * a
    print("    D0=%.1f numeric integral %.4f  (8D0)^(1/2) %.4f" % (D, 2 * D * np.sum(t**-0.5) * a / 400000, sqrt(8 * D)))

for d, side, frac in ((1, 12, 0.5), (1, 12, 0.95), (2, 5, 0.5), (2, 5, 0.95)):
    eps = frac / (32 * d * d * D0)
    q = sqrt(32 * d * d * D0 * eps); D1 = sqrt(8 * D0)
    pts = [(i,) for i in range(side)] if d == 1 else [(i, j) for i in range(side) for j in range(side)]
    n = len(pts); P = np.array(pts)
    dist = np.abs(P[:, None, :] - P[None, :, :]).sum(-1)
    hop = eps * (dist == 1)
    M = 20000 if d == 1 else 6000
    ef = np.zeros((n, n)); fm = {E: np.zeros((n, n)) for E in (0.0, 0.5, 1.0)}
    for _ in range(M):
        H = hop + np.diag(rng.uniform(-1, 1, n))
        w, U = np.linalg.eigh(H); A = np.abs(U)
        ef += A @ A.T
        for E in fm:
            G = (U / (w - E)) @ U.T; g = np.diag(G)
            fm[E] += (c(np.diag(H) - 1 / g) * np.sqrt(np.abs(G / g[:, None])).T).T
    ef /= M
    off = dist > 0
    r0 = max((np.diag(fm[E]) / M / D1).max() for E in fm)
    r1 = max((fm[E] / M / (D1 * q**dist))[off].max() for E in fm)
    r2 = (ef[off] / (D0 * (2 * Vs + 4 * d * eps) * q**dist[off])).max()
    print("d=%d eps=%.5f q=%.3f: max E|G|^(1/2)/(D1 q^r) = %.4f (x=y), %.4f (x!=y);  max E sum|psi psi|/(bound) = %.4f  (all must be <=1)" % (d, eps, q, r0, r1, r2))
