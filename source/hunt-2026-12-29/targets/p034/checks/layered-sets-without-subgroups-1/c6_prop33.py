"""Proposition 3.3: (i) (5.2) of [SD] for random sets; (ii) the number of bad vectors of length l is at most 2^l |2lA-2lA|
for quasi-independent Q (exact enumeration, also in groups with torsion); (iii) sums of disjoint bad vectors are bad and
the removal of a maximal disjoint family leaves a set which is quasi-independent modulo 2A-2A."""
import itertools, random
from qlib import q_exact, make, is_qi
random.seed(5)


def ssum(A, B, add):
    return {add(a, b) for a in A for b in B}


def neg(A, add, zero):
    return {add(zero, a, -1) for a in A}


def multiples(A, L, add, zero):
    """list D[s] = sA - sA"""
    diff = ssum(A, neg(A, add, zero), add)
    D = [{zero}]
    for _ in range(L):
        D.append(ssum(D[-1], diff, add))
    return D


groups = [('Z', (None,), 40), ('Z^2', (None, None), 4), ('Z/2^5', (2,) * 5, 0), ('Z/60', (60,), 0), ('ZxZ/3', (None, 3), 9)]
tight = 0
n_i = n_ii = n_iii = 0
for name, mod, R in groups:
    add = make(mod)
    zero = tuple(0 for _ in mod)
    for rep in range(25):
        # A: random subset of a progression / of a subgroup coset
        base = tuple(random.randrange(m) if m else random.randint(-R, R) for m in mod)
        st = tuple(random.randrange(m) if m else random.randint(-R, R) for m in mod)
        N = random.randint(2, 5)
        A = set()
        cur = base
        for _ in range(N):
            A.add(cur)
            cur = add(cur, st)
        if random.random() < .5:
            A.add(tuple(random.randrange(m) if m else random.randint(-R, R) for m in mod))
        if len(A) < 2:
            continue
        D = len(ssum(A, A, add)) / len(A)
        Ds = multiples(A, 8, add, zero)
        for s in range(1, 9):
            assert len(Ds[s]) <= s ** (D ** 5) * D * D * len(A) + 1e-9
            n_i += 1
        # quasi-independent Q
        Q = []
        span = {zero}
        for _ in range(200):
            a = tuple(random.randrange(m) if m else random.randint(-3 * R, 3 * R) for m in mod)
            if a not in span:
                Q.append(a)
                span = span | ssum(span, [a], add) | ssum(span, neg([a], add, zero), add)
            if len(Q) == 7:
                break
        if len(Q) < 2:
            continue
        assert is_qi(Q, mod)
        m = len(Q)
        bad = {}
        for n in itertools.product((-1, 0, 1), repeat=m):
            l = sum(map(abs, n))
            if l == 0:
                continue
            if 2 * l >= len(Ds):
                Ds = multiples(A, 2 * m, add, zero)
            s = zero
            for x, c in zip(Q, n):
                if c:
                    s = add(s, x, c)
            if s in Ds[2 * l]:
                bad.setdefault(l, []).append(n)
        for l, B in bad.items():
            assert len(B) <= 2 ** l * len(Ds[2 * l])
            tight = max(tight, len(B) / (2 ** l * len(Ds[2 * l])))
            n_ii += 1
        allbad = [n for B in bad.values() for n in B]
        sallbad = set(allbad)
        for _ in range(200):
            if len(allbad) < 2:
                break
            a, b = random.choice(allbad), random.choice(allbad)
            if all(x == 0 or y == 0 for x, y in zip(a, b)):
                assert tuple(x + y for x, y in zip(a, b)) in sallbad
        # removal
        random.shuffle(allbad)
        used = set()
        for n in allbad:
            sup = {i for i, c in enumerate(n) if c}
            if not (sup & used):
                used |= sup
        Q2 = [Q[i] for i in range(m) if i not in used]
        assert is_qi(Q2, mod, Ds[2])
        n_iii += 1
print('(5.2):', n_i, 'cases; bad-vector bound:', n_ii, 'cases, largest quotient', round(tight, 4), '; removal:', n_iii, 'cases')
print('ALL OK')
