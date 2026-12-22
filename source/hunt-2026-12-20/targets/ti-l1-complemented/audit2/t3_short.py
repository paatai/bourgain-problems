#!/usr/bin/env python3
"""Test of SHORT-SECTIONS-frozen-1415.md (Proposition 4', (3.4), Proposition 5').

Part 1.  Uses the class of sets B of t1_types.py (S computed exactly).  For every set B outside the coset ring the program
runs Proposition 3, takes the point p, and checks Proposition 4'(b) for the words with coefficient sum 1:
    if p in [B\\C], every word sum eps_j x_j with sum eps_j = 1 and at least 3 letters lies outside B;
    if p in [C\\B], every such word lies in B.
It also records whether the same holds for the words with coefficient sum -1, 0, 2, 3 (it need not; this shows that the
average against exp(-i theta) is really needed when kappa is dropped).

Part 2.  Explicit finite groups (Z/m)^N: builds P_a from its definition (average over theta, exact quadrature), checks the
Fourier coefficients in (3.4), the norm bound ||P_a||_1 <= 2 and (3.5).
"""
import itertools, math, random, sys, time
import numpy as np
from t1_types import Model


def words_ok(M, D, v, r, maxlen=9):
    """values of 1_B on the words with a letters +x_j and b letters -x_j,   x_j = v e + (far-out copy of r)"""
    n, addt, negt = M.n, M.addt, M.negt
    pos = [M.zero]
    for _ in range(maxlen):
        pos.append(addt[pos[-1]][r])
    neg = [M.zero]
    for _ in range(maxlen):
        neg.append(addt[neg[-1]][negt[r]])
    val = {}
    for a in range(maxlen + 1):
        for b in range(maxlen + 1 - a):
            if a + b == 0:
                continue
            tot = tuple(((a - b) * w) % s.m for w, s in zip(v, M.sorts))
            val[a, b] = D[addt[M.cellv[tot]][addt[pos[a]][neg[b]]]]
    return val


def part1():
    random.seed(1415)
    tests = [("Z2, K=3, exhaustive", [(2, 3)], None),
             ("Z2, K=5, exhaustive", [(2, 5)], None),
             ("Z3, K=2, exhaustive", [(3, 2)], None),
             ("Z3, K=3, exhaustive", [(3, 3)], None),
             ("Z4, K=2, exhaustive", [(4, 2)], None),
             ("Z2 x Z2, K=(2,1), exhaustive", [(2, 2), (2, 1)], None),
             ("Z2 x Z2, K=2,2, random", [(2, 2), (2, 2)], 2000),
             ("Z2 x Z3, K=(2,2), random", [(2, 2), (3, 2)], 600),
             ("Z4, K=3, random", [(4, 3)], 1000),
             ("Z5, K=3, random", [(5, 3)], 400),
             ("Z6, K=2, random", [(6, 2)], 400)]
    grand = 0
    for name, spec, cnt in tests:
        t0 = time.time()
        M = Model(spec)
        n = M.n
        if cnt is None:
            it = (tuple((k >> i) & 1 for i in range(n)) for k in range(1, 2 ** n))
        else:
            it = (tuple(1 if random.random() < q else 0 for _ in range(n))
                  for q in (random.choice((0.1, 0.25, 0.5)) for _ in range(cnt)))
        tot = out = 0
        side = {'B\\C': 0, 'C\\B': 0}
        needed = {s: 0 for s in (-3, -2, -1, 0, 2, 3)}
        for D in it:
            if not any(D):
                continue
            tot += 1
            res = M.run(list(D), checks=False)
            if res['ring']:
                continue
            out += 1
            v, cellp = res['p']
            r = M.idx[cellp]
            val = words_ok(M, D, v, r)
            inB = (res['side'] == 'B\\C')
            side[res['side']] += 1
            assert val[1, 0] == (1 if inB else 0)
            for (a, b), x in val.items():
                if a - b == 1 and a + b >= 3:
                    assert x == (0 if inB else 1), ("Prop. 4'(b) fails", name, D, res, (a, b))
            for s in needed:
                if any(x != (0 if inB else 1) for (a, b), x in val.items() if a - b == s and a + b >= 2):
                    needed[s] += 1
        grand += out
        print(f"{name}: sets {tot}, outside the coset ring {out}, p in B\\C: {side['B\\C']}, p in C\\B: {side['C\\B']}; "
              f"Prop. 4'(b) holds for all; {time.time() - t0:.1f} s")
        print("     number of sets for which some word (>= 2 letters) with coefficient sum s lies on the wrong side:",
              {s: k for s, k in needed.items()})
        sys.stdout.flush()
    print("sets outside the coset ring tested:", grand)


def part2():
    rng = np.random.default_rng(5)
    print("\nPart 2: P_a in finite groups")
    for m, N, xs, name in [
        (2, 6, [(1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, 1)], "(Z/2)^6, three disjoint pairs"),
        (2, 5, [(1, 1, 0, 0, 0), (1, 0, 1, 0, 0), (1, 0, 0, 1, 0), (1, 0, 0, 0, 1)], "(Z/2)^5, r_0 r_j"),
        (3, 4, [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)], "(Z/3)^4, coordinates"),
        (4, 3, [(2, 0, 0), (0, 2, 0), (0, 0, 2)], "(Z/4)^3, elements of order 2"),
        (4, 4, [(1, 0, 0, 0), (1, 2, 0, 0), (1, 0, 2, 0), (1, 0, 0, 2)], "(Z/4)^4, x_0 + elements of order 2 (2x_j = c)"),
        (5, 3, [(1, 0, 0), (0, 1, 0), (0, 0, 1)], "(Z/5)^3, coordinates")]:
        n = len(xs)
        T = np.array(list(itertools.product(range(m), repeat=N)))
        chars = [np.exp(2j * np.pi * (T @ np.array(x)) / m) for x in xs]
        # (a) of Prop. 4': x_eps != 0 for eps != 0
        words = {}
        zero = tuple([0] * N)
        diss = True
        for eps in itertools.product((-1, 0, 1), repeat=n):
            w = tuple(int(c) for c in (np.array(eps) @ np.array(xs)) % m)
            words.setdefault(w, []).append(eps)
            if w == zero and any(eps):
                diss = False
        W = {w for w, l in words.items() if any(sum(e) == 1 and sum(map(abs, e)) >= 3 for e in l)}
        units = {tuple(c % m for c in x) for x in xs}
        worst = 0.0
        err = 0.0
        ratio = 0.0
        for trial in range(200):
            a = np.exp(2j * np.pi * rng.random(n)) * (1 if trial % 2 else rng.random(n) ** 0.5)
            K = n + 3
            P = np.zeros(len(T), complex)
            for k in range(K):
                th = 2 * np.pi * k / K
                R = np.ones(len(T))
                for aj, e in zip(a, chars):
                    R = R * (1 + (np.exp(1j * th) * aj * e).real)
                P += 2 * np.exp(-1j * th) * R / K
            worst = max(worst, np.abs(P).mean())
            # Fourier coefficients
            for g in itertools.product(range(m), repeat=N):
                c = (P * np.exp(-2j * np.pi * (T @ np.array(g)) / m)).mean() if (g in words or trial == 0) else 0
                if g in units and g not in W:
                    err = max(err, abs(c - a[[tuple(q % m for q in x) for x in xs].index(g)]))
                elif g not in W:
                    err = max(err, abs(c))
            b = rng.normal(size=n) + 1j * rng.normal(size=n)
            gg = sum(bj * e for bj, e in zip(b, chars))
            ratio = max(ratio, np.sqrt((np.abs(gg) ** 2).mean()) / np.abs(gg).mean())
        print(f"{name}: (a) holds: {diss}; units in W: {len(units & W)}; max ||P_a||_1 = {worst:.4f}; "
              f"max error of (3.4) = {err:.1e}; max ||g||_2/||g||_1 = {ratio:.3f}")


if __name__ == "__main__":
    part1()
    part2()
