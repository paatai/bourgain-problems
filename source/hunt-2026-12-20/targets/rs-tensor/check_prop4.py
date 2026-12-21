"""Numerical illustration for Proposition 4 of CONSTRUCTOR.md (NOT a proof).

System on T = {-1,1}^N x [0, 2pi):  r_j(s) = s_{1,j},  c_j(s) = sqrt2 cos(j s_2),
f_j = (r_j + c_j)/sqrt2,  g_j = (r_j - c_j)/sqrt2.

Checks, for small N and random real coefficients:
 (c) ||sum a_j f_j(s)f_j(t) + b_j g_j(s)g_j(t)||_inf >= (1/6)(|a|_1 + |b|_1)
     (sup over s_1, t_1 in the cube and s_2, t_2 on a grid: a lower bound for
     the true sup, so the check is conservative);
 (d) the ratio N / E||2 sum_j gamma_j cos(j x)||_inf grows (like sqrt(N/log N)),
     i.e. condition (2.2) of Pisier fails with any fixed constant.
"""
import itertools
import numpy as np

rng = np.random.default_rng(0)


def check_c(N, trials=200, grid=64):
    cube = np.array(list(itertools.product([-1, 1], repeat=N)), dtype=float)   # 2^N x N
    x = 2 * np.pi * np.arange(grid) / grid
    C = np.sqrt(2) * np.cos(np.outer(x, np.arange(1, N + 1)))                   # grid x N
    # points s = (s_1, s_2): values r = cube row, c = C row
    R = np.repeat(cube, grid, axis=0)
    Cc = np.tile(C, (len(cube), 1))
    Fv = (R + Cc) / np.sqrt(2)
    Gv = (R - Cc) / np.sqrt(2)
    worst = np.inf
    for _ in range(trials):
        a = rng.standard_normal(N) * rng.choice([0, 1], N, p=[0.3, 0.7])
        b = rng.standard_normal(N) * rng.choice([0, 1], N, p=[0.3, 0.7])
        if np.abs(a).sum() + np.abs(b).sum() == 0:
            continue
        M = (Fv * a) @ Fv.T + (Gv * b) @ Gv.T
        ratio = np.abs(M).max() / (np.abs(a).sum() + np.abs(b).sum())
        worst = min(worst, ratio)
    return worst


def check_d(N, samples=200, grid=None):
    grid = grid or 64 * N
    x = 2 * np.pi * np.arange(grid) / grid
    Cos = np.cos(np.outer(np.arange(1, N + 1), x))
    vals = []
    for _ in range(samples):
        g = rng.standard_normal(N)
        vals.append(np.abs(2 * g @ Cos).max())
    return N / np.mean(vals)


if __name__ == "__main__":
    out = []
    for N in (2, 3, 4, 5, 6):
        out.append(f"(c) N={N}: min ratio ||F||_inf/(|a|+|b|) over random trials = {check_c(N):.3f}  (claimed >= 1/6 = 0.167)")
    for N in (8, 32, 128, 512, 2048):
        out.append(f"(d) N={N}: N / E||2 sum g_j cos(j x)||_inf ~ {check_d(N):.2f}   (sqrt(N/log N) = {np.sqrt(N/np.log(N)):.2f})")
    print("\n".join(out))
