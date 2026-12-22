"""Referee check of Paley's inequality (2.5) with constant 2, for the sets {4,...,4^n}, by convex programming and its dual.

  primal:  p_n = min ||h||_1  over h in H^1 with hhat(4^j) = 1 (j <= n)          (2.5) says  p_n >= sqrt(n)/2
  dual:    p_n = max |sum_j c_j|  over g in C(T), ||g||_inf <= 1, whose only negative frequencies are -4^j, ghat(-4^j) = c_j
Both are solved on a grid with polynomials of degree <= d; the printed values are re-evaluated on a fine grid, so
  'upper' is ||h||_1 of an explicit h, and 'lower' = |sum c_j| / (||g||_grid / cos(pi d/M')) for an explicit g.
Step 2(d) of the claim needs exactly this: an h in H^1_0 with hhat(4^j) close to -kappa has ||h||_1 >= about kappa sqrt(n)/2 = n^{1/4}/2.
"""
import sys
import numpy as np
import cvxpy as cp


def values(freq, coef, M):
    a = np.zeros(M, dtype=complex)
    np.add.at(a, np.mod(freq, M), coef)
    return np.fft.ifft(a) * M


def solve(n, d):
    lam = [4 ** j for j in range(1, n + 1)]
    M = 5 * d
    x = 2 * np.pi * np.arange(M) / M
    kh = np.arange(0, d + 1)
    h = cp.Variable(d + 1)                                    # real coefficients suffice (symmetrise h(z) -> conj h(conj z))
    pr = cp.Problem(cp.Minimize(cp.sum(cp.abs(np.exp(1j * np.outer(x, kh)) @ h)) / M), [h[lam] == 1])
    pr.solve(solver=cp.CLARABEL)
    hv = h.value.copy()
    hv[lam] = 1
    up = np.abs(values(kh, hv, 256 * d)).mean()
    kg = np.concatenate([-np.array(lam), np.arange(0, d + 1)])
    g = cp.Variable(len(kg))
    pr = cp.Problem(cp.Maximize(cp.sum(g[:n])), [cp.abs(np.exp(1j * np.outer(x, kg)) @ g) <= 1])
    pr.solve(solver=cp.CLARABEL)
    sup = np.abs(values(kg, g.value, 256 * d)).max() / np.cos(np.pi * d / (256 * d))
    lo = g.value[:n].sum() / sup
    return lo, up


for n, d in ((1, 16), (2, 40), (3, 128), (4, 400)):
    if len(sys.argv) > 1 and n > int(sys.argv[1]):
        break
    lo, up = solve(n, d)
    print(f"n={n} d={d}: {lo:.4f} <= p_n <= {up:.4f}   Paley bound sqrt(n)/2 = {np.sqrt(n)/2:.4f}, trivial upper bound sqrt(n) = {np.sqrt(n):.4f}"
          f"   p_n/sqrt(n) >= {lo/np.sqrt(n):.4f}")
    sys.stdout.flush()
