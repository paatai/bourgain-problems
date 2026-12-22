"""Vector families for the sign-free inequality Vol(A'') <= C_0^{d''} |Sigma(A)| (CONSTRUCTOR.md, sec. 7; refuted by
Proposition Z2, whose family is not among these). Numerical evidence only.

A configuration V subset Z^D is mapped to integers by phi(x) = sum_i x_i M^i with M > 2 |V| max|x| + 1, so that
phi(V) has exactly the {-1,0,1}-relations and subset-sum collisions of V; negative images are replaced by their
absolute values (this translates Sigma and flips signs of relations, so |Sigma|, d'' and Vol(A'') are unchanged).
Prints d'', Vol(A''), |Sigma(A)|, Vol/|Sigma| and log Vol/log|Sigma|, all exact (search_Z1.lift_data).
"""
import sys
from math import log
from search_Z1 import lift_data, num_sums


def to_ints(V):
    h = max(abs(x) for v in V for x in v)
    M = 2 * len(V) * h + 3
    A = []
    for v in V:
        a = sum(x * M ** i for i, x in enumerate(v))
        A.append(abs(a))
    assert len(set(A)) == len(A) and 0 not in A
    return sorted(A)


def report(name, V):
    A = to_ints(V)
    d, vol = lift_data(A)
    S = num_sums(A)
    print("%-28s n = %2d d'' = %d Vol = %8d |Sigma| = %8d Vol/|Sigma| = %.3f log Vol/log|Sigma| = %.3f"
          % (name, len(V), d, vol, S, vol / S, log(vol) / log(S)), flush=True)


def fibonacci(n):
    V = [(1, 0), (0, 1)]
    while len(V) < n:
        V.append((V[-1][0] + V[-2][0], V[-1][1] + V[-2][1]))
    return V


def tribonacci_like(n):
    V = [(1, 0), (0, 1), (1, 1)]
    while len(V) < n:
        V.append((V[-1][0] + V[-3][0], V[-1][1] + V[-3][1]))
    return V


def fan(m):
    return [(1, 0), (0, 1)] + [(1, j) for j in range(1, m + 1)]


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    for n in range(4, nmax + 1):
        report("fibonacci(%d)" % n, fibonacci(n))
    for n in range(5, nmax + 1):
        report("v_k = v_{k-1} + v_{k-3} (%d)" % n, tribonacci_like(n))
    for m in range(3, nmax - 1):
        report("fan(%d)" % m, fan(m))
