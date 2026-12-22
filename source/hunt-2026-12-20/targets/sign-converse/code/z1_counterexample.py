"""Exact checks for Proposition Z2 (CONSTRUCTOR.md, sec. 7; see also z1_distinct.py).

G_n = (g_1, ..., g_n) subset Z^2: g_1 = (1,0), g_2 = (0,1), g_3 = (1,1), g_4 = (1,-1),
g_k = g_{k-1} - g_{k-2} - g_{k-3} - g_{k-4} (k >= 5); characteristic polynomial p(z) = z^4 - z^3 + z^2 + z + 1.
Checks (all exact):
 (1) sympy: p irreducible; the resultant Res_z(p(z), z^4 p(t/z)) factors as (t+1)^4 (t^4+t^3+5t^2+t+1)
     (t^4-3t^3+3t^2-3t+1)^2 and t^4-3t^3+3t^2-3t+1 is irreducible over Q;
 (2) D_k := det(g_{k+1}, g_{k+2}) (k >= 0) satisfies the recurrence with characteristic polynomial (t+1)(t^4-3t^3+3t^2-3t+1)
     (checked for k <= 300), and |D_k| is not constant;
 (3) the g_k (k <= 300) are nonzero and pairwise distinct up to sign;
 (4) Vol(G_n) = sum_{i<j} |det(g_i, g_j)| and Vol(G_n) / 2^n for n <= 120 (2^n >= |Sigma(G_n)|);
 (5) for 6 <= n <= 16 (integer image phi(u, v) = u + M v, z1_families.to_ints): d'' = 2 and Vol(A'') = Vol(G_n) (search_Z1.lift_data),
     and |Sigma| exactly.
"""
from itertools import combinations
from math import log
from sympy import symbols, Poly, resultant, factor_list, expand, QQ
from search_Z1 import lift_data, num_sums
from z1_families import to_ints


def G(n):
    g = [(1, 0), (0, 1), (1, 1), (1, -1)]
    while len(g) < n:
        a = tuple(g[-1][i] - g[-2][i] - g[-3][i] - g[-4][i] for i in range(2))
        g.append(a)
    return g[:n]


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def main():
    z, t = symbols("z t")
    p = z ** 4 - z ** 3 + z ** 2 + z + 1
    print("(1) p irreducible over Q:", Poly(p, z, domain=QQ).is_irreducible)
    R = Poly(resultant(p, expand(z ** 4 * p.subs(z, t / z)), z), t)
    print("    Res factors:", factor_list(R.as_expr())[1])
    q = t ** 4 - 3 * t ** 3 + 3 * t ** 2 - 3 * t + 1
    print("    t^4-3t^3+3t^2-3t+1 irreducible over Q:", Poly(q, t, domain=QQ).is_irreducible)
    # (2) recurrence for D_k with characteristic polynomial (t+1) q(t) = t^5 - 2t^4 + 0t^3 + 0t^2 - 2t + 1
    rec = Poly(expand((t + 1) * q), t).all_coeffs()
    print("    (t+1) q(t) coefficients:", rec)
    g = G(306)
    D = [det(g[k], g[k + 1]) for k in range(305)]
    ok = all(sum(int(c) * D[k + 5 - i] for i, c in enumerate(rec)) == 0 for k in range(300))
    print("(2) D_k satisfies the recurrence for k <= 300:", ok, " D_0..D_9 =", D[:10],
          " |D_k| constant:", len({abs(x) for x in D}) == 1)
    print("    D_300 / D_299 = %.6f (rho^2 = 2.153721)" % (D[300] / D[299]))
    # (3)
    gs = g[:300]
    print("(3) nonzero and distinct up to sign:", (0, 0) not in gs and
          len(set(gs) | {(-a, -b) for a, b in gs}) == 2 * len(gs))
    # (4)
    for n in (8, 12, 16, 20, 30, 40, 60, 80, 100, 120):
        V = sum(abs(det(a, b)) for a, b in combinations(G(n), 2))
        print("(4) n = %3d Vol(G_n) = %d  Vol/2^n = %.4g  log2 Vol / n = %.4f" % (n, V, V / 2 ** n, log(V, 2) / n))
    # (5)
    for n in range(6, 17):
        Gn = G(n)
        A = to_ints(Gn)
        d, vol = lift_data(A)
        V = sum(abs(det(a, b)) for a, b in combinations(Gn, 2))
        S = num_sums(A)
        print("(5) n = %2d d'' = %d Vol(A'') = %d Vol(G_n) = %d |Sigma| = %d Vol/|Sigma| = %.3f"
              % (n, d, vol, V, S, vol / S))


if __name__ == "__main__":
    main()
