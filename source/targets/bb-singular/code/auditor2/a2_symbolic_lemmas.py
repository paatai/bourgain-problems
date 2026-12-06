"""AUDITOR2, bb-singular: symbolic re-checks of CONSTRUCTOR.md Lemma 3.1, Lemma 3.2 (with signs) and q(E) = +-1.

Everything is exact (sympy polynomials with integer coefficients); no floating point.

 (1) Lemma 3.1(a) as a polynomial identity: for FULLY SYMBOLIC M_1..M_{m+1} in R^{m x n} and symbolic xi,
     sum_s nu_s(xi) M_s xi == 0, nu_s = (-1)^(s+m+1) det G(xi)_{hat s}.
 (2) Lemma 3.2 with the exact sign: for E_s = e_s eps_1^T + e_{s-1} eps_2^T (e_0 = e_{m+1} = 0),
     nu_s == (-1)^(s+m+1) xi_1^(s-1) xi_2^(m+1-s) exactly (not only up to sign), m = 1..9, n = 2, 3.
 (3) q(E) = det[a_{s, alpha^(t)}(E)] = +-1 for m = 1..7 (coefficients extracted symbolically).
 (4) Prop 3.4(b) sanity on the smallest example: for the (N)-space R I + Skew_3 (not generated, dim 4 = m+1),
     the four forms nu_s are linearly dependent (exact coefficient rank 3).
"""
import itertools
import sympy as sp


def nu_vector(Ms, xi):
    m = Ms[0].rows
    G = sp.Matrix([list((M * xi).T) for M in Ms])  # (m+1) x m, row s = (M_s xi)^T
    out = []
    for s in range(m + 1):
        minor = G.extract([r for r in range(m + 1) if r != s], list(range(m)))
        out.append((-1) ** ((s + 1) + m + 1) * sp.expand(minor.det()))
    return out


def check_identity(m, n):
    xi = sp.Matrix(sp.symbols(f"x0:{n}"))
    Ms = [sp.Matrix(m, n, lambda i, j, s=s: sp.Symbol(f"a{s}_{i}_{j}")) for s in range(m + 1)]
    nu = nu_vector(Ms, xi)
    res = sp.zeros(m, 1)
    for s in range(m + 1):
        res += nu[s] * (Ms[s] * xi)
    return all(sp.expand(r) == 0 for r in res)


def bidiagonal(m, n):
    out = []
    for s in range(1, m + 2):
        E = sp.zeros(m, n)
        if s <= m:
            E[s - 1, 0] = 1
        if s >= 2:
            E[s - 2, 1] = 1
        out.append(E)
    return out


def check_bidiagonal(m, n):
    xi = sp.Matrix(sp.symbols(f"x0:{n}"))
    nu = nu_vector(bidiagonal(m, n), xi)
    return all(sp.expand(nu[s - 1] - (-1) ** (s + m + 1) * xi[0] ** (s - 1) * xi[1] ** (m + 1 - s)) == 0
               for s in range(1, m + 2))


def q_of(Ms, n):
    m = Ms[0].rows
    xs = sp.symbols(f"x0:{n}")
    nu = nu_vector(Ms, sp.Matrix(xs))
    rows = []
    for s in range(m + 1):
        P = sp.Poly(nu[s], *xs)
        rows.append([P.coeff_monomial(xs[0] ** (t - 1) * xs[1] ** (m + 1 - t)) for t in range(1, m + 2)])
    return sp.Matrix(rows).det()


def coefficient_rank(Ms, n):
    xs = sp.symbols(f"x0:{n}")
    nu = nu_vector(Ms, sp.Matrix(xs))
    monos = sorted({mono for f in nu for mono in sp.Poly(f, *xs).monoms()})
    C = sp.Matrix([[sp.Poly(f, *xs).coeff_monomial(sp.Mul(*[v ** e for v, e in zip(xs, mono)])) for mono in monos]
                   for f in nu])
    return C.rank()


if __name__ == "__main__":
    ok = True
    for (m, n) in [(1, 2), (2, 2), (1, 3), (2, 3), (3, 2), (3, 3), (4, 2)]:
        r = check_identity(m, n)
        print(f"(1) Lemma 3.1(a) symbolic identity, (m,n)=({m},{n}): {r}")
        ok &= r
    for n in (2, 3):
        for m in range(1, 10):
            r = check_bidiagonal(m, n)
            ok &= r
        print(f"(2) Lemma 3.2 exact signs, n={n}, m=1..9: {ok}")
    qs = [q_of(bidiagonal(m, 2), 2) for m in range(1, 8)]
    print("(3) q(E) for m=1..7:", qs)
    ok &= all(abs(v) == 1 for v in qs)
    I3 = sp.eye(3)
    K = [sp.Matrix([[0, 0, 0], [0, 0, -1], [0, 1, 0]]), sp.Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]),
         sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])]
    rk = coefficient_rank([I3] + K, 3)
    print(f"(4) R I + Skew_3: exact rank of the nu coefficient matrix = {rk} (< 4 means (S) fails, as it must)")
    ok &= rk < 4
    print("ALL VALID" if ok else "SOME FAILED")
