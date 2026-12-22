"""Audit of question 2: fact (P5) on a ring of d = 1, i.e. on a PAIR of intervals, for eps not small.
H_Lambda is a direct sum there.  For each sample: the smallest distance between two different sums
E_{i1}+...+E_{ir} (i1 <= ... <= ir), i.e. min |k.E| over sum k = 0, 0 < |k|_1 <= 2r.
Compared: one interval with 2n sites, and two intervals with n sites each, same law of V.
If the direct sum produced exact or anomalous relations, the lower quantiles for the pair would be much smaller.
Also the smallest gap between eigenvalues (r = 1).
"""
import numpy as np
from itertools import combinations_with_replacement as cwr
rng = np.random.default_rng(7)

def V_(ns, n, mode):
    if mode == "uniform": return rng.uniform(-1, 1, (ns, n))
    V = rng.uniform(-1, 1, (ns, n))                      # site-dependent laws
    V[:, 1::3] = rng.choice([-1., 1.], V[:, 1::3].shape)*rng.uniform(.6, 1, V[:, 1::3].shape)
    V[:, 2::3] = np.abs(V[:, 2::3])
    return V

def spec(V, eps):
    ns, n = V.shape
    H = np.zeros((ns, n, n)); i = np.arange(n)
    H[:, i, i] = V
    H[:, i[:-1], i[1:]] = eps; H[:, i[1:], i[:-1]] = eps
    return np.linalg.eigvalsh(H)

ns, n = 3000, 7
for eps in (1.0, 5.0):
    for mode in ("uniform", "mixed"):
        E1 = spec(V_(ns, 2*n, mode), eps)
        E2 = np.sort(np.concatenate((spec(V_(ns, n, mode), eps), spec(V_(ns, n, mode), eps)), axis=1), axis=1)
        for r in (1, 2, 3):
            idx = np.array(list(cwr(range(2*n), r)))
            out = []
            for E in (E1, E2):
                s = np.sort(E[:, idx].sum(axis=2), axis=1)
                mn = np.diff(s, axis=1).min(axis=1)
                out.append(np.quantile(mn, [.001, .01, .1, .5]))
            print("eps = %g %-8s |k|_1 <= %d (%4d sums): quantiles 0.1%%, 1%%, 10%%, 50%% of min|k.E|: one interval %s | pair %s"
                  % (eps, mode, 2*r, len(idx), " ".join("%.1e" % v for v in out[0]), " ".join("%.1e" % v for v in out[1])), flush=True)
