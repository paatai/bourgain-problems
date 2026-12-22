#!/usr/bin/env python3
"""AUDIT2, check 6: the complex version (Theorem 1C).

(i)  Exact arithmetic in Z[i] (K = 4) and in the Eisenstein integers Z[zeta_6] (K = 6). For every word w (up to length
     DMAX) and EVERY choice of the phases c_v in mu_K at the strict prefixes, the law of (r_v c_v)_v with independent
     signs r_v is the law Q of omega(r) in Proposition 5.1. Check
         E_Q |S(w)|^2 = sum_{v<w} Q(G_v = 1),   Q(G_w = 0) <= |w| / B^2.
(ii) Exact: |S_i(w)| < B+1 on the whole of mu_K^V, and the sup norm of x_w is 1.
(iii) Rademacher average of the 7-vertex tree (M=2, D=2, B=2) for complex, non-symmetric coefficients, K = 4, 6, 8,
     by enumeration of all points and all r (floating point; the margins are far above rounding errors):
         E_r || sum l_w r_w x_w || >= sum_w Re(l_w c_w) Q(G_w=1) >= cos(pi/K) (1-D/B^2) |l|_1.
     A random and a local search try to push the ratio below the bound.
"""
import cmath
import itertools
import math
import os
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

# lattice coordinates: element a + b*t with t = i (K=4) or t = zeta_6 (K=6)
UNITS = {
    4: [(1, 0), (0, 1), (-1, 0), (0, -1)],
    6: [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)],  # 1, z, z^2 = z-1, -1, -z, 1-z
}
NORM = {4: lambda a, b: a * a + b * b, 6: lambda a, b: a * a + a * b + b * b}  # |a + b zeta_6|^2 = a^2 + ab + b^2


def words(M, D):
    layer = [()]
    V = [()]
    for _ in range(D):
        layer = [w + (j,) for w in layer for j in range(M)]
        V += layer
    return V


def run(w, eps, K, B, M):
    S = [(0, 0)] * M
    gates = []
    for t, letter in enumerate(w):
        g = sum(NORM[K](*z) for z in S) < B * B
        gates.append(g)
        if g:
            a, b = S[letter]
            S[letter] = (a + eps[t][0], b + eps[t][1])
    n2 = [NORM[K](*z) for z in S]
    return n2, gates


def main():
    out = []

    def log(s):
        print(s, flush=True)
        out.append(s)

    # sanity of the unit tables
    z6 = cmath.exp(1j * math.pi / 3)
    for k, (a, b) in enumerate(UNITS[6]):
        assert abs((a + b * z6) - z6 ** k) < 1e-12 and NORM[6](a, b) == 1

    for K, M, DMAX, B in [(4, 2, 4, 2), (4, 2, 4, 3), (4, 3, 3, 2), (6, 2, 3, 2), (6, 2, 4, 3)]:
        U = UNITS[K]
        ncheck = 0
        worst = Fr(1)
        worst_uniform = Fr(1)
        maxabs2 = 0
        for w in words(M, DMAX + 1):
            if len(w) <= DMAX:
                for c in itertools.product(range(K // 2), repeat=len(w)):  # c and -c give the same law
                    tot = 0
                    openpref = [0] * (len(w) + 1)
                    N = 2 ** len(w)
                    for r in itertools.product((0, K // 2), repeat=len(w)):
                        n2, gates = run(w, [U[(a + b) % K] for a, b in zip(c, r)], K, B, M)
                        s = sum(n2)
                        tot += s
                        for t, g in enumerate(gates):
                            openpref[t] += g
                        openpref[len(w)] += s < B * B
                    assert Fr(tot, N) == Fr(sum(openpref[:len(w)]), N) and tot <= len(w) * N
                    q = Fr(openpref[len(w)], N)
                    assert q >= 1 - Fr(len(w), B * B)
                    worst = min(worst, q)
                    ncheck += 1
            if K ** len(w) <= 8000:
                for e in itertools.product(range(K), repeat=len(w)):
                    n2, _ = run(w, [U[k] for k in e], K, B, M)
                    maxabs2 = max(maxabs2, max(n2, default=0))
        assert maxabs2 < (B + 1) ** 2
        log(f"(i,ii) K={K} M={M} B={B}, words up to length {DMAX}: {ncheck} pairs (word, phases): energy identity exact under"
            f" the law of omega(r); min Q(G_w=1) = {worst} >= {1 - Fr(DMAX, B*B)}; max |S_i|^2 = {maxabs2} < (B+1)^2 = {(B+1)**2}")

    # (iii)
    M, D, B = 2, 2, 2
    V = words(M, D)
    n = len(V)
    pos = {w: i for i, w in enumerate(V)}
    rng = np.random.default_rng(5)
    R = np.array([r for r in itertools.product((1, -1), repeat=n) if r[0] == 1], dtype=float)
    for K in (4, 6, 8):
        roots = np.exp(2j * np.pi * np.arange(K) / K)
        # X_w(zeta omega) = zeta X_w(omega) for zeta in mu_K, so the phase at the root may be fixed to 1
        idx = np.array([(0,) + t for t in itertools.product(range(K), repeat=2)], dtype=np.int64)
        inner = roots[idx]
        S = {(): np.zeros((len(idx), 2), dtype=complex)}
        X = np.zeros((len(idx), n), dtype=complex)
        G = np.zeros((len(idx), n))
        for w in V:
            g = (np.abs(S[w]) ** 2).sum(axis=1) < B * B - 1e-9
            G[:, pos[w]] = g
            if len(w) < D:
                X[:, pos[w]] = np.where(g, inner[:, pos[w]], 0)
                for j in range(2):
                    t = S[w].copy()
                    t[:, j] += X[:, pos[w]]
                    S[w + (j,)] = t
        pats = np.unique(G[:, 3:], axis=0)
        sels = [np.nonzero((G[:, 3:] == p).all(axis=1))[0] for p in pats]
        full = None
        if K == 4:  # complete list of the K^7 points, to test the fast routine against the definition
            pts = roots[np.array(list(itertools.product(range(K), repeat=n)), dtype=np.int64)]
            full = np.zeros_like(pts)
            S = {(): np.zeros((len(pts), 2), dtype=complex)}
            for w in V:
                g = (np.abs(S[w]) ** 2).sum(axis=1) < B * B - 1e-9
                full[:, pos[w]] = np.where(g, pts[:, pos[w]], 0)
                if len(w) < D:
                    for j in range(2):
                        t = S[w].copy()
                        t[:, j] += full[:, pos[w]]
                        S[w + (j,)] = t

        def leaf_vertices(c):
            """vertices of the Minkowski sum of the polygons c_k * conv(mu_K) (c_k != 0)"""
            c = c[np.abs(c) > 0]
            if len(c) == 0:
                return np.zeros(1, dtype=complex)
            crit = np.sort(np.mod(np.add.outer(np.angle(c), (2 * np.arange(K) + 1) * np.pi / K).ravel(), 2 * np.pi))
            mid = (crit + np.append(crit[1:], crit[0] + 2 * np.pi)) / 2
            dirs = np.exp(-1j * mid)
            best = ((c[:, None, None] * roots[None, :, None]) * dirs[None, None, :]).real.argmax(axis=1)
            return (c[:, None] * roots[best]).sum(axis=0)

        def average(l):
            tot = 0.0
            for r in R:
                c = l * r
                a = X[:, :3] @ c[:3]
                tot += max(np.abs(a[sel][:, None] + leaf_vertices(p * c[3:])[None, :]).max() for p, sel in zip(pats, sels))
            return tot / len(R)

        if full is not None:
            for _ in range(5):
                l = (rng.normal(size=n) + 1j * rng.normal(size=n)) * rng.integers(0, 2, size=n)
                slow = np.mean([np.abs(full @ (l * r)).max() for r in R])
                assert abs(slow - average(l)) < 1e-9

        def lower(l):
            ang = np.angle(l)
            c = roots[np.round(-ang * K / (2 * np.pi)).astype(int) % K]
            re = (l * c).real
            assert (re >= np.abs(l) * math.cos(math.pi / K) - 1e-12).all()
            tot = 0.0
            for r in itertools.product((1, -1), repeat=3):  # only the signs at inner vertices matter for the gates
                S = {(): np.zeros(2, dtype=complex)}
                for w in V:
                    g = (np.abs(S[w]) ** 2).sum() < B * B - 1e-9
                    tot += re[pos[w]] * g
                    if len(w) < D:
                        for j in range(2):
                            t = S[w].copy()
                            t[j] += r[pos[w]] * c[pos[w]] * g
                            S[w + (j,)] = t
            return tot / 8

        bound = math.cos(math.pi / K) * (1 - D / B ** 2)
        worst = (9, None)
        cnt = 0
        for trial in range(200):
            l = rng.normal(size=n) + 1j * rng.normal(size=n)
            if trial % 3 == 1:
                l *= rng.integers(0, 2, size=n)
            if trial % 3 == 2:
                l *= 3.0 ** rng.integers(-3, 4, size=n)
            l1 = np.abs(l).sum()
            if l1 == 0:
                continue
            f, lo = average(l), lower(l)
            assert f >= lo - 1e-9 and lo >= bound * l1 - 1e-9
            cnt += 1
            if f / l1 < worst[0]:
                worst = (f / l1, l / l1)
        l = worst[1].copy()
        cur = worst[0]
        step = 0.5
        for it in range(1500):
            m = l + step * np.abs(l).mean() * (rng.normal(size=n) + 1j * rng.normal(size=n)) * (rng.random(n) < 0.5)
            m /= np.abs(m).sum()
            f = average(m)
            assert f >= bound - 1e-9
            if f < cur:
                cur, l = f, m
            elif it % 100 == 99:
                step *= 0.7
        log(f"(iii) K={K}: {cnt} random complex vectors, bound respected; smallest ratio after local search {cur:.4f}"
            f" (claimed lower bound cos(pi/K)(1-D/B^2) = {bound:.4f})")
    open(os.path.join(HERE, "a6_complex.out"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
