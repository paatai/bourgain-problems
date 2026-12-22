"""Audit, part 10: end-to-end test of Theorem 1 (nothing from the proof is used).

For x_1, ..., x_n in L^1/H^1_0 (n small, all signs enumerated) compute
     R = Exp || sum eps_k sigma(x_k) ||_1  /  Exp || sum eps_k x_k ||_{L^1/H^1_0}.
sigma(x_k) and the quotient norms are computed by ADMM (minimise the L^1 norm over h in H^1_0 with frequencies 1..K); the
dual variable gives a certificate, the largest relative gap is printed.
Families:
  poly      x_k = q(random trigonometric polynomial with frequencies <= 0)
  lacunary  x_k = q(z^(-3^k)) with random coefficients
  bumps     x_k = q(w_k), w_k >= 0 bumps of random position and width
  tree      x_k = q(w_k conj(B_k)), w_k = normalised indicators of adjacent dyadic arcs, B_k Blaschke products
  mixed     x_k = q(w_k conj(B_k)), w_k = |random polynomial|^p
then gradient ascent on log R over w_k >= 0 with B_k fixed (envelope theorem: gradient from the dual variables).
Second part (argument "large"): n = 8, 16, 32 with 48 random sign vectors for the ascent and 256 fresh ones for the value.
Usage: python3 a10_theorem1_end_to_end.py SEED [large]
"""
import itertools
import sys
import numpy as np

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(seed)
M, K = 2048, 256
z = np.exp(2j * np.pi * (np.arange(M) + 0.5) / M)
freq = np.fft.fftfreq(M, 1.0 / M)
mask = (freq >= 1) & (freq <= K)


def P(X):
    G = np.fft.fft(X, axis=-1)
    G[..., ~mask] = 0
    return np.fft.ifft(G, axis=-1)


def best(F, iters=6000, tol=1e-4, warm=None):
    """rows of F are independent scalar problems; returns (F + h, norms, dual functions y with |y| <= 1, max gap)"""
    m0 = np.abs(F).mean(-1, keepdims=True)
    rho = 2.0 / m0
    h = np.zeros_like(F)
    U = np.zeros_like(F)
    if warm:
        h, U = warm['h'], warm['Y'] / rho
    for it in range(iters):
        V = F + h - U
        a = np.abs(V)
        G = V * np.maximum(1 - 1 / (rho * np.maximum(a, 1e-300)), 0)
        T = G - F + U
        h = P(T)
        U = T - h
        if it % 50 == 49:
            prim = np.abs(F + h).mean(-1)
            y = -rho * U
            y = y / np.maximum(1.0, np.abs(y).max(-1, keepdims=True))
            dual = (np.conj(y) * F).real.mean(-1)
            gap = ((prim - dual) / m0[:, 0]).max()
            if gap < tol:
                break
    if warm is not None:
        warm['h'], warm['Y'] = h, U * rho
    return F + h, prim, y, gap


def signs(n):
    return np.array([(1,) + s for s in itertools.product((1, -1), repeat=n - 1)])


def ratio(F, S, minimal=False):
    g1 = 0.0
    if minimal:
        f = F
    else:
        f, _, _, g1 = best(F)
    num = np.abs(S @ f).mean()
    _, nrm, y, g2 = best(S @ F)
    return num / nrm.mean(), f, y, nrm, max(g1, g2)


def blaschke(deg):
    B = np.full(M, np.exp(2j * np.pi * rng.random()))
    for _ in range(deg):
        a = 0.9 * np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
        B = B * (z - a) / (1 - np.conj(a) * z)
    return B


def family(kind, n):
    t = np.arange(M) / M
    if kind == 'poly':
        D = int(rng.choice([3, 10, 40]))
        C = (rng.normal(size=(n, D)) + 1j * rng.normal(size=(n, D))) * (1 + np.arange(D)) ** -rng.choice([0, 0.5, 1.0])
        return C @ np.stack([z ** -j for j in range(D)]), None
    if kind == 'lacunary':
        return np.stack([(rng.normal() + 1j * rng.normal()) * z ** -(3 ** k) for k in range(n)]), None
    if kind == 'bumps':
        W = []
        for _ in range(n):
            s = 10 ** rng.uniform(-2, -0.7)
            d = np.abs((t - rng.random() + 0.5) % 1 - 0.5)
            W.append(np.exp(-(d / s) ** 2) / s)
        return np.array(W).astype(complex), np.ones((n, M), complex)
    B = np.stack([blaschke(int(rng.integers(0, 4))) for _ in range(n)])
    if kind == 'tree':
        W = np.array([((t >= 2.0 ** -(k + 1)) & (t < 2.0 ** -k)) * 2.0 ** (k * rng.uniform(0.5, 1)) + 1e-3 for k in range(n)])
    else:
        C = rng.normal(size=(n, 12)) + 1j * rng.normal(size=(n, 12))
        W = np.abs(C @ np.stack([z ** j for j in range(12)])) ** rng.choice([1, 2])
    return W * np.conj(B), B


def ascend(F, B, S, steps=60, final=None):
    """F = w conj(B), w >= 0: multiplicative ascent on log R"""
    W = np.abs(F)
    top, step, warm = 0, 1.0, {}
    for _ in range(steps):
        F = W * np.conj(B)
        A = S @ F
        num = np.abs(A).mean()
        _, nrm, y, gap = best(A, iters=1500, tol=1e-3, warm=warm)
        R = num / nrm.mean()
        top = max(top, R)
        ph = A / np.maximum(np.abs(A), 1e-12)
        g1 = np.einsum('sk,sm->km', S, np.conj(ph)).astype(complex)
        g2 = np.einsum('sk,sm->km', S, np.conj(y)).astype(complex)
        g = (g1 * np.conj(B)).real / len(S) / num - (g2 * np.conj(B)).real / len(S) / nrm.mean()
        g = g * W.mean()
        W = W * np.exp(np.clip(step * g * 3, -1, 1)) + 1e-9
        W = np.maximum(np.fft.ifft(np.fft.fft(W, axis=-1) * np.exp(-(freq / 150.0) ** 2), axis=-1).real, 0) + 1e-9
        W = W / W.mean()
    F = W * np.conj(B)
    if final is not None:
        return ratio(F, final, minimal=True)[0]
    R, _, _, _, gap = ratio(F, S, minimal=True)
    return max(top, R)


if __name__ == '__main__':
    print("seed", seed, " M =", M, " K =", K)
    if 'large' in sys.argv:
        for n in (4, 8, 16, 32):
            out = []
            for kind in ('bumps', 'tree', 'mixed'):
                F, B = family(kind, n)
                S1 = rng.choice([-1.0, 1.0], size=(48, n))
                S2 = rng.choice([-1.0, 1.0], size=(256, n))
                out.append("%s %.3f->%.3f" % (kind, ratio(F, S2, minimal=True)[0], ascend(F, B, S1, steps=80, final=S2)))
            print("n=%2d  R, random signs:  " % n + "   ".join(out), flush=True)
        sys.exit()
    # exact check: x_1 = q(1), x_2 = q(1/z): ratio (4/pi)/(5/4)
    F = np.stack([np.ones(M, complex), 1 / z])
    R, _, _, nrm, gap = ratio(F, signs(2))
    print("example 0.4: R = %.6f, expected (4/pi)/(5/4) = %.6f, quotient norms %s, gap %.1e" % (R, 16 / (5 * np.pi), nrm, gap))
    for n in (2, 3, 4, 6):
        S = signs(n).astype(float)
        out = []
        for kind in ('poly', 'lacunary', 'bumps', 'tree', 'mixed'):
            r0, r1, gm = 0, 0, 0
            for _ in range(5 if n < 6 else 2):
                F, B = family(kind, n)
                R, f, y, nrm, gap = ratio(F, S, minimal=B is not None)
                r0, gm = max(r0, R), max(gm, gap)
                if B is not None and _ < 2:
                    r1 = max(r1, ascend(F, B, S))
            out.append("%s %.3f%s (gap %.0e)" % (kind, r0, "" if B is None else "->%.3f" % r1, gm))
        print("n=%d  largest R:  " % n + "   ".join(out), flush=True)
