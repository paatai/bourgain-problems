"""Section 4 of the note, own check of the shorter count (exact arithmetic for the counts).

For a set D in a finite abelian group H and k >= 3 a tuple (x_1,...,x_k) in D^k is called violating if x_eta is not in D for all
eta in {-1,0,1}^k with sum 1 and at least three nonzero entries.
For every violating tuple that is found:
 1. (4.1): x_eta != 0 for all eta != 0 with sum 0; the x_j are different.
 2. The solutions of x_i + x_j = x_l + x_m that are not trivial have i = j and l = m.  Their number is at most k(k-1),
    and the number of all solutions is at most 3k^2 - 2k.
 3. nu * P = f, as identity of Fourier coefficients: the coefficient of e_y in P is 2 * sum of 2^(-|eta|) over sigma(eta) = 1,
    x_eta = y; it is multiplied by 1_D(y).
 4. ||P||_1 <= 2 through the sum over sigma(eta) = 0, x_eta = 0.
 5. For the group H x Z/N, N = k+2, and D x {1}: the elements (x_j,1) are dissociated, no other element of D x {1} is in their
    span, and the Riesz product has the value exactly 1/2 at (x_j,1).  So the argument of Green and Sanders gives sqrt(k/12) too.
 6. ||1_D|| >= sqrt(k/12) and ||1_A|| >= sqrt(k/48) for A = D and A = H \\ D, with the norm computed by FFT.
"""
import itertools, random
from fractions import Fraction
import numpy as np
random.seed(20261222)

def elems(mods): return list(itertools.product(*[range(m) for m in mods]))
def lin(mods, xs, eta):
    return tuple(sum(e*x[c] for e, x in zip(eta, xs)) % mods[c] for c in range(len(mods)))
def norm(mods, D):
    a = np.zeros(mods)
    for d in D: a[d] = 1
    return np.abs(np.fft.fftn(a)).sum()/a.size
ETA = {k: [e for e in itertools.product((-1, 0, 1), repeat=k)] for k in range(3, 8)}
SIG1 = {k: [(e, sum(map(abs, e))) for e in ETA[k] if sum(e) == 1] for k in ETA}
SIG0 = {k: [(e, sum(map(abs, e))) for e in ETA[k] if sum(e) == 0] for k in ETA}

def violating(mods, D, xs):
    k = len(xs)
    return all(not (w >= 3 and lin(mods, xs, e) in D) for e, w in SIG1[k])

stats = {}
def check(mods, D, xs, with_norm=True):
    k = len(xs); zero = tuple(0 for _ in mods)
    assert all(x in D for x in xs) and violating(mods, D, xs)
    # 1
    for e, w in SIG0[k]:
        if w: assert lin(mods, xs, e) != zero
    assert len(set(xs)) == k
    # 2
    add = lambda a, b: tuple((s + t) % m for s, t, m in zip(a, b, mods))
    S = {}
    for i in range(k):
        for j in range(k): S.setdefault(add(xs[i], xs[j]), []).append((i, j))
    total = extra = 0
    for v in S.values():
        for (i, j) in v:
            for (l, m) in v:
                total += 1
                if (i, j) != (l, m) and (i, j) != (m, l):
                    assert not {i, j} & {l, m}
                    assert i == j and l == m
                    extra += 1
    assert total == 2*k*k - k + extra and extra <= k*(k - 1) and total <= 3*k*k - 2*k
    # 3 and 4
    P = {}
    for e, w in SIG1[k]:
        y = lin(mods, xs, e); P[y] = P.get(y, Fraction(0)) + 2*Fraction(1, 2**w)
    f = {y: c for y, c in P.items() if y in D}
    assert f == {x: Fraction(1) for x in xs}
    assert 2*sum(Fraction(1, 2**w) for e, w in SIG0[k] if lin(mods, xs, e) == zero) == 2
    # 5
    N = k + 2; mods2 = tuple(mods) + (N,); xs2 = [x + (1,) for x in xs]; D2 = {d + (1,) for d in D}
    R = {}
    for e in ETA[k]:
        y = lin(mods2, xs2, e)
        if any(e): assert any(y)                        # dissociated
        R[y] = R.get(y, Fraction(0)) + Fraction(1, 2**sum(map(abs, e)))
    span_in_D2 = {y for y in R if y in D2}
    assert span_in_D2 == set(xs2)                        # no further element: not k-arithmetically connected
    assert all(R[x] == Fraction(1, 2) for x in xs2)
    # 6
    if with_norm:
        nD = norm(mods, D); nC = norm(mods, set(elems(mods)) - set(D))
        assert nD >= (k/12)**.5 - 1e-9 and nD >= (k/48)**.5 and nC >= (k/48)**.5 - 1e-9
    s = stats.setdefault((mods, k), [0, 0, 0]); s[0] += 1; s[1] = max(s[1], total); s[2] = max(s[2], extra)

# all subsets of small groups, k = 3, all violating tuples up to order
for mods in [(5,), (6,), (7,), (8,), (9,), (2, 2, 2), (2, 4), (3, 3)]:
    E = elems(mods)
    for r in range(3, len(E) + 1):
        for D in itertools.combinations(E, r):
            D = set(D)
            for xs in itertools.combinations(sorted(D), 3):
                if violating(mods, D, xs): check(mods, D, xs)
# larger groups: random elements, D = the largest and the smallest possible set and a random set between them
for mods, ks in [((64,), (3, 4, 5)), ((2,)*7, (3, 4, 5, 6, 7)), ((4, 4, 4), (3, 4, 5)), ((3,)*5, (3, 4, 5)), ((2, 2, 2, 27), (3, 4, 5)), ((997,), (3, 4, 5, 6)), ((2, 1000), (3, 4, 5, 6))]:
    E = elems(mods)
    for k in ks:
        found = tries = 0
        while found < 40 and tries < 4000:
            tries += 1
            xs = random.sample(E, k)
            bad = {lin(mods, xs, e) for e, w in SIG1[k] if w >= 3}
            if bad & set(xs): continue
            full = set(E) - bad
            for D in (set(xs), full, set(xs) | {y for y in full if random.random() < .5}): check(mods, D, xs)
            found += 1
        assert found
for (mods, k), (cnt, tot, ex) in stats.items():
    print(f"group {str(mods):22s} k={k}: {cnt:7d} violating tuples, max number of solutions {tot:4d} <= 3k^2-2k = {3*k*k-2*k:4d}, not trivial {ex}")
# the inequality of Green and Sanders with the factor 3 needs more than "dissociated": 2*5 = 1+9 in Z
S = [1, 5, 9]
assert all(sum(e*s for e, s in zip(eta, S)) != 0 for eta in ETA[3] if any(eta)) and 2*5 == 1 + 9
print("{1,5,9} is dissociated in Z and 2*5 = 1+9; it is excluded in Section 4, because 1+9-5 = 5 is in D")
print("all assertions passed")
