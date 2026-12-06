"""AUDITOR2: exact symbolic checks of the algebraic identities used in ALT.md, Lemmas 1, 2, 4, 5.

Run: python3 identities_a2.py      (prints ALL OK at the end)
"""
import sympy as sp

ok = True


def check(name, expr):
    global ok
    e = sp.simplify(sp.expand(expr))
    flag = (e == 0)
    ok &= flag
    print(f"{'OK  ' if flag else 'FAIL'} {name}: residual = {e}")


a, b, c, d, t, k = sp.symbols('a b c d t k')
x1, x2, w1, w2, y1, y2 = sp.symbols('x1 x2 w1 w2 y1 y2')
A = sp.Matrix([[a, b], [c, d]])
J = sp.Matrix([[0, -1], [1, 0]])
x = sp.Matrix([x1, x2])
w = sp.Matrix([w1, w2])
y = sp.Matrix([y1, y2])

# Lemma 1, step 2: det(A + t w y^T) = det A + t y^T adj(A) w   (matrix determinant lemma, exact for 2x2)
check("L1 det(A + t w y^T) = det A + t y^T adj(A) w",
      (A + t * w * y.T).det() - (A.det() + t * (y.T * A.adjugate() * w)[0]))

# Lemma 1, step 4: C x = w  =>  (C + k w (Jx)^T) x = w, and det(C + k w (Jx)^T) = det C + k (Jx)^T adj(C) w;
# with C x = w and det C = 1, adj(C) w = adj(C) C x = x, and (Jx)^T x = 0.
check("L1 (Jx)^T x = 0", ((J * x).T * x)[0])
check("L1 adj(A) A = det(A) I", (A.adjugate() * A - A.det() * sp.eye(2)).norm() ** 2)

# Lemma 1, step 5 / Lemma 2: A^T J A = det(A) J
check("L1 A^T J A = det(A) J", ((A.T * J * A) - A.det() * J).norm() ** 2)

# Frobenius norm of a step: ||w (Jx)^T||^2 = |w|^2 |x|^2
st = w * (J * x).T
check("L1 ||w (Jx)^T||_F^2 = |w|^2|x|^2", sum(e ** 2 for e in st) - (w1 ** 2 + w2 ** 2) * (x1 ** 2 + x2 ** 2))

# Lemma 5: det(I + A^T A) = 1 + ||A||^2 + det(A)^2
check("L5 det(I + A^T A) = 1 + ||A||^2 + det(A)^2",
      (sp.eye(2) + A.T * A).det() - (1 + a ** 2 + b ** 2 + c ** 2 + d ** 2 + A.det() ** 2))

# Lemma 4: in the orthonormal basis e = Jx/|x|, f = x/|x|, with C e = s = sigma*what + h*what_perp, C f = q = |q| what:
# C^T C = [[sigma^2 + h^2, sigma |q|], [sigma |q|, |q|^2]] and the top eigenvector angle gamma from e satisfies
# tan(2 gamma) = 2 sigma |q| / (sigma^2 + h^2 - |q|^2).
sig, h, qn = sp.symbols('sigma h q', real=True)
G = sp.Matrix([[sig ** 2 + h ** 2, sig * qn], [sig * qn, qn ** 2]])
gam = sp.symbols('gamma', real=True)
v = sp.Matrix([sp.cos(gam), sp.sin(gam)])
# eigenvector condition: (G v) x v = 0  <=>  sin/cos relation; equivalent to tan 2gamma = 2 G12/(G11 - G22)
cross = (G * v)[1] * v[0] - (G * v)[0] * v[1]
check("L4 eigenvector condition <-> tan2g formula",
      sp.simplify(sp.expand_trig(cross - (sp.Rational(1, 2) * (G[1, 1] - G[0, 0]) * sp.sin(2 * gam)
                                         + G[0, 1] * sp.cos(2 * gam)))))
F = 2 * sig * qn / (sig ** 2 + h ** 2 - qn ** 2)
Fp_claim = -2 * qn * (sig ** 2 + qn ** 2 - h ** 2) / (sig ** 2 + h ** 2 - qn ** 2) ** 2
check("L4 F'(sigma) formula", sp.diff(F, sig) - Fp_claim)

# Lemma 4: det C = 1 forces |s ^ q| = 1, i.e. |h| |q| = 1 (h = component of s orthogonal to q)
# s = sigma*what + h*what_perp, q = |q| what  ->  s ^ q = -h |q|
wh = sp.Matrix([sp.Symbol('p1', real=True), sp.Symbol('p2', real=True)])
whp = J * wh
s_vec = sig * wh + h * whp
q_vec = qn * wh
wedge = s_vec[0] * q_vec[1] - s_vec[1] * q_vec[0]
check("L4 s^q = -h|q| (|what| = 1)", sp.simplify(wedge.subs(wh[1] ** 2, 1 - wh[0] ** 2) + h * qn * (wh[0] ** 2 + wh[1] ** 2)).subs(
    wh[1] ** 2, 1 - wh[0] ** 2))

# KAK trace identity used by the BK slab lemma (F1)
th, ph, t1, t2 = sp.symbols('theta phi t1 t2', real=True)


def kmat(z):
    return sp.Matrix([[sp.cos(z), sp.sin(z)], [-sp.sin(z), sp.cos(z)]])


def amat(z):
    return sp.Matrix([[sp.exp(z), 0], [0, sp.exp(-z)]])


lhs = (kmat(th) * amat(t2) * kmat(ph) * amat(-t1)).trace()
rhs = sp.cos(th) * sp.cos(ph) * (sp.exp(t1 - t2) + sp.exp(t2 - t1)) - sp.sin(th) * sp.sin(ph) * (sp.exp(t1 + t2) + sp.exp(-t1 - t2))
check("F1 KAK trace identity", sp.simplify(lhs - rhs))

print("ALL OK" if ok else "SOME CHECK FAILED")
