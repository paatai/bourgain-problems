"""Porosity of the multi-scale families with enough dyadic blocks that the artificial inner gap
(-2^-B, 2^-B) of the truncation never realises the infimum (B >= 5 + log2(1/delta)).
By the 2-scaling self-similarity of the infinite sets near 1, the infimum over arcs of the
infinite set is attained at coarse scales, which the truncation represents exactly."""
import numpy as np
from common import porosity
from certificate import cantor_block_gaps


def grid_points(N, B):
    th = [0.0]
    for j in range(1, B + 1):
        t = 2.0 ** (-j) * (1 + np.arange(N + 1) / N)
        th += list(t) + list(-t)
    return np.unique(np.array(th))


def cantor_points(d, D, B):
    cg = cantor_block_gaps(d, D)
    bp = sorted(set([float(a) for a, b in cg] + [float(b) for a, b in cg]))
    th = [0.0]
    for j in range(1, B + 1):
        t = 2.0 ** (-j) * np.array(bp)
        th += list(t) + list(-t)
    return np.unique(np.array(th))


if __name__ == "__main__":
    print("grid(N):  N, blocks, #points, por, 1/por, 4N+2")
    for N in [2, 4, 8, 16, 32, 64, 128, 256]:
        B = int(6 + np.log2(N))
        th = grid_points(N, B)
        p, arg = porosity(th)
        print(f"{N:4d} {B:3d} {len(th):6d}  {p:.6f}  {1/p:9.2f}  {4*N+2}")
    print("cantor(d): d, depth, blocks, #points, por, por/d")
    for d in [0.4, 0.2, 0.1, 0.05, 0.025]:
        B = int(6 + np.log2(1 / d))
        D = 7
        th = cantor_points(d, D, B)
        p, arg = porosity(th)
        print(f"{d:6.3f} {D:3d} {B:3d} {len(th):6d}  {p:.6f}  {p/d:.4f}")
