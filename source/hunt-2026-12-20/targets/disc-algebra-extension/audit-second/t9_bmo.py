"""Corollary 11(c): the maps j: X_n -> dyadic BMO and e: BMO -> X_n for n = 1, 2 (second audit of P027).

Haar coefficients are stored per level l: array of length 2^l with <b, h_J>, |J| = 2^-l.
"""
import numpy as np

rng = np.random.default_rng(1)


def bmo(c):
    """sup_I ( |I|^-1 sum_{J subset I} |<b,h_J>|^2 )^(1/2), exact for finitely many levels."""
    L = len(c)
    s = np.zeros(2 ** (L - 1)); best = 0.0
    for l in range(L - 1, -1, -1):
        if l < L - 1:
            s = s.reshape(-1, 2).sum(1)
        s = s + abs(c[l]) ** 2
        best = max(best, (s * 2.0 ** l).max())
    return best ** 0.5


def run(n):
    N = 4 ** (n + 1); G = n * N; q = int(np.log2(G)); assert 2 ** q == G
    L = n * q + 1
    norm = lambda x: max(abs(x).max(), (sum(abs(x) ** 2) / N) ** 0.5)
    lab = {i * q: np.arange(2 ** (i * q)) % G for i in range(1, n + 1)}   # last q binary digits = label

    def j(x):
        c = [np.zeros(2 ** l, complex) for l in range(L)]
        for l, s in lab.items():
            c[l] = 2.0 ** (-l / 2) * x[s]
        return c

    def e(c):
        out = np.zeros(G, complex)
        for l, s in lab.items():
            w = N * 2.0 ** (-l) * (2.0 ** (l / 2) * c[l])
            out += np.bincount(s, w.real, G) + 1j * np.bincount(s, w.imag, G)
        return out

    rj = re = err = 0.0
    for t in range(200 if n == 1 else 60):
        k = rng.integers(1, G + 1)
        x = np.zeros(G, complex); x[rng.permutation(G)[:k]] = np.exp(2j * np.pi * rng.random(k)) * rng.random(k) ** rng.choice([0, 1])
        rj = max(rj, bmo(j(x)) / norm(x)); err = max(err, abs(e(j(x)) - x).max())
        b = [(rng.standard_normal(2 ** l) + 1j * rng.standard_normal(2 ** l)) * 2.0 ** (-l * rng.choice([0.5, 1.0])) * rng.random() for l in range(L)]
        if t % 2:
            b = [abs(v) * (rng.random(v.shape) < 0.1) for v in b]
        re = max(re, norm(e(b)) / bmo(b))
    x = np.ones(G)
    print(f"n={n} N={N} nN={G} q={q}: max ||j(x)||/||x|| = {rj:.4f} (bound sqrt2; x = 1: {bmo(j(x))/norm(x):.4f}), "
          f"max ||e(b)||/||b|| = {re:.4f} (bound 1), |e(j(x)) - x| <= {err:.1e}")


run(1)
run(2)
