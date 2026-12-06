"""Symbolic/exact checks for CONSTRUCTOR.md (sympy).  All checks are exact (integer/rational/symbolic).

 (1) Hopf-Stiefel numbers r o s = min{k : binom(k,i) even for all k-s < i < r}; prints n o n for n <= 33 and 4 o 6.
 (2) Appendix A, Lemma A.5: det(x I + y P - z C) = prod_i (x - c_i z) + (-1)^(n-1) y^n for the cyclic shift P and
     C = diag(1..n), and the plane curve {det = 0} is smooth (the three partials have no common zero in P^2(C));
     smoothness is checked by a Groebner basis of (F_x, F_y, F_z) containing pure powers of x, y and z.
 (3) Jacobi's formula d/dt det(Y + tB)|_{t=0} = tr(adj(Y) B) and adj(Y) = c v w^T for a random rank-(n-1) Y.
 (4) Section 5, Lemma 5.1 (sandwich): for M of rank n-2 in normal form, the t^(n-2) coefficient of det(A + tM) equals
     det P det Q det(W^T A K).
"""
import random
import sympy as sp


def circ(r, s):
    k = 1
    while True:
        if all(sp.binomial(k, i) % 2 == 0 for i in range(max(0, k - s + 1), r)):
            return k
        k += 1


def check_hopf_stiefel():
    vals = {n: circ(n, n) for n in range(1, 34)}
    ok = all(vals[n] == 2 ** (n - 1).bit_length() for n in range(1, 34))
    print("(1) n o n for n=1..33:", [vals[n] for n in range(1, 34)])
    print("    equals 2^ceil(log2 n):", ok, "; 4 o 6 =", circ(4, 6), "; 3 o 4 =", circ(3, 4))
    return ok and circ(4, 6) == 8


def check_plane_curve(nmax=7):
    x, y, z = sp.symbols('x y z')
    ok = True
    for n in range(2, nmax + 1):
        P = sp.zeros(n, n)
        for i in range(n - 1):
            P[i, i + 1] = 1
        P[n - 1, 0] = 1
        C = sp.diag(*range(1, n + 1))
        F = sp.expand((x * sp.eye(n) + y * P - z * C).det())
        G = sp.expand(sp.prod([x - c * z for c in range(1, n + 1)]) + (-1) ** (n - 1) * y ** n)
        same = sp.simplify(F - G) == 0
        GB = sp.groebner([sp.diff(F, v) for v in (x, y, z)], x, y, z, order='grevlex')
        lms = [sp.Poly(g, x, y, z).monoms(order='grevlex')[0] for g in GB.exprs]
        pure = [any(m[i] > 0 and sum(m) == m[i] for m in lms) for i in range(3)]
        smooth = all(pure)  # leading monomials contain pure powers of x, y, z => only common zero is 0
        print(f"(2) n={n}: det formula {same}; partials have only the trivial common zero: {smooth}")
        ok &= same and smooth
    return ok


def check_jacobi(n=5, seed=1):
    rnd = random.Random(seed)
    t = sp.symbols('t')
    U = sp.Matrix(n, n - 1, lambda i, j: rnd.randint(-3, 3))
    W = sp.Matrix(n - 1, n, lambda i, j: rnd.randint(-3, 3))
    Y = U * W  # rank <= n-1 (generically n-1)
    assert Y.rank() == n - 1
    B = sp.Matrix(n, n, lambda i, j: rnd.randint(-3, 3))
    lhs = sp.diff((Y + t * B).det(), t).subs(t, 0)
    adj = Y.adjugate()
    rhs = (adj * B).trace()
    v = Y.nullspace()[0]
    w = Y.T.nullspace()[0]
    ratio = None
    rank1 = adj.rank() == 1
    for i in range(n):
        for j in range(n):
            if (v * w.T)[i, j] != 0:
                ratio = adj[i, j] / (v * w.T)[i, j]
                break
        if ratio is not None:
            break
    prop = sp.simplify(adj - ratio * v * w.T) == sp.zeros(n, n)
    print(f"(3) Jacobi formula: {sp.simplify(lhs - rhs) == 0}; adj(Y) = c v w^T with c = {ratio} != 0: {prop and rank1}")
    return sp.simplify(lhs - rhs) == 0 and prop and rank1 and ratio != 0


def check_sandwich_coefficient(n=5, seed=2):
    rnd = random.Random(seed)
    t = sp.symbols('t')
    while True:
        Pm = sp.Matrix(n, n, lambda i, j: rnd.randint(-2, 2))
        Qm = sp.Matrix(n, n, lambda i, j: rnd.randint(-2, 2))
        if Pm.det() != 0 and Qm.det() != 0:
            break
    E = sp.diag(*([1] * (n - 2) + [0, 0]))
    M = Pm * E * Qm
    A = sp.Matrix(n, n, lambda i, j: rnd.randint(-3, 3))
    poly = sp.Poly(sp.expand((A + t * M).det()), t)
    top = poly.coeff_monomial(t ** (n - 2))
    deg_ok = poly.degree() <= n - 2
    S = sp.Matrix(n, 2, lambda i, j: 1 if i == n - 2 + j else 0)
    W = Pm.inv().T * S
    K = Qm.inv() * S
    pred = Pm.det() * Qm.det() * (W.T * A * K).det()
    print(f"(4) rank n-2 sandwich: deg <= n-2: {deg_ok}; t^(n-2) coefficient = detP detQ det(W^T A K): {sp.simplify(top - pred) == 0}")
    return deg_ok and sp.simplify(top - pred) == 0


if __name__ == "__main__":
    res = [check_hopf_stiefel(), check_plane_curve(), check_jacobi(), check_sandwich_coefficient()]
    print("ALL VALID" if all(res) else "SOME FAILED")
