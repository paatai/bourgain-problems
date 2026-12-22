# Audit of P210, script 1: exact (sympy) checks of (3.1), (3.2), dd*+d*d = -Laplace, (6.1), the spherical means,
# (6.2) and the exponent bookkeeping.  Independent of the constructor's scripts.
import itertools, sympy as sp

def wedge_matrices(n, l):
    """matrices of e_i wedge: L^{l} -> L^{l+1} in the standard bases"""
    B0 = list(itertools.combinations(range(n), l)); B1 = list(itertools.combinations(range(n), l + 1))
    i1 = {b: k for k, b in enumerate(B1)}
    out = []
    for i in range(n):
        M = sp.zeros(len(B1), len(B0))
        for c, b in enumerate(B0):
            if i in b: continue
            s = sum(1 for x in b if x < i)
            M[i1[tuple(sorted(b + (i,)))], c] = (-1) ** s
        out.append(M)
    return out

def test_forms(n, l):
    X = sp.symbols('x1:%d' % (n + 1))
    up = wedge_matrices(n, l)          # L^l -> L^{l+1}
    dn = wedge_matrices(n, l - 1)      # L^{l-1} -> L^l ; interior product on L^l is its transpose
    io_l = [M.T for M in dn]           # L^l -> L^{l-1}
    io_u = [M.T for M in up]           # L^{l+1} -> L^l
    N = up[0].shape[1]
    # a polynomial l-form with 'random' integer coefficients
    import random
    rnd = random.Random(7 * n + l)
    mons = [sp.Integer(1)] + list(X) + [X[i] * X[j] for i in range(n) for j in range(i, n)] + [X[0] ** 3, X[0] * X[-1] ** 2]
    w = sp.Matrix([sum(rnd.randint(-3, 3) * m for m in mons) for _ in range(N)])
    D = lambda M, i: M.applyfunc(lambda e: sp.diff(e, X[i]))
    d = lambda W, ups: sum((ups[i] * D(W, i) for i in range(n)), sp.zeros(ups[0].shape[0], 1))
    ds = lambda W, ios: -sum((ios[i] * D(W, i) for i in range(n)), sp.zeros(ios[0].shape[0], 1))
    lap = sum((D(D(w, i), i) for i in range(n)), sp.zeros(N, 1))
    ok1 = sp.expand(d(ds(w, io_l), dn) + ds(d(w, up), io_u) + lap) == sp.zeros(N, 1)
    # (3.1) for f*a
    f = sum(rnd.randint(-3, 3) * m for m in mons); a = sp.Matrix([rnd.randint(-4, 4) for _ in range(N)])
    lhs = d(ds(f * a, io_l), dn)
    rhs = sp.zeros(N, 1)
    for i in range(n):
        for j in range(n):
            rhs -= sp.diff(f, X[i], X[j]) * (dn[i] * io_l[j]) * a
    ok2 = sp.expand(lhs - rhs) == sp.zeros(N, 1)
    # (3.2)
    ok3 = sum((dn[i] * io_l[i] for i in range(n)), sp.zeros(N, N)) == l * sp.eye(N)
    # mean of theta wedge iota_theta: E theta_i theta_j = delta_ij / n
    ok4 = sum((dn[i] * io_l[i] for i in range(n)), sp.zeros(N, N)) / n == sp.Rational(l, n) * sp.eye(N)
    return ok1, ok2, ok3, ok4

print('dd*+d*d=-Lap, (3.1), (3.2), mean of theta^iota_theta = l/n :')
for n in range(2, 6):
    for l in range(1, n):
        print('  n=%d l=%d' % (n, l), test_forms(n, l), flush=True)
print('  n=6 l=1,3,5', [test_forms(6, l) for l in (1, 3, 5)])

print('(6.1): Hessian of k, generic s and gamma=0')
s = sp.symbols('s', positive=True)
for n in range(2, 7):
    X = sp.symbols('x1:%d' % (n + 1), positive=True)
    R2 = sum(x * x for x in X)
    ga = s + 2 - n
    k = -R2 ** (ga / 2) / (ga * s)
    ok = True
    for (i, j) in ((0, 0), (0, 1)):
        want = -(1 / s) * R2 ** ((s - n) / 2) * ((1 if i == j else 0) - (n - s) * X[i] * X[j] / R2)
        ok &= sp.simplify(sp.diff(k, X[i], X[j]) - want) == 0
    ok0 = None
    if n > 2:
        s0 = n - 2
        k0 = -sp.log(R2) / 2 / s0
        ok0 = all(sp.simplify(sp.diff(k0, X[i], X[j]) - (-(sp.Integer(1) / s0) * R2 ** (sp.Rational(s0 - n, 2)) * ((1 if i == j else 0) - (n - s0) * X[i] * X[j] / R2))) == 0 for (i, j) in ((0, 0), (0, 1)))
    print('  n=%d generic s: %s ; gamma=0: %s' % (n, ok, ok0))

n, l, s, p = sp.symbols('n l s p', positive=True)
r = n / (n - s)
print('mean of Q:', sp.simplify((l - (n - s) * l / n) / s - l / n) == 0,
      '| trace part: -Lap k coefficient (n-(n-s))/s =', sp.simplify((n - (n - s)) / s))
print('(s-n) r = -n :', sp.simplify((s - n) * r + n) == 0)
print('n/r = n-s for s=n/p, r=p/(p-1):', sp.simplify((n / (p / (p - 1))) - (n - n / p)) == 0)
print('n (r-1)/r = s :', sp.simplify(n * (r - 1) / r - s) == 0, '| n - n/r = s :', sp.simplify(n - n / r - s) == 0)
print('Step 2 powers of delta, first term : -(n/r)(r-1) + (n - n/r) =', sp.simplify(-(n / r) * (r - 1) + n - n / r))
print('(6.9): v^{1/r} 2^{-is} = v with v=2^{-in}: exponent n/r + s - n =', sp.simplify(n / r + s - n))
print('(6.10): v^{(r-1)/r} R^{n-s}: exponents n(r-1)/r + (n-s) - n =', sp.simplify(n * (r - 1) / r + n - s - n))
print('J_i^{r-1} exponent: -(n/r)(r-1) + s =', sp.simplify(-(n / r) * (r - 1) + s))
