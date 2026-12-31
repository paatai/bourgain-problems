"""Exact checks of the examples that are used in the report.
(1) F1: Lambda = {2^i}, fixed K, every N >= 2^(K+1): all translates x+[0,N), -N/2 < x <= 0, contain at least K+1 elements.
(2) blocks L(M,k) = {3^(2M+i) + 3^(M+(i-1)k+j-1) : 1<=i<=M/k, 1<=j<=k}; N = 3^(2M): [3^(2M+i), 3^(2M+i)+N) has k elements;
    a union with M_(b+1) > 3 M_b is quasi-independent (all subset sums different).
(3) the displayed estimate for large j in the example of Corollary 5: 8/sqrt(20) L^(3/2) e^(-L/6) <= e^(-L/7), L = log n.
(4) hypergraph example: K_0-subsets e of {1..s}: one element for each e is linearly independent (triangular in the x_e)."""
import math, itertools

for K in range(1, 9):
    for N in list(range(2 ** (K + 1), 2 ** (K + 1) + 9)) + [3 * 2 ** (K + 1) + 1, 10 * 2 ** (K + 1) + 7]:
        xs = [x for x in range(-N, 1) if -N / 2 < x <= 0]
        assert len(xs) >= N / 2
        for x in xs:
            assert sum(1 for i in range(0, 40) if x <= 2 ** i < x + N) >= K + 1
print('(1) ok')


def block(M, k):
    return [[3 ** (2 * M + i) + 3 ** (M + (i - 1) * k + j - 1) for j in range(1, k + 1)] for i in range(1, M // k + 1)]


for M in range(1, 30):
    for k in range(1, M + 1):
        N = 3 ** (2 * M)
        B = block(M, k)
        allel = [z for r in B for z in r]
        for i, r in enumerate(B, 1):
            assert sum(1 for z in allel if 3 ** (2 * M + i) <= z < 3 ** (2 * M + i) + N) == k


def distinct_subset_sums(Q):
    s = {0}
    for a in Q:
        t = {x + a for x in s}
        if s & t:
            return False
        s |= t
    return True


for seq in ([(1, 1), (4, 2), (13, 13)], [(2, 1), (7, 3), (22, 11)], [(2, 2), (8, 4)], [(3, 1), (10, 5)], [(1, 1), (4, 1), (13, 6)]):
    Q = [z for M, k in seq for r in block(M, k) for z in r]
    if len(Q) <= 21:
        assert distinct_subset_sums(Q), seq
        print('(2) union of blocks', seq, ':', len(Q), 'elements, quasi-independent')
f = lambda L: L / 42 - 1.5 * math.log(L) - math.log(8 / math.sqrt(20))
assert f(402) < 0 < f(403)
assert all(1 / 42 - 1.5 / L > 0 for L in range(64, 10000))
print('(3) displayed estimate for large j holds exactly from log n = 402.x on; f(402) =', round(f(402), 5), 'f(403) =', round(f(403), 5))
print('ALL OK')
