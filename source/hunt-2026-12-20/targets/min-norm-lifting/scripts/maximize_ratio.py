"""Numerical evidence only (NOT part of the proof).

Adversarial search for the best constant in
        int |h|_{l^2} dm  <=  K int dist(h, R_+^n) dm,       h in H^1_0(T; C^n).
Gradient ascent (Adam) on log(I1/I2) over Fourier coefficients h_j(t) = sum_{k=1}^M c_{jk} e^{ikt}, on a grid of
N = 4M points, several structured and random starting points.  For comparison the same search is done for the l^infinity
analogue   int max_j |h_j| <= K int max_j dist(h_j, R_+),  which is false (constant grows like log n), as a control that the
search is able to find growth.
Usage: python3 maximize_ratio.py  [seed]
"""
import sys
import numpy as np

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(seed)


def synth(c, N):
    M = c.shape[1]
    F = np.zeros((c.shape[0], N), complex)
    F[:, 1:M + 1] = c
    return np.fft.ifft(F, axis=1) * N


def analyse(g, M):
    N = g.shape[1]
    return np.fft.fft(g, axis=1)[:, 1:M + 1] / N


def ratio_grad(c, N, p, eta):
    """value of log I1 - log I2 and gradient (as complex coefficient array); lattice norm l^p, p = 2 or large p"""
    h = synth(c, N)
    x, y = h.real, h.imag
    xm = np.minimum(x, 0)
    a2 = np.abs(h) ** 2 + eta ** 2
    d2 = xm ** 2 + y ** 2 + eta ** 2
    S1 = np.sum(a2 ** (p / 2), axis=0)
    S2 = np.sum(d2 ** (p / 2), axis=0)
    I1 = np.mean(S1 ** (1 / p))
    I2 = np.mean(S2 ** (1 / p))
    G1 = S1 ** (1 / p - 1) * a2 ** (p / 2 - 1) * h
    G2 = S2 ** (1 / p - 1) * d2 ** (p / 2 - 1) * (xm + 1j * y)
    g = G1 / I1 - G2 / I2
    return np.log(I1) - np.log(I2), analyse(g, c.shape[1])


def true_ratio(c, N, p):
    h = synth(c, N)
    d = np.sqrt(np.minimum(h.real, 0) ** 2 + h.imag ** 2)
    if p == 2:
        return np.mean(np.sqrt(np.sum(np.abs(h) ** 2, 0))) / np.mean(np.sqrt(np.sum(d ** 2, 0)))
    return np.mean(np.max(np.abs(h), 0)) / np.mean(np.max(d, 0))


def starts(n, M):
    N = 4 * M
    t = np.arange(N) / N
    out = {}
    out['random'] = rng.normal(size=(n, M)) + 1j * rng.normal(size=(n, M))
    out['random smooth'] = out['random'] / (1 + np.arange(1, M + 1)) ** 0.75
    # translates of a positive bump: indicator, slowly decaying, logarithmic (the l^infinity counterexample)
    def translates(W):
        w = np.array([W((t - j / n + 0.5) % 1 - 0.5) for j in range(n)])
        return 2 * analyse(w.astype(complex), M)
    L = np.log(max(n, 2))
    out['arcs'] = translates(lambda s: (np.abs(s) < 0.5 / n) * 1.0)
    out['power 3/4'] = translates(lambda s: (1 + n * np.abs(s)) ** -0.75)
    out['log bump'] = translates(lambda s: np.maximum(0, 1 - np.maximum(0, np.log(np.maximum(n * np.abs(s), 1e-9))) / L))
    # dyadic tree weights w_i = 2^i 1_{[2^-i-1, 2^-i)}  (disjoint, geometrically growing)
    w = np.array([2.0 ** i * ((t >= 2.0 ** (-i - 1)) & (t < 2.0 ** (-i))) for i in range(n)])
    out['tree'] = 2 * analyse(w.astype(complex), M)
    # nested weights w_i = 2^i 1_{[0, 2^-i)}
    w = np.array([2.0 ** i * (t < 2.0 ** (-i)) for i in range(n)])
    out['nested'] = 2 * analyse(w.astype(complex), M)
    return out


def ascend(c, N, p, iters=1500):
    c = c / (np.linalg.norm(c) + 1e-300)
    m1 = np.zeros_like(c)
    m2 = np.zeros(c.shape)
    best = 0
    scale = np.sqrt(np.mean(np.abs(c) ** 2))
    for it in range(1, iters + 1):
        eta = 0.3 * 0.995 ** it + 1e-3
        amp = np.mean(np.sqrt(np.sum(np.abs(synth(c, N)) ** 2, 0)))
        v, g = ratio_grad(c, N, p, eta * amp / np.sqrt(c.shape[0]))
        m1 = 0.9 * m1 + 0.1 * g
        m2 = 0.99 * m2 + 0.01 * np.abs(g) ** 2
        lr = 0.05 * scale * (0.1 + 0.9 * (1 - it / iters))
        c = c + lr * (m1 / (1 - 0.9 ** it)) / (np.sqrt(m2 / (1 - 0.99 ** it)) + 1e-12)
        if it % 25 == 0:
            best = max(best, true_ratio(c, N, p))
    return best


for p, name in ((2, "l^2"), (24, "l^infinity (control; ascent uses l^24)")):
    print("==== lattice", name)
    for n, M in ((1, 64), (2, 64), (4, 64), (8, 64), (16, 128), (32, 128), (64, 256)):
        res = {}
        for k, c in starts(n, M).items():
            res[k] = ascend(c, 4 * M, p, iters=1200 if n >= 32 else 2000)
        kbest = max(res, key=res.get)
        print("n=%3d M=%4d  best ratio %.3f (%s)   all: %s" % (n, M, res[kbest], kbest,
              ", ".join("%s %.2f" % (k, x) for k, x in res.items())), flush=True)
