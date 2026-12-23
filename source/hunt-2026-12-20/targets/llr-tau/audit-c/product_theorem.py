"""[BGGT], Theorem 8.1, for two isomorphic factors (auditor's code; this theorem replaces [SGV], Proposition 8, in repair R1).

G = L x L, L = PSL(2,5), |G| = 3600.  Sets A are symmetric and contain 1.

Part A, the proof.  A projects onto both factors.  G2 = 1 x L.
  (a) A^4 meets G2 only in 1  =>  A is the graph of an automorphism (a proper subgroup).
  (b) otherwise A^6 contains a full conjugacy class of G2, and A^(6M+1) = G, M = covering number of L.
  Sets: the graph of an automorphism al in which k pairs (x, al(x)) are replaced by (x, y'), (x', al(x)) with random x', y'
  (then symmetrised), so that both projections stay onto; k = 0, 1, 2, 3, 5, 20, 60.

Part B, the statement.  K = |A^3|/|A|.  Smallest C with |A| >= |G|/K^C or |A n xH| >= |A|/K^C for a maximal H:
  C(A) = min( log(|G|/|A|), min_H log(|A|/max_x|A n xH|) ) / log K.   (If K = 1, A is a subgroup and the claim is trivial.)
  Printed: the largest C(A) for several kinds of sets.  "naive": the same with "A is small" in place of the second alternative,
  min(log(|G|/|A|), log|A|)/log K, only for sets A that generate G.  This is hypothesis (ii) of [BGGT], Proposition 3.1.
"""
import itertools
import numpy as np

rng = np.random.default_rng(11)
p = 5


def canon(g):
    g = tuple(x % p for x in g)
    return min(g, tuple(-x % p for x in g))


def mm(g, h):
    a, b, c, d = g
    e, f, i, j = h
    return canon((a * e + b * i, a * f + b * j, c * e + d * i, c * f + d * j))


E = sorted({canon(g) for g in itertools.product(range(p), repeat=4) if (g[0] * g[3] - g[1] * g[2]) % p == 1})
n = len(E)
ix = {g: i for i, g in enumerate(E)}
mul = np.array([[ix[mm(g, h)] for h in E] for g in E])
e = ix[canon((1, 0, 0, 1))]
inv = np.array([int(np.flatnonzero(mul[i] == e)[0]) for i in range(n)])
assert n == 60

# automorphisms of L: conjugation by PGL(2,5), diag(2,1) represents the outer class
def conj_matrix(g):
    a, b, c, d = g
    det = pow((a * d - b * c) % p, -1, p)
    gi = (d * det, -b * det, -c * det, a * det)
    return np.array([ix[mm(mm(g, x), gi)] for x in E])


autos = np.unique(np.array([conj_matrix(g) for g in itertools.product(range(p), repeat=4)
                            if (g[0] * g[3] - g[1] * g[2]) % p]), axis=0)
assert len(autos) == 120 and all((al[mul] == mul[al][:, al]).all() for al in autos)


def generated(gens):
    S = np.zeros(n, dtype=bool)
    S[e] = True
    fr = [e]
    while fr:
        new = {int(mul[x, g]) for x in fr for g in gens}
        fr = [y for y in new if not S[y]]
        S[fr] = True
    return S


subs = {generated((a, b)).tobytes() for a in range(n) for b in range(n)}
subs = [np.frombuffer(s, dtype=bool) for s in subs]
proper = [s for s in subs if s.sum() < n]
maximal = [s for s in proper if not any((s <= t).all() and s.sum() < t.sum() for t in proper)]
assert sorted(int(s.sum()) for s in maximal) == [6] * 10 + [10] * 6 + [12] * 5
cosetlabel = [np.array([int(np.flatnonzero(s[mul[inv[x]]])[0]) for x in range(n)]) for s in maximal]  # least element of xM

classes = []
left = set(range(n)) - {e}
while left:
    x = min(left)
    c = {int(mul[mul[g, x], inv[g]]) for g in range(n)}
    classes.append(np.array(sorted(c)))
    left -= c


def covering(c):
    P, k = np.zeros(n, dtype=bool), 1
    P[c] = True
    while not P.all():
        Q = np.zeros(n, dtype=bool)
        for x in c:
            Q[mul[x][P]] = True
        P, k = Q, k + 1
    return k


M = max(covering(c) for c in classes)


def prod(A, B):
    """A*B for boolean (n,n) arrays"""
    R = np.zeros((n, n), dtype=bool)
    if A.sum() > B.sum():          # (AB)^-1 = B^-1 A^-1
        return prod(B[inv][:, inv], A[inv][:, inv])[inv][:, inv]
    for x, y in zip(*np.nonzero(A)):
        R |= B[mul[inv[x]]][:, mul[inv[y]]]
        if R.all():
            break
    return R


def sym(A):
    A = A | A[inv][:, inv]
    A[e, e] = True
    return A


def power(A, k):
    R, B = None, A
    while k:
        if k & 1:
            R = B if R is None else prod(R, B)
        k >>= 1
        if k:
            B = prod(B, B)
    return R


def part_a():
    count = {"automorphism": 0, "class in A^6": 0}
    for trial in range(400):
        al = autos[rng.integers(len(autos))]
        k = int(rng.choice([0, 1, 1, 1, 2, 3, 5, 20, 60]))
        A = np.zeros((n, n), dtype=bool)
        A[np.arange(n), al] = True
        for x in rng.choice(np.delete(np.arange(n), e), size=min(k, n - 1), replace=False):
            A[x, al[x]] = False
            A[x, rng.integers(n)] = A[rng.integers(n), al[x]] = True
        A = sym(A)
        assert A.any(axis=0).all() and A.any(axis=1).all()
        A4 = power(A, 4)
        T = np.flatnonzero(A4[e])
        if len(T) == 1:
            assert (A.sum(axis=1) == 1).all()
            f = A.argmax(axis=1)
            assert (f[mul] == mul[f][:, f]).all()
            count["automorphism"] += 1
        else:
            A6 = prod(A4, prod(A, A))
            for c in classes:
                if np.intersect1d(T, c).size:
                    assert A6[e, c].all()
            assert power(A6, M)[e].all() and prod(A, power(A6, M)).all()
            count["class in A^6"] += 1
    return count


def quotients(A):
    a = int(A.sum())
    A3 = prod(A, prod(A, A))
    K = A3.sum() / a
    if A3.sum() == a:
        return None
    best = 0
    m1, m2 = A.sum(axis=1), A.sum(axis=0)
    for lab in cosetlabel:
        best = max(best, np.bincount(lab, weights=m1).max(), np.bincount(lab, weights=m2).max())
    X, Y = np.nonzero(A)
    for al in autos:
        best = max(best, np.bincount(mul[Y, inv[al[X]]]).max())
    lk = np.log(K)
    B = A3
    while True:
        B2 = prod(B, B)
        if B2.sum() == B.sum():
            break
        B = B2
    naive = min(np.log(n * n / a), np.log(a)) / lk if B.all() else -1.0
    return min(np.log(n * n / a), np.log(a / best)) / lk, naive, K, a


def rand_elems(k):
    A = np.zeros((n, n), dtype=bool)
    A[rng.integers(n, size=k), rng.integers(n, size=k)] = True
    return A


def sub_of_G():
    """a random proper subgroup of G of product or graph type"""
    t = rng.integers(3)
    if t == 0:
        s, r = subs[rng.integers(len(subs))], subs[rng.integers(len(subs))]
        return np.outer(s, r)
    A = np.zeros((n, n), dtype=bool)
    s = np.flatnonzero(subs[rng.integers(len(subs))] if t == 1 else np.ones(n, dtype=bool))
    A[s, autos[rng.integers(120)][s]] = True
    return A


def part_b():
    kinds = {
        "balls S^k": lambda: power(sym(rand_elems(int(rng.integers(1, 4)))), int(rng.integers(1, 9))),
        "subgroup + few elements": lambda: sym(sub_of_G() | rand_elems(int(rng.integers(1, 4)))),
        "H Y H": lambda: (lambda H: prod(prod(H, sym(rand_elems(1))), H))(sub_of_G()),
        "random sets": lambda: sym(rand_elems(int(2 ** rng.uniform(0, 11)))),
        "small x large": lambda: np.outer(np.isin(np.arange(n), (lambda g, h: [e, g, inv[g], h, inv[h]])(*rng.integers(n, size=2))), np.ones(n, dtype=bool)),
        "G minus few": lambda: ~sym(rand_elems(int(rng.integers(1, 30)))) | sym(np.zeros((n, n), dtype=bool)),
    }
    print(f"{'kind of set':26s} {'sets':>5s} {'max C(A)':>9s} {'(K, |A|) there':>18s} {'max naive':>10s}")
    for name, make in kinds.items():
        rows = [q for q in (quotients(make()) for _ in range(250)) if q]
        w = max(rows)
        print(f"{name:26s} {len(rows):5d} {w[0]:9.3f} {'(%.2f, %d)' % (w[2], w[3]):>18s} {max(r[1] for r in rows):10.3f}   ({sum(r[1] >= 0 for r in rows)} sets generate G)", flush=True)


if __name__ == "__main__":
    print(f"L = PSL(2,5), covering number M = {M}, {len(maximal)} maximal subgroups, {len(autos)} automorphisms")
    print("Part A:", part_a(), "- all assertions hold", flush=True)
    part_b()
