"""Audit, part 1: exact symbolic check of every identity and one-variable inequality of Section 2.

Everything is derived here from the definitions, with real coordinates z_j = x_j + i y_j and
    d/dz = (d/dx - i d/dy)/2,   d/dzbar = (d/dx + i d/dy)/2,
not from the formulas printed in CONSTRUCTOR.md.
 (A) one variable: d phi/d zeta, |d phi|^2, d dbar phi, the quotient identity before (2.7), sin/cos bounds.
 (B) N = 2 and N = 3 variables: the general rules (2.2), (2.3) and the closed formula for the Levi form of A^2/m,
     checked as exact identities at random rational points (r_j, tan(th_j/2) rational, so that |z_j| is rational and
     every quantity is an exact element of Q(i)); derivatives are taken symbolically.
 (C) the final comparison of constants with exact arithmetic (squares of positive numbers).
"""
import random
import sympy as sp

x, y = sp.symbols('x y', real=True)
r = sp.symbols('r', positive=True)
t = sp.symbols('t', real=True)          # t = tan(theta/2): cos = (1-t^2)/(1+t^2), sin = 2t/(1+t^2)
c = sp.symbols('c', real=True)


def dz(f, a, b):
    return (sp.diff(f, a) - sp.I * sp.diff(f, b)) / 2


def dzb(f, a, b):
    return (sp.diff(f, a) + sp.I * sp.diff(f, b)) / 2


# ---------------------------------------------------------------- (A)
rho = sp.sqrt(x ** 2 + y ** 2)
phi = rho ** 2 - rho * x
param = {x: r * (1 - t ** 2) / (1 + t ** 2), y: r * 2 * t / (1 + t ** 2)}
ct = (1 - t ** 2) / (1 + t ** 2)
st = 2 * t / (1 + t ** 2)


def on(expr):
    """substitute the rational parametrisation; sqrt(x^2+y^2) becomes r exactly"""
    e = expr.subs(rho, r)
    e = e.subs(param)
    e = e.replace(lambda w: w.is_Pow and w.exp.is_Rational and w.exp.q == 2, lambda w: sp.powsimp(sp.sqrt(sp.factor(sp.together(w.base))) ** (2 * w.exp)))
    return sp.simplify(e)


d1 = on(dz(phi, x, y))
claimed_d1 = r * ((ct - sp.I * st) * (1 - ct / 2) - sp.Rational(1, 2))
print("A1  d phi/d zeta  - claimed                    :", sp.simplify(d1 - claimed_d1))
sq = sp.simplify(sp.expand(claimed_d1 * claimed_d1.subs(sp.I, -sp.I)))
print("A2  |d phi|^2 - (r^2/4)(1-c)(5-3c)             :", sp.simplify(sq - r ** 2 / 4 * (1 - ct) * (5 - 3 * ct)))
d2 = on(dzb(dz(phi, x, y), x, y))
print("A3  d dbar phi - (4-3c)/4                      :", sp.simplify(d2 - (4 - 3 * ct) / 4))
print("A4  (1-c)(5-3c)/(4-3c) - (1-c)(2 - 3(1-c)/(4-3c)) :",
      sp.simplify((1 - c) * (5 - 3 * c) / (4 - 3 * c) - (1 - c) * (2 - 3 * (1 - c) / (4 - 3 * c))))
# (1-c)(5-3c)/(4-3c) <= 2(1-c) - (3/7)(1-c)^2 :  difference = 3(1-c)^2 (1/(4-3c) - 1/7) = 9 (1-c)^2 (1+c)/(7(4-3c))
diff = 2 * (1 - c) - sp.Rational(3, 7) * (1 - c) ** 2 - (1 - c) * (5 - 3 * c) / (4 - 3 * c)
print("A5  2(1-c)-(3/7)(1-c)^2 - (1-c)(5-3c)/(4-3c) = ", sp.factor(diff), "  (>= 0 on [-1,1])")
print("A6  cos(2th) - (1 - 4(1-c)) = ", sp.factor(2 * c ** 2 - 1 - (1 - 4 * (1 - c))), "  (= 2(1-c)^2 >= 0)")
m, A = sp.symbols('m A', positive=True)
print("A7  m/2 - 4A + 8A^2/m - (8/m)(A-m/4)^2         :", sp.simplify(m / 2 - 4 * A + 8 * A ** 2 / m - 8 / m * (A - m / 4) ** 2))

# ---------------------------------------------------------------- (B)
random.seed(20261222)


def rational_point(N):
    pts = []
    for _ in range(N):
        rr = sp.Rational(random.randint(1, 40), random.randint(1, 40))
        tt = sp.Rational(random.randint(-60, 60), random.randint(1, 20))
        pts.append((rr, tt))
    return pts


def check(N, trials):
    X = sp.symbols('x0:%d' % N, real=True)
    Y = sp.symbols('y0:%d' % N, real=True)
    R = sp.symbols('R0:%d' % N, positive=True)       # R_j = |z_j| as an independent symbol with dR/dx = x/R
    # derivatives with the chain rule for R_j = sqrt(x_j^2+y_j^2)
    def Dx(f, j):
        return sp.diff(f, X[j]) + sp.diff(f, R[j]) * X[j] / R[j]

    def Dy(f, j):
        return sp.diff(f, Y[j]) + sp.diff(f, R[j]) * Y[j] / R[j]

    def Dz(f, j):
        return (Dx(f, j) - sp.I * Dy(f, j)) / 2

    def Dzb(f, j):
        return (Dx(f, j) + sp.I * Dy(f, j)) / 2
    A_ = sum(R[j] ** 2 - R[j] * X[j] for j in range(N))
    m_ = sum(R[j] ** 2 for j in range(N))
    Re_ = sum(X[j] ** 2 - Y[j] ** 2 for j in range(N))
    B_ = A_ ** 2 / m_
    fs = {'A': A_, 'm': m_, 'R': Re_, 'B': B_}
    grads = {k: [Dz(f, j) for j in range(N)] for k, f in fs.items()}
    hess = {k: [[Dzb(grads[k][j], l) for l in range(N)] for j in range(N)] for k in fs}
    bad = 0
    for _ in range(trials):
        pt = rational_point(N)
        sub = {}
        cs = []
        for j, (rr, tt) in enumerate(pt):
            cc = (1 - tt ** 2) / (1 + tt ** 2)
            ss = 2 * tt / (1 + tt ** 2)
            cs.append(cc)
            sub[X[j]] = rr * cc
            sub[Y[j]] = rr * ss
            sub[R[j]] = rr
        v = [sp.Rational(random.randint(-9, 9), random.randint(1, 9)) + sp.I * sp.Rational(random.randint(-9, 9), random.randint(1, 9)) for _ in range(N)]
        G = {k: sp.expand(sum(grads[k][j].subs(sub) * v[j] for j in range(N))) for k in fs}
        L = {k: sp.expand(sum(hess[k][j][l].subs(sub) * v[j] * sp.conjugate(v[l]) for j in range(N) for l in range(N))) for k in fs}
        a = sp.Rational(A_.subs(sub))
        mm = sp.Rational(m_.subs(sub))
        V = sp.expand(sum(vv * sp.conjugate(vv) for vv in v))
        D = sp.expand(sum((4 - 3 * cs[j]) / 4 * v[j] * sp.conjugate(v[j]) for j in range(N)))
        ab2 = lambda w: sp.expand(w * sp.conjugate(w))
        e1 = sp.simplify(L['A'] - D)
        e2 = sp.simplify(L['m'] - V)
        e3 = sp.simplify(L['R'])
        e4 = sp.simplify(L['B'] - (2 * a / mm * D + 2 / mm * ab2(G['A'] - a / mm * G['m']) - a ** 2 / mm ** 2 * V))
        # inequalities, exact
        i1 = ab2(G['A']) <= 2 * a * D * (1 - 3 * a / (14 * mm))
        i2 = L['B'] <= 42 * a * D / mm
        i3 = ab2(G['m']) <= mm * V
        i4 = V <= 4 * D
        i5 = 0 <= a <= 2 * mm
        i6 = (Re_.subs(sub) + 8 * a ** 2 / mm) >= mm / 2
        assert a.is_Rational and mm.is_Rational
        ok = (e1 == 0 and e2 == 0 and e3 == 0 and e4 == 0 and all(bool(q) for q in (i1, i2, i3, i4, i5, i6)))
        bad += (not ok)
        if not ok:
            print("   FAIL", N, pt, v, e1, e2, e3, e4, i1, i2, i3, i4, i5, i6)
    print("B   N = %d: %d exact rational points, failures: %d" % (N, trials, bad))


check(1, 40)
check(2, 40)
check(3, 25)

# ---------------------------------------------------------------- (C)
lhs2 = sp.Rational(4000 ** 2 * 3, 28 ** 2)     # (4000 sqrt3/28)^2
rhs2 = sp.Rational(168 ** 2 * 2)               # (168 sqrt2)^2
print("C1  (4000 sqrt(3)/28)^2 = %s = %.4f  >  (168 sqrt 2)^2 = %s :" % (lhs2, float(lhs2), rhs2), lhs2 > rhs2)
print("C2  3/28 * 3^(-1/2) = sqrt(3)/28 :", sp.simplify(sp.Rational(3, 28) / sp.sqrt(3) - sp.sqrt(3) / 28) == 0)
print("C3  336/(2 (1/2)^(1/2)) = 168 sqrt 2 :", sp.simplify(336 / (2 * sp.sqrt(sp.Rational(1, 2))) - 168 * sp.sqrt(2)) == 0)
print("C4  smallest C0 for which the printed chain of estimates closes: 168 sqrt2 * 28/sqrt3 = %.2f" % float(168 * sp.sqrt(2) * 28 / sp.sqrt(3)))
