"""The measures N^t of Section 2 on finite groups Z/M1 x Z/M2 (all of G is enumerated).

Checked for random X', H''_x, eps, and for a real polynomial P with |u P(|u|^2)| <= 1 on |u| <= sqrt d:
 (1) N^t >= 0;
 (2) hat N^t(chi) = sum_e 8^-|e| t^e hat W_e(chi - sigma(e)), and the term e vanishes unless e in E_chi,
     where E_chi is computed combinatorially from Omega_x = D(H''_x)_0;
 (3) the mean over t of int p^t N^t is (sqrt d/8) sum_x int S_x conj(psi~(S_x));
 (4) the exact mean over t is taken over 4th roots of unity (degree in t_x is at most 2).
"""
import itertools, sys
import numpy as np
rng = np.random.default_rng(12345)


def run(M1, M2, m, d, deg):
    G = [(a, b) for a in range(M1) for b in range(M2)]
    n = M1 * M2
    A = np.array(G)

    def ch(g):
        return np.exp(2j * np.pi * (g[0] * A[:, 0] / M1 + g[1] * A[:, 1] / M2))

    def add(g, h, s=1):
        return ((g[0] + s * h[0]) % M1, (g[1] + s * h[1]) % M2)

    el = [G[i] for i in rng.permutation(n)]
    X = el[:m]
    H = [[G[i] for i in rng.permutation(n)[:d]] for _ in X]
    eps = np.exp(2j * np.pi * rng.random((m, d)))
    # polynomial P1 ~ 1/max(1,sqrt t) on [0,d] by least squares, then normalised so that |u P(|u|^2)| <= 1
    tt = np.linspace(0, d, 2001)
    P1 = np.polynomial.Polynomial.fit(tt, 1 / np.maximum(1, np.sqrt(tt)), deg).convert()
    sup = np.max(np.sqrt(tt) * np.abs(P1(tt)))
    P = P1 / (sup * 1.0001)
    D = 2 * deg + 1
    S = [sum(eps[i, k] * ch(H[i][k]) for k in range(d)) / np.sqrt(d) for i in range(m)]
    psi = [s * P(np.abs(s) ** 2) for s in S]
    assert max(np.max(np.abs(p)) for p in psi) <= 1 + 1e-9

    def hat(f):            # Fourier coefficients on the whole dual group
        F = np.fft.fft2(f.reshape(M1, M2)) / n
        return F

    # Omega_x = D-fold sums of (H''_x)_0
    Om = []
    for i in range(m):
        H0 = set(H[i]) | {(-h[0] % M1, -h[1] % M2) for h in H[i]} | {(0, 0)}
        cur = {(0, 0)}
        for _ in range(D):
            cur = {add(c, h) for c in cur for h in H0}
        assert len(cur) <= (2 * d + 1) ** D
        Om.append(cur)
    Es = list(itertools.product((-1, 0, 1), repeat=m))
    W, sig, supp = {}, {}, {}
    for e in Es:
        w = np.ones(n, complex)
        s = (0, 0)
        cur = {(0, 0)}
        for i, ei in enumerate(e):
            if ei:
                w = w * (psi[i] if ei == 1 else np.conj(psi[i]))
                s = add(s, X[i], ei)
                cur = {add(c, o) for c in cur for o in Om[i]}
        W[e], sig[e], supp[e] = hat(w), s, cur
        # spectrum of W_e inside the sum of the Omega_x
        big = {(a, b) for a in range(M1) for b in range(M2) if abs(W[e][a, b]) > 1e-9}
        assert big <= cur
    worst = 0
    tot = 0
    roots = [1, 1j, -1, -1j]
    for t in itertools.product(roots, repeat=m):
        N = np.ones(n)
        for i in range(m):
            N = N * (1 + 0.25 * np.real(t[i] * ch(X[i]) * psi[i]))
        assert N.min() > -1e-9
        Nh = hat(N.astype(complex))
        rec = np.zeros((M1, M2), complex)
        for e in Es:
            c = 8.0 ** (-sum(map(abs, e)))
            for ti, ei in zip(t, e):
                c = c * (ti ** ei)
            rec += c * np.roll(np.roll(W[e], sig[e][0], 0), sig[e][1], 1)
        worst = max(worst, np.max(np.abs(rec - Nh)))
        p = np.sqrt(d) * sum(t[i] * ch(X[i]) * S[i] for i in range(m))
        tot += np.mean(p * N)
    tot /= 4 ** m
    rhs = np.sqrt(d) / 8 * sum(np.mean(S[i] * np.conj(psi[i])) for i in range(m))
    return worst, abs(tot - rhs)


bad = 0
for (M1, M2, m, d, deg) in [(31, 1, 3, 3, 1), (64, 1, 3, 4, 1), (8, 8, 3, 3, 1), (2, 32, 4, 3, 1), (101, 1, 3, 2, 2),
                            (27, 5, 3, 4, 2), (16, 16, 4, 3, 1), (2, 2, 2, 2, 1), (12, 10, 3, 5, 2)]:
    for rep in range(3):
        a, b = run(M1, M2, m, d, deg)
        bad = max(bad, a, b)
print('largest deviation in (2), (3):', bad)
assert bad < 1e-10
print('ALL OK')
