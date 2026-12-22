"""Comparison of the final version, difference 1.

Statement: if D in a finite abelian group H is not k-connected, then the proof of Proposition 7.1 of Green and Sanders
(arXiv:math/0611286, pp. 19-20), applied to f = 1_{D x {1}} on G = H x Z/N, N = k+2, gives Theorem 1(ii).

The program follows that proof step by step, with a_j = (x_j,1) for a violating tuple x_1,...,x_k in D:
 (a) 0 is not in D x {1};  a_1,...,a_k are dissociated;  no further element of D x {1} is in their span;
 (b) the Riesz product p (p^ = prod (1 + Re a_j)) has p^ >= 0 and ||p||_A = p(0) = 1;
 (c) f p = (1/2) sum of the point masses at the a_j;
 (d) a_i + a_j = a_l + a_m only in the three cases printed there: (i,j) = (l,m), (i,j) = (m,l), or i = j and l = m;
 (e) ||1_D||_A(H) = ||f||_A(G) >= ||f p||_A(G) >= sqrt(k/12);
 (f) sqrt(k/48) for A = D and for A = H \\ D.
||.||_A is the sum of the absolute values of the Fourier coefficients (FFT).  Groups and tuples are random (fixed seed).
"""
import itertools
import random

import numpy as np

random.seed(1812)


def norm_A(a):
    return np.abs(np.fft.fftn(a)).sum() / a.size


def comb(mods, xs, eta):
    return tuple(sum(e * x[c] for e, x in zip(eta, xs)) % m for c, m in enumerate(mods))


def run(mods, k, wanted):
    E = list(itertools.product(*[range(m) for m in mods]))
    etas = list(itertools.product((-1, 0, 1), repeat=k))
    found = 0
    smallest = np.inf
    for _ in range(200 * wanted):
        if found == wanted:
            break
        xs = random.sample(E, k)
        bad = {comb(mods, xs, e) for e in etas if sum(e) == 1 and sum(map(abs, e)) >= 3}
        if bad & set(xs):
            continue
        found += 1
        q = random.random()
        D = set(xs) | {y for y in E if y not in bad and random.random() < q}

        N = k + 2
        gmods = tuple(mods) + (N,)
        a = [x + (1,) for x in xs]
        f = np.zeros(gmods)
        for d in D:
            f[d + (1,)] = 1
        zero = (0,) * len(gmods)
        assert f[zero] == 0
        p = np.zeros(gmods)
        for e in etas:
            y = comb(gmods, a, e)
            assert y != zero or not any(e)
            assert f[y] == 0 or y in a
            p[y] += 2.0 ** -sum(map(abs, e))
        phat = np.fft.fftn(p)
        assert abs(phat.imag).max() < 1e-9 and phat.real.min() > -1e-9
        assert abs(p[zero] - 1) < 1e-12 and abs(norm_A(p) - 1) < 1e-9

        half = np.zeros(gmods)
        for y in a:
            half[y] = 0.5
        assert np.array_equal(f * p, half)

        for i, j, l, m in itertools.product(range(k), repeat=4):
            if comb(gmods, (a[i], a[j]), (1, 1)) == comb(gmods, (a[l], a[m]), (1, 1)):
                assert (i, j) in ((l, m), (m, l)) or (i == j and l == m)

        ind = np.zeros(mods)
        for d in D:
            ind[d] = 1
        nD = norm_A(ind)
        assert abs(nD - norm_A(f)) < 1e-9
        nfp = norm_A(f * p)
        assert nD >= nfp - 1e-9 and nfp >= (k / 12) ** 0.5 - 1e-9
        for s in (ind, 1 - ind):
            assert norm_A(s) >= (k / 48) ** 0.5 - 1e-9
        smallest = min(smallest, nfp / (k / 12) ** 0.5)
    assert found
    print(f"H = {str(mods):18s} k = {k}: {found:3d} violating tuples, min ||f p||_A / sqrt(k/12) = {smallest:.3f}")


for mods, ks in [((8,), (3,)), ((2, 2, 2), (3, 4)), ((2, 4), (3,)), ((3, 3), (3,)), ((25,), (3, 4)), ((2,) * 5, (3, 4, 5, 6)),
                 ((4, 9), (3, 4)), ((101,), (3, 4, 5)), ((5, 5, 5), (3, 4, 5)), ((2, 2, 64), (3, 4, 5, 6))]:
    for k in ks:
        run(mods, k, 60)
print("all assertions passed")
