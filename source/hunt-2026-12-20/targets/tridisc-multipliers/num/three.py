import numpy as np, time, sys, itertools
from dr import *
rng = np.random.default_rng(1)
# exhaustive for small N (first order natural, m=3), uniform c, then refine the best
for N in (3, 4, 5):
    res = []
    for p in itertools.permutations(range(N)):
        for q in itertools.permutations(range(N)):
            if q < p: continue
            up, lo, *_ = solve(N, 3, [list(range(N)), list(p), list(q)], np.ones(N)/np.sqrt(N), iters=600, tol=1e-3)
            res.append((1/up**2, p, q))
    res.sort(reverse=True)
    print('N', N, 'm 3: top five for uniform c:', [(round(a, 3), p, q) for a, p, q in res[:5]], flush=True)
    for a, p, q in res[:6]:
        h, c = constant(N, 3, [list(range(N)), list(p), list(q)], rounds=15, iters=800)
        h4, c4 = constant(N, 4, [list(range(N)), list(p), list(q)], rounds=15, iters=800)
        h6, c6 = constant(N, 6, [list(range(N)), list(p), list(q)], rounds=15, iters=800)
        print('   refine', p, q, 'm=3: %.4f  m=4: %.4f m=6: %.4f' % (max(x[0] for x in h), max(x[0] for x in h4), max(x[0] for x in h6)), np.round(c, 3), np.round(c6, 3), flush=True)
