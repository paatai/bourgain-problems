"""Check of the note p010-approximate-idempotents (sha256 5aa6b120...), Section 4 and the sentence on
Green and Sanders (GS08, proof of Proposition 7.1).  Written by the agent of AUDIT-3.md.

A tuple x_1..x_k is "violating" for some set D containing it if and only if no x_eta with sigma(eta) = 1,
|eta| >= 3 is one of the x_j (smallest D = {x_j}, largest D = complement of these x_eta).
For every violating tuple (translated to x_1 = 0, sorted; all of them in small groups, random ones for larger k):
  A  (4.1): x_eta != 0 for eta != 0, sigma(eta) = 0
  B  the solutions of x_i + x_j = x_l + x_m: 2k^2 - k trivial ones, all others have i = j, l = m; at most 3k^2 - 2k
  C  a_j = (x_j, 1) in H x Z_N, N = k + 2: dissociated, and no other point of D x {1} (D largest) in the span
  D  their Riesz product p on H x Z_N has p(a_j) = 1/2, sum of p^ = 1, p^ >= 0
  E  ||1_D||_A = ||1_{D x {1}}||_A, and ||1_{D x {1}} p||_A lies between sqrt(k/12) and ||1_D||_A
"""
import itertools
import math
import random
import sys

import numpy as np

random.seed(3)
EPS = 1e-9


class Group:
    def __init__(self, mods):
        self.mods = tuple(mods)
        self.elements = list(itertools.product(*[range(m) for m in mods]))

    def comb(self, eta, xs):
        return tuple(sum(e * x[c] for e, x in zip(eta, xs)) % m for c, m in enumerate(self.mods))


def etas(k):
    return list(itertools.product((-1, 0, 1), repeat=k))


def anorm(values):
    """sum of the absolute values of the Fourier coefficients on a finite group"""
    return float(np.abs(np.fft.fftn(values)).sum() / values.size)


def examine(G, xs, E, numeric):
    k = len(xs)
    X = set(xs)
    if len(X) < k:
        # a repetition x_i = x_m gives x_i - x_m + x_j = x_j, so the tuple cannot be violating
        assert any(sum(e) == 1 and sum(map(abs, e)) >= 3 and G.comb(e, xs) in X for e in E)
        return None
    bad = {G.comb(e, xs) for e in E if sum(e) == 1 and sum(map(abs, e)) >= 3}
    if bad & X:
        return None
    # A
    for e in E:
        if sum(e) == 0 and any(e):
            assert any(G.comb(e, xs)), ('A', G.mods, xs, e)
    # B
    sums = {}
    for i in range(k):
        for j in range(k):
            sums.setdefault(G.comb([(i == t) + (j == t) for t in range(k)], xs), []).append((i, j))
    total = other = 0
    for s in sums.values():
        for (i, j) in s:
            for (l, m) in s:
                total += 1
                if sorted((i, j)) != sorted((l, m)):
                    other += 1
                    assert i == j and l == m, ('B', G.mods, xs, i, j, l, m)
    assert total - other == 2 * k * k - k and total <= 3 * k * k - 2 * k, ('B', G.mods, xs, total)
    doubles = {G.comb([2 * (i == t) for t in range(k)], xs) for i in range(k)}
    assert (total == 3 * k * k - 2 * k) == (len(doubles) == 1)
    # C
    N = k + 2
    H = Group(G.mods + (N,))
    a = [x + (1,) for x in xs]
    zero = (0,) * len(H.mods)
    A = set(a)
    for e in E:
        y = H.comb(e, a)
        if any(e):
            assert y != zero, ('C dissociated', G.mods, xs, e)
        if y[-1] == 1 and y not in A:
            assert y[:-1] in bad, ('C span', G.mods, xs, e)
    # D, E
    if numeric:
        p = np.zeros(H.mods)
        for e in E:
            p[H.comb(e, a)] += 2.0 ** (-sum(map(abs, e)))
        ph = np.fft.fftn(p) / p.size
        assert abs(ph.imag).max() < EPS and ph.real.min() > -EPS and abs(ph.real.sum() - 1) < EPS
        assert all(abs(p[y] - 0.5) < EPS for y in a)
        rest = [x for x in G.elements if x not in bad and x not in X]
        for D in (X, X | set(rest), X | {x for x in rest if random.random() < 0.5}):
            f = np.zeros(G.mods)
            F = np.zeros(H.mods)
            for x in D:
                f[x] = 1
                F[x + (1,)] = 1
            n1, n2, n3 = anorm(f), anorm(F), anorm(F * p)
            assert abs(n1 - n2) < 1e-7
            assert math.sqrt(k / 12) - 1e-9 <= n3 <= n2 + 1e-9, ('E', G.mods, xs, n3, n2)
    return total


def main():
    print('exhaustive: group, k, violating tuples (x_1 = 0), number of solutions min/max, 2k^2-k, 3k^2-2k')
    small = [((n,), 3) for n in range(5, 15)] + [((n,), 4) for n in range(8, 18)]
    small += [((2, 2, 2), 3), ((2, 2, 2), 4), ((2, 4), 3), ((3, 3), 3), ((2, 6), 3), ((4, 4), 3), ((3, 9), 3),
              ((2, 2, 2, 2), 4), ((2, 2, 2, 2), 5), ((2, 2, 4), 4), ((3, 3, 3), 4), ((4, 4), 4)]
    for mods, k in small:
        G = Group(mods)
        E = etas(k)
        res = []
        # violation and the counts do not depend on translations and on the order of the x_j
        for n, rest in enumerate(itertools.combinations_with_replacement(G.elements, k - 1)):
            t = examine(G, (G.elements[0],) + rest, E, numeric=(n % 7 == 0))
            if t is not None:
                res.append(t)
        if res:
            print(f'  {mods!s:14} {k}  {len(res):6d}  {min(res):4d} {max(res):4d}  {2*k*k-k:4d} {3*k*k-2*k:4d}')
        else:
            print(f'  {mods!s:14} {k}  none')
    print('random: group, k, violating tuples, number of solutions min/max, 2k^2-k, 3k^2-2k')
    for mods, k, tries in [((2,) * 7, 6, 300), ((2, 2, 2, 2, 4), 5, 400), ((4, 4, 4), 5, 400), ((2,) * 8, 7, 60),
                           ((997,), 6, 150), ((3,) * 5, 5, 300), ((2, 500), 5, 300), ((4,) * 5, 7, 40)]:
        G = Group(mods)
        E = etas(k)
        res = []
        for n in range(tries):
            xs = tuple(random.choice(G.elements) for _ in range(k))
            t = examine(G, xs, E, numeric=False)
            if t is not None:
                res.append(t)
        print(f'  {mods!s:26} {k}  {len(res):5d}  {min(res)} {max(res)}  {2*k*k-k} {3*k*k-2*k}')
    # GS08: the three cases in the proof of Proposition 7.1 are not all cases for dissociated elements
    for N in (16, 17, 101):
        G = Group((N,))
        xs = ((1,), (5,), (9,))
        dis = all(any(G.comb(e, xs)) for e in etas(3) if any(e))
        A = set(xs)
        span = {G.comb(e, xs) for e in etas(3)} & A
        print(f'Z_{N}: {{1,5,9}} dissociated: {dis}; 5+5 = 1+9: {(5 + 5) % N == (1 + 9) % N}; span meets the set in {len(span)} points')
    worst = 0
    count = 0
    for N in range(8, 40):
        G = Group((N,))
        for m in (3, 4):
            for c in itertools.combinations(range(1, N), m):
                if N > 22 and random.random() > 0.02:
                    continue
                xs = tuple((v,) for v in c)
                if not all(any(G.comb(e, xs)) for e in etas(m) if any(e)):
                    continue
                count += 1
                extra = 0
                for i in range(m):
                    for l in range(m):
                        for q in range(m):
                            if l != q and (2 * c[i] - c[l] - c[q]) % N == 0:
                                extra += 2
                assert extra <= 4 * m
                worst = max(worst, extra / m)
    print(f'dissociated sets with 3 or 4 elements in Z_N, N < 40: {count}; further solutions at most {worst:g} m (bound 4 m)')
    print('all assertions passed')


if __name__ == '__main__':
    sys.exit(main())
