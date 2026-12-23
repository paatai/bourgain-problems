"""Audit, part 9: search for a counterexample to Theorem 2 on the circle, structured starts plus gradient ascent.

Maximise   int |h| / int dist(h, R_+^n)   over h_j = sum_{k=1}^{K} c_{jk} z^k.
Starts (each with random parameters):
  lacunary   : h_j = c_j z^{q^j} and polynomials in lacunary powers (Riesz products)
  nested     : h_j = -(w_j + i w_j~ - mean), w_j = normalised indicators of nested arcs, smoothed at the scale 1/K
  tree       : the same with the dyadic tree of adjacent arcs
  clustered  : the same with arcs of random length and position in a few clusters
  outer      : h_j = z O_j,  O_j outer with |O_j| = prescribed step function (values over several orders of magnitude)
  outer-log  : h_j = O_j - O_j(0), O_j = exp(a (g_j + i g_j~))
  star       : h = -(near extremal pair of the dual search a6), i.e. h = w - (w + h') with w = |f|^2 e
The value printed first is the best starting value, the second one is the value after L-BFGS ascent (evaluated on a finer
grid without smoothing).  Theorem 2 claims <= 8000; part a3 shows that values close to 2 occur.
Usage: python3 a9_theorem2_search.py SEED
"""
import sys
import numpy as np
from scipy.optimize import minimize

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(seed)


def ev(c, M):
    n, K = c.shape
    F = np.zeros((n, M), complex)
    F[:, 1:K + 1] = c
    return np.fft.ifft(F, axis=1) * M


def ratio(c, M):
    h = ev(c, M)
    a = np.sqrt((np.abs(h) ** 2).sum(0)).mean()
    re = np.minimum(h.real, 0)
    d = np.sqrt((re ** 2 + h.imag ** 2).sum(0)).mean()
    return a / d


def fun(x, n, K, M, eta):
    c = (x[:n * K] + 1j * x[n * K:]).reshape(n, K)
    h = ev(c, M)
    N = np.sqrt((np.abs(h) ** 2).sum(0) + eta ** 2)
    re = np.minimum(h.real, 0)
    D = np.sqrt((re ** 2 + h.imag ** 2).sum(0) + eta ** 2)
    G = h / N / N.mean() - (re + 1j * h.imag) / D / D.mean()
    g = np.fft.fft(G, axis=1)[:, 1:K + 1] / M
    return -(np.log(N.mean()) - np.log(D.mean())), -np.concatenate([g.real.ravel(), g.imag.ravel()])


def ascend(c):
    n, K = c.shape
    M = 4 * K
    c = c / np.sqrt((np.abs(c) ** 2).sum())
    for eta in (0.1, 0.02, 0.004):
        x = np.concatenate([c.real.ravel(), c.imag.ravel()])
        r = minimize(fun, x, args=(n, K, M, eta), jac=True, method='L-BFGS-B', options=dict(maxiter=250, maxfun=300))
        c = (r.x[:n * K] + 1j * r.x[n * K:]).reshape(n, K)
        c = c / np.sqrt((np.abs(c) ** 2).sum())
    return c


def analytic(W, K):
    """coefficients 1..K of w + i w~ (smoothed)"""
    M = W.shape[1]
    F = np.fft.fft(W, axis=1) / M
    k = np.arange(1, K + 1)
    return 2 * F[:, 1:K + 1] * np.exp(-(k / (0.6 * K)) ** 2)


def outer_coeffs(logmod, K):
    M = logmod.shape[1]
    F = np.fft.fft(logmod, axis=1) / M
    G = np.zeros_like(F)
    G[:, 0] = F[:, 0]
    G[:, 1:M // 2] = 2 * F[:, 1:M // 2]
    O = np.exp(np.fft.ifft(G, axis=1) * M)
    return np.fft.fft(O, axis=1) / M


def start(kind, n, K):
    M = 16 * K
    t = np.arange(M) / M
    k = np.arange(1, K + 1)
    damp = np.exp(-(k / (0.6 * K)) ** 2)
    if kind == 'lacunary':
        c = np.zeros((n, K), complex)
        q = rng.uniform(1.5, 4)
        for j in range(n):
            p = np.unique(np.minimum(np.round(q ** np.arange(0, 12)).astype(int), K))
            c[j, p - 1] = (rng.normal(size=len(p)) + 1j * rng.normal(size=len(p))) * np.exp(-0.5 * np.abs(np.arange(len(p)) - j * len(p) / n))
        return c
    if kind in ('nested', 'tree', 'clustered'):
        W = np.zeros((n, M))
        q = rng.uniform(1.3, 3)
        cl = rng.random(3)
        for j in range(n):
            if kind == 'nested':
                a, b = 0, q ** (-j - 1)
            elif kind == 'tree':
                a, b = q ** (-j - 1), q ** (-j)
            else:
                b = 10 ** rng.uniform(-np.log10(K), -0.5)
                a = (rng.choice(cl) + rng.normal() * 0.05) % 1
                b = a + b
            if (b - a) < 1.0 / K:
                a, b = 0, 1.0 / K
            W[j] = ((t - a) % 1 < (b - a)) / (b - a) ** rng.choice([1.0, 0.5])
        return -analytic(W, K) * rng.choice([1, 1j, np.exp(2j * np.pi * rng.random())])
    if kind == 'outer':
        B = int(rng.choice([4, 16, 64]))
        L = np.repeat(rng.normal(size=(n, B)) * rng.choice([1, 3]), M // B, axis=1)
        O = outer_coeffs(L, K)[:, 0:K]
        return O * damp * np.exp(2j * np.pi * rng.random(size=(n, 1)))
    if kind == 'outer-log':
        B = int(rng.choice([4, 16, 64]))
        L = np.repeat(rng.normal(size=(n, B)), M // B, axis=1) * rng.uniform(0.2, 2)
        O = outer_coeffs(L, K)[:, 1:K + 1]
        return O * damp * rng.choice([1, -1])
    if kind == 'star':
        sys.argv = [sys.argv[0], str(seed)]
        import a6_break_star as a6
        S = a6.Model('circle', 64, max(8, K // 8), 4 * K)
        e, phi = a6.start(S, n, 'random smooth')
        Q, e, phi = a6.climb(S, e, phi, 60)
        f = np.fft.ifft(np.concatenate([phi, np.zeros(M - len(phi))])) * M
        W = np.abs(f) ** 2 * np.repeat(e[:, 0], M // 64, axis=1)
        return analytic(W, K)


print("seed", seed)
for K, ns, reps in ((64, (1, 2, 4, 8, 16, 32), 4), (512, (4, 16), 1)):
    for n in ns:
        row = []
        for kind in ('lacunary', 'nested', 'tree', 'clustered', 'outer', 'outer-log', 'star'):
            b0, b1 = 0, 0
            for _ in range(reps):
                c = start(kind, n, K)
                b0 = max(b0, ratio(c, 16 * K))
                b1 = max(b1, ratio(ascend(c), 16 * K))
            row.append("%s %.2f->%.3f" % (kind, b0, b1))
        print("K=%4d n=%3d  " % (K, n) + "  ".join(row), flush=True)
