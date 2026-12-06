"""Summary tables for STATUS.md (recomputes the asymptotic certificate ratios; porosity values are the
exact outputs of porosity_check.py: por(grid(N)) = 1/(4N+2), por(cantor(d)) = d/6, por(E_n) = 1/n)."""
import numpy as np
import mpmath as mp
from certificate import grid_block_gaps, cantor_block_gaps, scale_invariant_ratio

mp.mp.dps = 30

print("grid(N): N, por, log(1/por), e_inf, 1/e_inf, por/e_inf, (1/e_inf)/log(1/por), 8 log2 N, rigorous 4 log2 N")
for N in [2, 4, 8, 16, 32, 64, 128, 256]:
    por = 1 / (4 * N + 2)
    e = float(scale_invariant_ratio(grid_block_gaps(N)))
    print(f"{N:4d} 1/{4*N+2:<5d} {np.log(1/por):6.3f} {e:.6e} {1/e:9.2f} {por/e:6.3f} {1/e/np.log(1/por):8.2f} "
          f"{8*np.log(2)*N:9.2f} {4*np.log(2)*N:9.2f}")

print("cantor(d): d, por, log(1/por), e_inf, 1/e_inf, d^2/e_inf, por^2/e_inf, (1/e_inf)/log(1/por), rigorous log2/d^2")
for d, D in [(0.4, 12), (0.2, 13), (0.1, 14), (0.05, 14), (0.025, 15)]:
    por = d / 6
    e = float(scale_invariant_ratio(cantor_block_gaps(d, D)))
    print(f"{d:6.3f} {por:.6f} {np.log(1/por):6.3f} {e:.6e} {1/e:9.2f} {d*d/e:6.3f} {por*por/e:7.4f} "
          f"{1/e/np.log(1/por):8.2f} {np.log(2)/d**2:9.2f}")
