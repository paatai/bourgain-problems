"""Exact linear programming over Q (gmpy2.mpq), Bland's rule.

maximize c.y  subject to  A y <= b,  y free,  b >= 0  (y = 0 is feasible).
Returns (value, y).  Raises Unbounded.  Used by the auditor for gauges of polytopes:
||z||_K = max { y.z : y.v <= 1 for every vertex v of K }.
"""
from gmpy2 import mpq


class Unbounded(Exception):
    pass


def maximize(A, b, c):
    m, n = len(A), len(c)
    zero, one = mpq(0), mpq(1)
    # columns: y+ (n), y- (n), slack (m); only the nonbasic part is stored (dictionary form)
    # dictionary: x_B[i] = beta[i] - sum_j T[i][j] * x_N[j];  objective = val + sum_j red[j] x_N[j]
    T = [[mpq(a) for a in row] + [-mpq(a) for a in row] for row in A]
    beta = [mpq(x) for x in b]
    assert all(x >= 0 for x in beta)
    red = [mpq(x) for x in c] + [-mpq(x) for x in c]
    N = list(range(2 * n))
    B = [2 * n + i for i in range(m)]
    val = zero
    while True:
        # Bland: entering variable = smallest index with positive reduced cost
        cand = [(N[j], j) for j in range(2 * n) if red[j] > 0]
        if not cand:
            break
        _, j = min(cand)
        best = None
        for i in range(m):
            if T[i][j] > 0:
                q = beta[i] / T[i][j]
                if best is None or q < best[0] or (q == best[0] and B[i] < best[1]):
                    best = (q, B[i], i)
        if best is None:
            raise Unbounded
        _, _, i = best
        p = T[i][j]
        row = [x / p for x in T[i]]
        row[j] = one / p
        bi = beta[i] / p
        for k in range(m):
            if k != i:
                f = T[k][j]
                if f != 0:
                    Tk = T[k]
                    T[k] = [Tk[l] - f * row[l] if l != j else -f * row[j] for l in range(2 * n)]
                    beta[k] -= f * bi
        T[i] = row
        beta[i] = bi
        f = red[j]
        val += f * bi
        red = [red[l] - f * row[l] if l != j else -f * row[j] for l in range(2 * n)]
        B[i], N[j] = N[j], B[i]
    x = [zero] * (2 * n + m)
    for i in range(m):
        x[B[i]] = beta[i]
    y = [x[k] - x[n + k] for k in range(n)]
    # independent verification of feasibility and value
    for row, bb in zip(A, b):
        assert sum(mpq(a) * v for a, v in zip(row, y)) <= bb
    assert sum(mpq(a) * v for a, v in zip(c, y)) == val
    # dual feasibility: reduced costs of slacks give multipliers >= 0 with A^T u = c, b.u = val
    u = [zero] * m
    for j in range(2 * n):
        if N[j] >= 2 * n:
            u[N[j] - 2 * n] = -red[j]
    assert all(v >= 0 for v in u)
    for k in range(n):
        assert sum(u[i] * mpq(A[i][k]) for i in range(m) if u[i] != 0) == mpq(c[k])
    assert sum(u[i] * mpq(b[i]) for i in range(m) if u[i] != 0) == val
    return val, y


if __name__ == "__main__":
    # small self-test: gauge of the l1 ball and of the cube
    import itertools
    from fractions import Fraction
    d = 4
    V = []
    for i in range(d):
        for s in (1, -1):
            v = [0] * d
            v[i] = s
            V.append(v)
    print(maximize(V, [1] * len(V), [3, -1, 0, 2])[0], "expected 6")
    V = [list(e) for e in itertools.product((1, -1), repeat=d)]
    print(maximize(V, [1] * len(V), [3, -1, 0, 2])[0], "expected 3")
