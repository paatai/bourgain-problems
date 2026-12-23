#!/usr/bin/env python3
"""AUDIT2, check 1: brute force on the complete cube, straight from the definitions.

Independent of scripts2/verify_tree.py. A point omega is an integer bit mask over ALL vertices of the tree (not
only over the ancestors of one word), every vector x_w is tabulated on the whole cube {-1,1}^V, and every claim of
Sections 4 and 5 is tested on the table alone. Exact integers and Fractions only.

  (T1) x_w has values in {-1,0,1} and sup norm 1.
  (T2) the gate probabilities, P(G_w = 1) >= 1 - |w|/B^2 >= 1 - D/B^2.
  (T3) the energy identity E|S(w)|^2 = sum_{v<w} P(G_v = 1), for the uniform law.
  (T4) the Rademacher average, exactly, for many integer coefficient vectors, most of them without any symmetry.
  (T5) all colourings chi: V -> [M] (complete enumeration): the best flat ratio over ALL monochromatic sets,
       and the set L of Lemma 4.4.
"""
import itertools
import random
import sys
from fractions import Fraction as Fr

import numpy as np


def tree(M, D):
    V = [()]
    layer = [()]
    for _ in range(D):
        layer = [w + (j,) for w in layer for j in range(M)]
        V += layer
    return V


def table(M, D, B):
    """X[k, w] for every point k of the cube; signs: bit w of k set means eps_w = -1."""
    V = tree(M, D)
    n = len(V)
    pos = {w: i for i, w in enumerate(V)}
    N = 1 << n
    k = np.arange(N, dtype=np.int64)
    eps = np.empty((N, n), dtype=np.int8)
    for i in range(n):
        eps[:, i] = 1 - 2 * ((k >> i) & 1)
    S = {(): np.zeros((N, M), dtype=np.int8)}
    X = np.empty((N, n), dtype=np.int8)
    G = np.empty((N, n), dtype=np.int8)
    for w in V:
        s = S[w]
        g = ((s.astype(np.int32) ** 2).sum(axis=1) < B * B).astype(np.int8)
        G[:, pos[w]] = g
        X[:, pos[w]] = g * eps[:, pos[w]]
        for j in range(M):
            t = s.copy()
            t[:, j] += X[:, pos[w]]
            S[w + (j,)] = t
    return V, pos, X, G, S


def rademacher_average(X, lam):
    """Exact E_r max_omega |sum_w lam_w r_w x_w(omega)| for an integer vector lam."""
    n = X.shape[1]
    pts = np.unique(X, axis=0).astype(np.int64)
    r = np.array(list(itertools.product((1, -1), repeat=n)), dtype=np.int64)
    vals = (r * np.asarray(lam, dtype=np.int64)) @ pts.T
    return Fr(int(np.abs(vals).max(axis=1).sum()), 1 << n)


def main():
    out = []

    def log(s=""):
        print(s)
        sys.stdout.flush()
        out.append(s)

    rng = random.Random(20261222)
    for (M, D, B) in [(2, 2, 2), (1, 9, 3), (3, 1, 2), (2, 2, 3), (1, 9, 4)]:
        V, pos, X, G, S = table(M, D, B)
        n = len(V)
        N = X.shape[0]
        log(f"== M={M} D={D} B={B}: n={n} vectors on N=2^{n} points; 1-D/B^2 = {1-Fr(D, B*B)}")
        assert set(np.unique(X)) <= {-1, 0, 1}
        assert B * B <= M or (np.abs(X).max(axis=0) == 1).all()
        log("   (T1) values in {-1,0,1}, every sup norm equals 1")
        P = [Fr(int(G[:, i].sum()), N) for i in range(n)]
        for w in V:
            assert P[pos[w]] >= 1 - Fr(len(w), B * B) >= 1 - Fr(D, B * B)
        log(f"   (T2) min P(G_w=1) = {min(P)}, never below 1-|w|/B^2")
        for w, s in S.items():
            e = Fr(int((s.astype(np.int64) ** 2).sum()), N)
            assert e == sum((P[pos[w[:t]]] for t in range(len(w))), Fr(0)) <= len(w)
            assert np.abs(s).max(initial=0) <= B
        log(f"   (T3) energy identity and |S_i| <= B on all {len(S)} words, including the terminal ones")
        # (T4)
        worst = None
        trials = 0
        fam = []
        fam.append([1] * n)
        fam += [[1 if i == j else 0 for i in range(n)] for j in range(n)]
        for _ in range(60 if n <= 7 else 25):
            fam.append([rng.randint(-9, 9) for _ in range(n)])
            fam.append([rng.choice((-1, 1)) * int(1.7 ** rng.randint(0, 12)) for _ in range(n)])
            fam.append([rng.choice((0, 0, 0, 1, -1, 5)) for _ in range(n)])
        for lam in fam:
            l1 = sum(map(abs, lam))
            if l1 == 0:
                continue
            val = rademacher_average(X, lam)
            mid = sum((abs(a) * p for a, p in zip(lam, P)), Fr(0))
            assert val >= mid >= (1 - Fr(D, B * B)) * l1, (lam, val, mid)
            trials += 1
            q = val / l1
            if worst is None or q < worst[0]:
                worst = (q, lam)
        log(f"   (T4) {trials} coefficient vectors, RS average >= sum |l_w| P(G_w=1) every time;"
            f" smallest ratio found {worst[0]} = {float(worst[0]):.4f} at l={worst[1]}")
        # (T5)
        if D % M == 0 and M ** n <= 200000:
            h = D // M
            pts = np.unique(X, axis=0).astype(np.int64)
            sup = {}
            for mask in range(1, 1 << n):
                idx = [i for i in range(n) if mask >> i & 1]
                sup[mask] = int(np.abs(pts[:, idx].sum(axis=1)).max())
            worst_over_colourings = Fr(0)
            for chi in itertools.product(range(M), repeat=n):
                # best (smallest) flat ratio over all monochromatic nonempty sets
                best = Fr(10)
                for c in range(M):
                    cl = sum(1 << i for i in range(n) if chi[i] == c)
                    sub = cl
                    while sub:
                        q = Fr(sup[sub], bin(sub).count("1"))
                        best = min(best, q)
                        sub = (sub - 1) & cl
                worst_over_colourings = max(worst_over_colourings, best)
                # the set of Lemma 4.4
                w = ()
                cols = []
                path = []
                for _ in range(D + 1):
                    path.append(w)
                    cols.append(chi[pos[w]])
                    w = w + (chi[pos[w]],)
                hit = None
                for i in range(M):
                    where = [t for t in range(D + 1) if cols[t] == i]
                    if len(where) >= h + 1:
                        L = [path[t] for t in where[: h + 1]]
                        m = sum(1 << pos[v] for v in L)
                        assert sup[m] <= B and len(set(L)) == h + 1
                        hit = L
                assert hit is not None
            log(f"   (T5) all {M**n} colourings: Lemma 4.4 set found with |sum| <= B={B}, size h+1={h+1};"
                f" max over colourings of the best flat ratio = {worst_over_colourings} (Lemma: <= {Fr(B, h+1)})")
    log("ALL ASSERTIONS HOLD")
    open("a1_exact_small.out", "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
