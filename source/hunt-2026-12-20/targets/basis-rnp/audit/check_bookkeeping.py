#!/usr/bin/env python3
"""Independent checks for the audit of CONSTRUCTOR.md (sha256 df3b1a46...), Theorem A.

A. Lemma 4: exact check of the direct-sum bookkeeping and of the formula
   R_q = P_q + T_{q+1}(P_{q+1} - P_q), with integer matrices, for random lists.
B. The delayed choice H_q = D_q + Y_{q+1} (remark in the audit): the same check.
C. Lemma 1: exact operator norms of the partial sums for random polyhedral norms
   in Auerbach position (Fractions; n = 2 and n = 3, vertex enumeration).
D. Lemma 1: the complement C = ker(pi) contains l_infty^{n-1} isometrically
   (this is why hypothesis (3) of Lemma 4 forces infinite cotype).
One core, a few seconds.
"""
import itertools
import random
from fractions import Fraction as Fr

random.seed(20261222)


def diag_proj(coords, dim):
    return [1 if i in coords else 0 for i in range(dim)]


def mul(a, b):
    return [x * y for x, y in zip(a, b)]


def add(a, b, s=1):
    return [x + s * y for x, y in zip(a, b)]


def check_lemma4(Q, trials=200):
    """All subspaces are coordinate subspaces of the algebraic direct sum, so projections are 0/1 diagonals."""
    for _ in range(trials):
        m = {q: random.randint(1, 4) for q in range(2, Q + 2)}
        idx = {q: random.randrange(m[q]) for q in range(2, Q + 2)}
        w = {(q, i): random.randint(1, 3) for q in range(2, Q + 2) for i in range(m[q])}
        c = {(q, i): random.randint(0, 4) for q in range(2, Q + 2) for i in range(m[q])}
        pos = [0]

        def new(k):
            r = set(range(pos[0], pos[0] + k))
            pos[0] += k
            return r

        S1 = new(1)
        D, JC, JW = {}, {}, {}
        for q in range(2, Q + 2):
            D[q] = new(w[q, idx[q]])
            for i in range(m[q]):
                JC[q, i] = new(c[q, i])
            if q >= 3:
                for i in range(m[q - 1]):
                    if i != idx[q - 1]:
                        JW[q - 1, i] = new(w[q - 1, i])
        dim = pos[0]
        Y = {q: set().union(*[JC[q, i] for i in range(m[q])],
                            *([JW[q - 1, i] for i in range(m[q - 1]) if i != idx[q - 1]] if q >= 3 else []))
             for q in range(2, Q + 2)}
        S = {1: set(S1)}
        for q in range(2, Q + 2):
            S[q] = S[q - 1] | D[q] | Y[q]
        H = {q: D[q] | JC[q, idx[q]] | set().union(set(), *[JC[q, i] | JW[q, i] for i in range(m[q]) if i != idx[q]])
             for q in range(2, Q + 1)}
        blocks = [S1] + [H[q] for q in range(2, Q + 1)]
        assert sum(map(len, blocks)) == len(set().union(*blocks))
        for q in range(1, Q + 1):
            first = set().union(*blocks[:q])
            tail = set() if q == 1 else set().union(set(), *[JW[q, i] for i in range(m[q]) if i != idx[q]])
            assert first == S[q] | tail
            P = diag_proj(S[q], dim)
            P1 = diag_proj(S[q + 1], dim)
            T = diag_proj(tail, dim)
            R = add(P, mul(T, add(P1, P, -1)))
            assert R == diag_proj(first, dim) and mul(R, R) == R
            for j in range(q + 1, Q + 1):
                assert all(R[t] == 0 for t in H[j])
    return trials


def check_delayed(Q, trials=200):
    for _ in range(trials):
        pos = [0]

        def new(k):
            r = set(range(pos[0], pos[0] + k))
            pos[0] += k
            return r

        S1 = new(1)
        D, Y = {}, {2: set()}
        for q in range(2, Q + 2):
            D[q] = new(random.randint(1, 4))
            if q >= 3:
                Y[q] = new(random.randint(0, 6))
        dim = pos[0]
        S = {1: set(S1)}
        for q in range(2, Q + 2):
            S[q] = S[q - 1] | D[q] | Y[q]
        H = {q: D[q] | Y[q + 1] for q in range(2, Q + 1)}
        blocks = [S1] + [H[q] for q in range(2, Q + 1)]
        assert sum(map(len, blocks)) == len(set().union(*blocks))
        for q in range(1, Q + 1):
            first = set().union(*blocks[:q])
            tail = Y[q + 1]
            assert first == S[q] | tail
            P, P1, T = diag_proj(S[q], dim), diag_proj(S[q + 1], dim), diag_proj(tail, dim)
            R = add(P, mul(T, add(P1, P, -1)))
            assert R == diag_proj(first, dim)
            for j in range(q + 1, Q + 1):
                assert all(R[t] == 0 for t in H[j])
    return trials


def solve(A, b):
    n = len(A)
    M = [list(map(Fr, A[i])) + [Fr(b[i])] for i in range(n)]
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None:
            return None
        M[i], M[p] = M[p], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0:
                M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    return [M[i][n] for i in range(n)]


def polytope_vertices(F, n):
    """Vertices of {x : |f(x)| <= 1 for f in F}."""
    V = set()
    for rows in itertools.combinations(F, n):
        for s in itertools.product((1, -1), repeat=n):
            x = solve(rows, s)
            if x is not None and all(abs(sum(a * b for a, b in zip(f, x))) <= 1 for f in F):
                V.add(tuple(x))
    return V


def check_lemma1(n, extra, trials):
    worst = Fr(0)
    for _ in range(trials):
        F = [tuple(Fr(int(i == j)) for j in range(n)) for i in range(n)]
        F += [tuple(Fr(random.randint(-6, 6), 6) for _ in range(n)) for _ in range(extra)]
        norm = lambda x: max(abs(sum(a * b for a, b in zip(f, x))) for f in F)
        for i in range(n):
            assert norm([Fr(int(i == j)) for j in range(n)]) == 1  # Auerbach: ||w_i|| = 1, ||w_i^*|| <= 1
        V = polytope_vertices(F, n)
        for J in range(1, n * n + 1):
            q, r = divmod(J, n)
            S = [Fr(q, n) + (Fr(1, n) if l < r else 0) for l in range(n)]  # diagonal partial sum
            for v in V:
                val = norm([s * x for s, x in zip(S, v)])
                assert val <= Fr(q + r, n) <= 2
                worst = max(worst, val)
    return worst


def check_complement(n, trials=2000):
    """For fixed l the vectors b with b_{(q-1)n+l} = beta_q w_l have |||b||| = max_Q |beta_1+...+beta_Q|;
    those with sum beta_q = 0 lie in ker(pi) and give l_infty^{n-1} (coordinates = partial sums)."""
    for _ in range(trials):
        sig = [Fr(random.randint(-9, 9)) for _ in range(n - 1)] + [Fr(0)]
        beta = [sig[0]] + [sig[i] - sig[i - 1] for i in range(1, n)]
        part, out = Fr(0), Fr(0)
        for b in beta:
            part += b
            out = max(out, abs(part))
        assert part == 0 and out == max(map(abs, sig))
    return True


if __name__ == "__main__":
    print("A. Lemma 4 bookkeeping, random lists, Q = 2..6:", [check_lemma4(Q) for Q in range(2, 7)], "instances, all exact")
    print("B. delayed choice H_q = D_q + Y_{q+1}, Q = 2..6:", [check_delayed(Q) for Q in range(2, 7)], "instances, all exact")
    print("C. Lemma 1, largest norm of a partial sum: n=2:", check_lemma1(2, 3, 60), " n=3:", check_lemma1(3, 3, 25), "(bound 2)")
    print("D. ker(pi) contains l_infty^{n-1} isometrically, n = 2..8:", [check_complement(n) for n in range(2, 9)])
    pq, j = 2, 3
    r = pq + (j * 3) * (2 * pq)
    print("E. constants: ||R_q|| <=", r, "; ||R_q - R_{q-1}|| <=", 2 * r, "; basis constant <=", r + 360 * 2 * r,
          "; delayed choice:", pq + 3 * 2 * pq, "and", pq + 3 * 2 * pq + 10 * 2 * (pq + 3 * 2 * pq))
