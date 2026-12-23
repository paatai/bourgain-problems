"""Audit, part 8: direct (primal) test of (*), of the dual search a6, and of the reduction in Section 4.

(i)  Take near-extremal pairs (e, f) of the dual search a6 on the circle, put w = |f|^2 e >= 0 (int |w| = 1) and compute
     N = min int |w + h| over h in H^1_0 with frequencies 1..K.  Every h gives an upper bound for the infimum over H^1_0, so
     1/N is a valid lower bound for the constant in (*).  Duality predicts  1/N >= (1 - Q)^(-1/2)  (up to the band limit).
(ii) True minimal lifts f_k = w_k conj(B_k), B_k finite Blaschke products; certificate: int f_k B_k = ||f_k||_1.
     Compare  int |f| / min int |f + h|  with the same ratio for w (Lemma 1.1: the first one is at most the second one).

(iii) Gradient ascent on  int |w| / min int |w + h|  over w >= 0 (envelope theorem: gradient from the dual variable), i.e. a
     direct attempt to break (*).  Run with the argument "ascent".

Method: ADMM for  min mean|F + h|,  h band-limited; grid 8 (or more) times finer than needed for the band; the dual variable
gives a lower bound of the discrete problem, so convergence is controlled by the gap.  The value of the functional is
recomputed on a grid that is 4 times finer.
(A first version worked on a grid without oversampling and with the old, aliasing version of a6; it was discarded.)
Usage: python3 a8_primal.py SEED [ascent]
"""
import sys
import numpy as np

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
ascent = 'ascent' in sys.argv
sys.argv = [sys.argv[0], str(seed)]
import a6_break_star as a6                                                    # noqa: E402

rng = np.random.default_rng(100 + seed)
a6.rng = np.random.default_rng(200 + seed)


def dist_H(Ffun, K, M, iters=6000, tol=2e-4):
    """Ffun(x) -> (n, len(x)); returns (value on the fine grid, value on the grid, dual value on the grid)"""
    x = (np.arange(M) + 0.5) / M
    F = Ffun(x).astype(complex)
    shift = np.exp(-2j * np.pi * np.fft.fftfreq(M, 1.0 / M) * 0.5 / M)
    k = np.fft.fftfreq(M, 1.0 / M)
    mask = (k >= 1) & (k <= K)

    def P(X):
        G = np.fft.fft(X, axis=-1)
        G[..., ~mask] = 0
        return np.fft.ifft(G, axis=-1)
    m0 = np.sqrt((np.abs(F) ** 2).sum(0)).mean()
    rho = 2.0 / m0
    h = np.zeros_like(F)
    U = np.zeros_like(F)
    best, hb, dual = m0, h, 0.0
    for it in range(iters):
        V = F + h - U
        nv = np.sqrt((np.abs(V) ** 2).sum(0))
        G = V * np.maximum(1 - 1 / (rho * np.maximum(nv, 1e-300)), 0)
        T = G - F + U
        h = P(T)
        U = T - h
        if it % 25 == 24:
            v = np.sqrt((np.abs(F + h) ** 2).sum(0)).mean()
            if v < best:
                best, hb = v, h
            y = -rho * U
            s = max(1.0, np.sqrt((np.abs(y) ** 2).sum(0)).max())
            dual = max(dual, np.real(np.conj(y) * F).sum(0).mean() / s)
            if best - dual < tol * m0:
                break
    c = np.fft.fft(hb, axis=-1) * shift / M
    M4 = 4 * M
    H = np.zeros((F.shape[0], M4), complex)
    kk = np.arange(1, K + 1)
    H[:, kk] = c[:, kk] * np.exp(2j * np.pi * kk * 0.5 / M4)
    H = np.fft.ifft(H, axis=-1) * M4
    F4 = Ffun((np.arange(M4) + 0.5) / M4)
    return np.sqrt((np.abs(F4 + H) ** 2).sum(0)).mean(), best, dual, np.sqrt((np.abs(F4) ** 2).sum(0)).mean()


def wfun(e, phi):
    B = e.shape[-1]

    def w(x):
        f = np.exp(2j * np.pi * np.outer(x, np.arange(len(phi)))) @ phi
        return np.abs(f) ** 2 * e[:, 0, np.minimum((x * B).astype(int), B - 1)]
    return w


def vec(F, K, warm, iters, tol):
    """min mean|F + h|_2 on the grid of F, h with frequencies 1..K; returns primal value, dual value, dual function"""
    M = F.shape[1]
    k = np.fft.fftfreq(M, 1.0 / M)
    mask = (k >= 1) & (k <= K)
    m0 = np.sqrt((np.abs(F) ** 2).sum(0)).mean()
    rho = 2.0 / m0
    h, U = warm.get('h', np.zeros_like(F)), warm.get('Y', np.zeros_like(F)) / rho
    for it in range(iters):
        V = F + h - U
        G = V * np.maximum(1 - 1 / (rho * np.maximum(np.sqrt((np.abs(V) ** 2).sum(0)), 1e-300)), 0)
        T = G - F + U
        h = np.fft.fft(T, axis=-1)
        h[:, ~mask] = 0
        h = np.fft.ifft(h, axis=-1)
        U = T - h
        if it % 25 == 24:
            y = -rho * U
            y = y / max(1.0, np.sqrt((np.abs(y) ** 2).sum(0)).max())
            prim, dual = np.sqrt((np.abs(F + h) ** 2).sum(0)).mean(), np.real(np.conj(y) * F).sum(0).mean()
            if prim - dual < tol * m0:
                break
    warm['h'], warm['Y'] = h, U * rho
    return prim, dual, y


def ascent_star(n, kind, K=256, M=2048, steps=250):
    x = (np.arange(M) + 0.5) / M
    freq = np.fft.fftfreq(M, 1.0 / M)
    if kind == 'a6':
        S = a6.Model('circle', 64, 32, 1024)
        e, phi = a6.start(S, n, 'random smooth')
        Q, e, phi = a6.climb(S, e, phi, 100)
        W = wfun(e, phi)(x)
    elif kind == 'tree':
        W = np.array([((x >= 2.0 ** -(k + 1)) & (x < 2.0 ** -k)) * 2.0 ** (k * rng.uniform(0.6, 1)) for k in range(n)])
    elif kind == 'arcs':
        W = np.array([np.floor(x * n) == k for k in range(n)]).astype(float) * np.abs(2 * np.sin(np.pi * x)) ** -rng.uniform(0, 0.9)
    else:
        W = np.array([np.exp(-(((x - rng.random() + 0.5) % 1 - 0.5) / s) ** 2) / s for s in 10 ** rng.uniform(-2.3, -0.7, size=n)])
    W = W + 1e-3 * W.mean()
    warm, first = {}, None
    for it in range(steps):
        a = np.sqrt((W ** 2).sum(0))
        prim, dual, y = vec(W.astype(complex), K, warm, 400, 1e-3)
        first = first or a.mean() / prim
        g = (W / np.maximum(a, 1e-12) / a.mean() - y.real / prim) * a.mean()
        W = W * np.exp(np.clip(2 * g, -0.7, 0.7)) + 1e-7 * W.mean()
        W = np.maximum(np.fft.ifft(np.fft.fft(W, axis=-1) * np.exp(-(freq / 150.0) ** 2), axis=-1).real, 0)
        W = W / np.sqrt((W ** 2).sum(0)).mean()
    # value on a grid 4 times finer (W is band-limited up to 1e-20 before the positive part; interpolate and take it again)
    c = np.fft.fft(W, axis=-1) * np.exp(-2j * np.pi * freq * 0.5 / M) / M

    def w(t):
        H = np.zeros((n, len(t)), complex)
        for j in np.nonzero(np.abs(c).max(0) > 1e-14)[0]:
            H += c[:, j:j + 1] * np.exp(2j * np.pi * freq[j] * t)
        return np.maximum(H.real, 0)
    v, p, d, one = dist_H(w, K, 4096, iters=3000, tol=1e-3)
    return first, one / v


if __name__ == '__main__' and ascent:
    print("(iii) seed", seed, " ascent on int|w| / min int|w + h|,  w >= 0,  h with frequencies 1..256: start -> end")
    for n in (1, 2, 4, 8, 16, 32):
        print("n=%2d  " % n + "   ".join("%s %.3f->%.3f" % ((kind,) + ascent_star(n, kind)) for kind in ('a6', 'tree', 'arcs', 'bumps')), flush=True)
    sys.exit()

if __name__ == '__main__':
    print("seed", seed)
    S = a6.Model('circle', 64, 32, 1024)
    for n in (1, 2, 3, 8, 32):
        best = (-1,)
        for kind in ('random smooth', 'intervals', 'geometric intervals', 'random labels') * 2:
            e, phi = a6.start(S, n, kind)
            Q, e, phi = a6.climb(S, e, phi, 200)
            if Q > best[0]:
                best = (Q, e, phi)
        Q, e, phi = best
        v, p, d, one = dist_H(wfun(e, phi), 256, 4096)
        print("(i)  n=%2d  int|w| = %.4f   dual bound (1-Q)^(-1/2) = %.4f   primal ratio int|w|/int|w+h| = %.4f   (discrete problem: primal %.4f, dual %.4f)"
              % (n, one, (1 - Q) ** -0.5, one / v, p, d), flush=True)

    for n in (2, 4, 8, 16):
        out = []
        for trial in range(4):
            if trial % 2 == 0:
                deg = int(rng.choice([4, 12, 30]))
                A = (rng.normal(size=(n, deg)) + 1j * rng.normal(size=(n, deg))) / np.sqrt(deg)
                q = rng.choice([1, 2])

                def w(x, A=A, q=q):
                    return np.abs((A @ np.exp(2j * np.pi * np.outer(np.arange(A.shape[1]), x))).real) ** q
            else:
                e, phi = a6.start(S, n, 'random smooth')
                Q, e, phi = a6.climb(S, e, phi, 80)
                w = wfun(e, phi)
            zer = [0.9 * np.sqrt(rng.random(int(rng.integers(1, 6)))) * np.exp(2j * np.pi * rng.random()) for _ in range(n)]

            def f(x, w=w, zer=zer):
                z = np.exp(2j * np.pi * x)
                B = np.stack([np.prod([(z - a) / (1 - np.conj(a) * z) for a in zs], axis=0) for zs in zer])
                return w(x) * np.conj(B)
            v1, p1, d1, a1 = dist_H(f, 192, 4096)
            v2, p2, d2, a2 = dist_H(w, 256, 4096)
            assert abs(a1 - a2) < 1e-12
            out.append((a1 / v1, a2 / v2, (p1 - d1) / a1, (p2 - d2) / a2))
        print("(ii) n=%2d  ratio for f_k = w_k conj(B_k) / ratio for w_k (relative gaps): " % n
              + "   ".join("%.4f / %.4f (%.0e, %.0e)" % x for x in out), flush=True)
