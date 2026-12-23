# Lemma 23 for d = 2 with a larger first ring (R_1 = 10, R_2 = 20), two potentials, 20 random sites for the derivative.
import numpy as np, blocks, sys
class RNG:
    def __init__(s, *a): s.r = _old(*a)
    def __getattr__(s, k): return getattr(s.r, k)
    def choice(s, a, n, replace=False): return s.r.choice(a, min(n, 20), replace=replace)
_old = np.random.default_rng
np.random.default_rng = RNG
print("d eps ell | |Y|  |dmu/dV - psi^2|   (c) q=m-1   (c) q=m   Weyl   tail>2ell | e^{-ell}  gap(H) gap(B)   (maximum over 2 potentials)", flush=True)
for eps in (.002, .01):
    for ell in (1, 2, 3, 4):
        r = [blocks.run(2, 5, ell, eps, sd) for sd in range(2)]
        r = [max(x[i] for x in r) for i in range(6)] + [min(x[i] for x in r) for i in (6, 7)]
        print("2 %.3f %2d | %3d  %.1e  %.1e  %.1e  %.1e  %.1e | %.1e  %.1e %.1e" % (eps, ell, *r[:6], np.exp(-ell), *r[6:]), flush=True)
