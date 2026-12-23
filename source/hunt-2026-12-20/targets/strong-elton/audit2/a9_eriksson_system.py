#!/usr/bin/env python3
"""AUDIT2, check 10 (credit): the seeded system of L. Eriksson, ARR-2026-2BW50K12FP9PRBJT, Section 2, eqs. (4)-(6).

Question: does his own system X_w = 1_{H_w} eps_w (before the normalisation by A) satisfy the hypothesis of Problem 10.5
with gamma = p = s/(s+1)?  At a fixed seed z choose eps_w = sgn(l_w) r_w; then sum l_w r_w X_w = sum |l_w| 1_{H_w}, and the
average over z and r is p |l|_1.

Exact integer arithmetic, written from the paper, no code shared with scripts2/.
Prefixes are enumerated as in the paper: histories (seed, signs at the strict ancestors), seed first, +1 before -1; H_w is
the set of the first s 2^d safe histories.
"""
import itertools
import random
from fractions import Fraction as F

random.seed(105)


def words(r, D):
    for d in range(D + 1):
        yield from itertools.product(range(r), repeat=d)


def build(s, r, h, B):
    D = r * h
    assert B * B >= s * D
    H = {}

    def state(w, z, sg):
        S = [0] * r
        for t in range(len(w)):
            if (z, sg[:t]) in H[w[:t]]:
                S[w[t]] += sg[t]
        return S

    for w in words(r, D):
        d = len(w)
        safe = [(z, sg) for z in range(s + 1) for sg in itertools.product((1, -1), repeat=d)
                if sum(x * x for x in state(w, z, sg)) < B * B]
        assert len(safe) >= s * 2 ** d, "Lemma 2 fails: not enough safe histories"
        H[w] = set(safe[: s * 2 ** d])
    for w in itertools.product(range(r), repeat=D + 1):
        for z in range(s + 1):
            for sg in itertools.product((1, -1), repeat=D + 1):
                assert max(map(abs, state(w, z, sg))) <= B
    return D, H


def check(s, r, h, B, nvec):
    D, H = build(s, r, h, B)
    V = list(words(r, D))
    n, idx = len(V), {w: i for i, w in enumerate(V)}
    p = F(s, s + 1)
    pts = []
    for z in range(s + 1):
        for eps in itertools.product((1, -1), repeat=n):
            row = []
            for w in V:
                sg = tuple(eps[idx[w[:t]]] for t in range(len(w)))
                row.append(eps[idx[w]] if (z, sg) in H[w] else 0)
            pts.append(row)
    for i in range(n):
        assert max(abs(q[i]) for q in pts) == 1
        assert F(sum(q[i] != 0 for q in pts), len(pts)) == p
    vecs = [[1] * n] + [[random.randint(-9, 9) for _ in range(n)] for _ in range(nvec)]
    vecs += [[0] * i + [1] + [0] * (n - 1 - i) for i in range(n)]
    worst = None
    for l in vecs:
        L1 = sum(map(abs, l))
        if L1 == 0:
            continue
        tot = 0
        for r_ in itertools.product((1, -1), repeat=n):
            a = [x * y for x, y in zip(l, r_)]
            tot += max(abs(sum(x * y for x, y in zip(a, q))) for q in uniq(pts))
        ratio = F(tot, 2 ** n * L1)
        assert ratio >= p, (l, ratio)
        if worst is None or ratio < worst[0]:
            worst = (ratio, l)
    bad = 0
    for chi in itertools.product(range(r), repeat=n):
        w, seq = (), []
        for _ in range(D + 1):
            seq.append(w)
            w = w + (chi[idx[w]],)
        i = next(c for c in range(r) if sum(chi[idx[v]] == c for v in seq) >= h + 1)
        L = [idx[v] for v in seq if chi[idx[v]] == i][: h + 1]
        assert max(abs(sum(q[k] for k in L)) for q in pts) <= B
        bad += 1
    print(f"s={s} r={r} h={h} B={B}: n={n}, {len(pts)} points; P(H_w) = {p} and sup norm 1 for every w, |S_i| <= B; "
          f"RS average >= p|l|_1 for {len(vecs)} vectors, smallest ratio {worst[0]} = {float(worst[0]):.4f} "
          f"at {worst[1]}; Lemma 3 on all {bad} colourings")


_cache = {}


def uniq(pts):
    k = id(pts)
    if k not in _cache:
        _cache[k] = sorted(set(map(tuple, pts)))
    return _cache[k]


if __name__ == "__main__":
    check(1, 2, 1, 2, 25)
    check(2, 2, 1, 2, 25)
    check(3, 2, 1, 3, 25)
    check(1, 1, 6, 3, 25)
    check(2, 1, 6, 4, 25)
    print("ALL ASSERTIONS HOLD")
