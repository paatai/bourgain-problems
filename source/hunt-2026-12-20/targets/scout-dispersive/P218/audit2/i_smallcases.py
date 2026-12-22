# Audit 2 of P218 (CONSTRUCTOR2.md): attempts to break Theorems A, B and Lemma 4 with small cases. Monte Carlo, evidence only. One core.
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np, itertools, math
rng = np.random.default_rng(218)
def chain(V, eps):
    N, L = V.shape; H = np.zeros((N, L, L)); i = np.arange(L); H[:, i, i] = V; H[:, i[:-1], i[1:]] = eps; H[:, i[1:], i[:-1]] = eps
    return H
# 1. Aizenman-Warzel, Section 2: on two sites the gap has a square root singularity at 2|eps|. Is it still there on longer paths?
#    P( |E_i - E_j - c_0| <= eta for some pair ), maximum over c_0 on a grid; slope between eta = 0.02 and 0.0025
print('1. singularity of the gap distribution, path with L sites, eps = 0.5, uniform on [-1,1]')
for L in (2, 3, 4, 5, 6, 7, 8, 10):
    n = 400000 if L <= 5 else 150000; E = np.concatenate([np.linalg.eigvalsh(chain(rng.uniform(-1, 1, (n // 10, L)), 0.5)) for _ in range(10)])
    I, J = np.triu_indices(L, 1); G = np.abs(E[:, J] - E[:, I]); out = []
    for eta in (0.02, 0.0025):
        grid = np.arange(0.0, 3.0, 0.02) if eta == 0.02 else None
        if eta == 0.02:
            P = np.array([np.mean(np.any(np.abs(G - c) <= eta, axis=1)) for c in grid]); c0 = grid[P.argmax()]; out.append(P.max())
        else:
            fine = c0 + np.arange(-0.03, 0.031, 0.0025); out.append(max(np.mean(np.any(np.abs(G - c) <= eta, axis=1)) for c in fine))
    print('   L=%2d: max over c_0 at c_0 = %.2f: P = %.4f (eta=0.02), %.4f (eta=0.0025); slope %.2f' % (L, c0, out[0], out[1], math.log(out[0] / out[1]) / math.log(8)))
# 2. Lemma 4 for m = 2, 3 in d = 1: how often are ALL m x m minors of (psi_j(x)^2) on a window around the large sites smaller than delta?
print('2. Lemma 4: path with 24 sites, eps = 1; tuples with |psi_j(x_j)|^2 >= h at x_1 = ... = x_m = 12 (repeated site) and gaps >= kap; window = R sites on each side')
for m in (2, 3):
    for R in (2, 4, 6):
        h, kap = 0.05, 0.02; n = 6000 if m == 2 else 2500; small = np.full(n, 9.0)
        E, U = np.linalg.eigh(chain(rng.uniform(-1, 1, (n, 24)), 1.0)); P2 = U[:, 12 - R:12 + R + 1, :] ** 2; rows = np.array(list(itertools.combinations(range(2 * R + 1), m)))
        for t in range(n):
            js = np.nonzero(U[t, 12] ** 2 >= h)[0]
            for c in itertools.combinations(js, m):
                if np.min(np.diff(E[t, list(c)])) < kap: continue
                small[t] = min(small[t], np.abs(np.linalg.det(P2[t][:, list(c)][rows])).max())
        qs = [np.mean(small <= dl) for dl in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5)]
        print('   m=%d R=%d: P(largest minor <= 1e-1..1e-5) = %s' % (m, R, ' '.join('%.4f' % p for p in qs)))
# 3. constant potential on the window: psi_E^2 = psi_{2v-E}^2, all minors vanish; perturbation of size t
print('3. V = t * random on 9 sites, eps = 1: largest 2 x 2 minor for the pair (E_1, E_9), divided by t')
for t in (1e-1, 1e-2, 1e-3, 1e-4, 0):
    _, U = np.linalg.eigh(chain(t * np.linspace(-1, 1, 9)[None] ** 3 + t * np.array([[.3, -.2, .5, .1, -.7, .2, .9, -.4, .6]]), 1.0)); A, B = U[0, :, 0] ** 2, U[0, :, 8] ** 2
    mn = np.abs(np.outer(A, B) - np.outer(B, A)).max(); print('   t=%.0e: %.2e%s' % (t, mn, '  ratio %.3f' % (mn / t) if t else ''))
# 4. the denominators of the cubic equation in the localized regime with FIXED centres: path of 60 sites, uniform in where the four sites are
print('4. d=1, eps=0.5, 60 sites: P( |E_1-E_2+E_3-E_4| <= eta for a tuple with |psi_j(x_j)|^2 >= 0.05 )')
n = 8000; E, U = np.linalg.eigh(chain(rng.uniform(-1, 1, (n, 60)), 0.5))
for xs in ((30, 31, 32, 33), (30, 30, 30, 30), (10, 11, 40, 41), (5, 20, 35, 50)):
    res = []
    for t in range(n):
        S = [np.nonzero(U[t, x] ** 2 >= 0.05)[0] for x in xs]; best = 9
        e = E[t]
        for a in S[0]:
            for b in S[1]:
                if b == a: continue
                for c in S[2]:
                    if c in (a, b): continue
                    for d in S[3]:
                        if d in (a, b, c): continue
                        best = min(best, abs(e[a] - e[b] + e[c] - e[d]))
        res.append(best)
    res = np.array(res); print('   sites %s: %s' % (xs, ' '.join('eta=%.0e: %.4f' % (t, np.mean(res <= t)) for t in (1e-1, 1e-2, 1e-3))))
