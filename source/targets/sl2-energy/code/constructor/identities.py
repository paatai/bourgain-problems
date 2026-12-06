"""Symbolic checks of every polynomial identity used in CONSTRUCTOR.md (exact, sympy).

Run: python3 identities.py   (prints OK lines; raises AssertionError on failure)
"""
import sympy as sp

a, b, c, d, p, q, s, u, r, t = sp.symbols('a b c d p q s u r t')
v1, v2, w1, w2, x1, x2, y1, y2 = sp.symbols('v1 v2 w1 w2 x1 x2 y1 y2')
th, ph, t1, t2 = sp.symbols('theta phi t1 t2', real=True)


def pol(X, Y):
    """<X,Y> = x11 y22 + x22 y11 - x12 y21 - x21 y12 (polarisation of det)."""
    return X[0, 0]*Y[1, 1] + X[1, 1]*Y[0, 0] - X[0, 1]*Y[1, 0] - X[1, 0]*Y[0, 1]


def check(expr, name):
    assert sp.expand(expr) == 0, (name, sp.factor(expr))
    print('OK', name)


X = sp.Matrix(2, 2, sp.symbols('X11 X12 X21 X22'))
Y = sp.Matrix(2, 2, sp.symbols('Y11 Y12 Y21 Y22'))
A = sp.Matrix([[a, b], [c, d]])
M = sp.Matrix([[p, q], [s, u]])
D = M.det()
rel = A.det() - 1                      # ad - bc - 1

# (I1) det(X+Y) = det X + det Y + <X,Y>;  <X,Y> = tr(X adj Y) = tr(adj(X) Y)
check((X+Y).det() - X.det() - Y.det() - pol(X, Y), 'I1 polarisation')
check(pol(X, Y) - (X*Y.adjugate()).trace(), 'I1b <X,Y>=tr(X adj Y)')
check(pol(X, Y) - (X.adjugate()*Y).trace(), 'I1c <X,Y>=tr(adj X Y)')

# (I2) for det A = det B = 1: det(tA+(1-t)B) = 1 - t(1-t) det(A-B)   (as identity in the
#      ideal: we check  det(tA+(1-t)B) - [t^2 detA + (1-t)^2 detB + t(1-t)(detA+detB-det(A-B))] = 0)
B = sp.Matrix(2, 2, sp.symbols('B11 B12 B21 B22'))
lhs = (t*A + (1-t)*B).det()
rhs = t**2*A.det() + (1-t)**2*B.det() + t*(1-t)*(A.det() + B.det() - (A-B).det())
check(lhs - rhs, 'I2 line identity (gives 1 - t(1-t)det(A-B) when detA=detB=1)')

# (I3) divisor identity: (pb-aq)(pc-as) + (D a^2 - p D a + p^2)
#      = -p^2 (ad-bc-1) + p a (<M,g> - D)      with g = A, <M,g> = pd + ua - qc - sb
lin = pol(M, A) - D
check(pol(M, A) - (p*d + u*a - q*c - s*b), 'I3a <M,g> formula')
check((p*b - a*q)*(p*c - a*s) + (D*a**2 - p*D*a + p**2) - (-p**2*rel + p*a*lin), 'I3 divisor identity')
# D=4: quadratic is (2a-p)^2 ; D(D-4) = (D-2)^2 - 4
Dd = sp.symbols('Dd')
check((4*a**2 - 4*p*a + p**2) - (2*a - p)**2, 'I3b D=4 square')
check(Dd*(Dd-4) - ((Dd-2)**2 - 4), 'I3c D(D-4)=(D-2)^2-4')
# integer solutions of D(D-4)=k^2: brute force over a large range
from math import isqrt
sq = [Dv for Dv in range(-10**6, 10**6+1) if Dv*(Dv-4) >= 0 and isqrt(Dv*(Dv-4))**2 == Dv*(Dv-4)]
assert sq == [0, 4], sq
print('OK I3d D(D-4) is a square only for D in {0,4} (|D|<=1e6)')

# (I4) BK spacing identity, corrected sign:  r v1 = (b r - a s)(a v2 - c v1) on {detA=1, <A,M>=0}
Mr1 = sp.Matrix([[r*v1, s*v1], [r*v2, s*v2]])
check(r*v1 - (b*r - a*s)*(a*v2 - c*v1) - (a*pol(A, Mr1) - r*v1*rel), 'I4 corrected (6.21)')
# BK printed version (c v1 + a v2)(br - as) is NOT an identity: explicit instance
inst = {a: 2, b: 1, c: 1, d: 1, v1: 1, v2: 0, r: 1, s: 1}
assert A.subs(inst).det() == 1 and pol(A, Mr1).subs(inst) == 0
assert (r*v1).subs(inst) == 1 and ((c*v1 + a*v2)*(b*r - a*s)).subs(inst) == -1
print('OK I4b printed (6.21) fails at A=[[2,1],[1,1]], M=[[1,1],[0,0]] (value -1 vs 1)')

# (I5) <X, v w^T> = (J'v)^T X (J'w) with J'x = (x2,-x1); and det(X + v w^T) = det X (1 + w^T X^{-1} v)
vv = sp.Matrix([v1, v2]); ww = sp.Matrix([w1, w2])
Jp = lambda z: sp.Matrix([z[1], -z[0]])
check(pol(X, vv*ww.T) - (Jp(vv).T*X*Jp(ww))[0, 0], 'I5 <X,vw^T>')
check((X + vv*ww.T).det() - X.det() - (ww.T*X.adjugate()*vv)[0, 0], 'I5b matrix determinant lemma')

# (I6) slab trace formula: tr(a_{-t1} k_{th} a_{t2} k_{ph})
k = lambda x: sp.Matrix([[sp.cos(x), sp.sin(x)], [-sp.sin(x), sp.cos(x)]])
at = lambda x: sp.Matrix([[sp.exp(x), 0], [0, sp.exp(-x)]])
tr = (at(-t1)*k(th)*at(t2)*k(ph)).trace()
target = sp.cos(th)*sp.cos(ph)*(sp.exp(t1-t2) + sp.exp(t2-t1)) - sp.sin(th)*sp.sin(ph)*(sp.exp(t1+t2) + sp.exp(-t1-t2))
check(sp.simplify(tr - target), 'I6 slab trace formula')
# Frobenius norm of k a_t k = sqrt(e^{2t}+e^{-2t})
G = k(th)*at(t1)*k(ph)
check(sp.simplify(sum(e**2 for e in G) - (sp.exp(2*t1) + sp.exp(-2*t1))), 'I6b |k a_t k|_F^2')
# rank-one part: G - e^{t} k E11 k has Frobenius norm e^{-t}
E11 = sp.Matrix([[1, 0], [0, 0]])
R1 = G - sp.exp(t1)*k(th)*E11*k(ph)
check(sp.simplify(sum(e**2 for e in R1) - sp.exp(-2*t1)), 'I6c distance to cone <= e^{-t}')

# (I7) unipotent pairs: g' = g(I + t u ubar^T) has det(g+g') = 4 and det(g - g') = 0
u1, u2 = sp.symbols('u1 u2')
uu = sp.Matrix([u1, u2]); ub = sp.Matrix([-u2, u1])
Nn = uu*ub.T
assert sp.expand(Nn*Nn) == sp.zeros(2, 2); print('OK I7a nilpotent')
gp = A*(sp.eye(2) + t*Nn)
check(sp.expand((A + gp).det() - 4*A.det()), 'I7b det(g+g\') = 4 det g')
check(sp.expand((A - gp).det()), 'I7c det(g-g\') = 0')
check(sp.expand((A - gp*(-1)).det() - 4*A.det()), 'I7d det(g-(-g\'))=4 => det(g+(-g\'))=0 class')

# (I8) quaternion model (-1,3)_Q: iota(x0+x1 i+x2 j+x3 ij) has det = x0^2+x1^2-3x2^2-3x3^2
x0, x3 = sp.symbols('x0 x3')
r3 = sp.sqrt(3)
I_ = sp.Matrix([[0, -1], [1, 0]]); J_ = sp.Matrix([[r3, 0], [0, -r3]])
assert sp.expand(I_*I_ + sp.eye(2)) == sp.zeros(2, 2)
assert sp.expand(J_*J_ - 3*sp.eye(2)) == sp.zeros(2, 2)
assert sp.expand(I_*J_ + J_*I_) == sp.zeros(2, 2)
Xq = x0*sp.eye(2) + x1*I_ + x2*J_ + x3*I_*J_
check(Xq.det() - (x0**2 + x1**2 - 3*x2**2 - 3*x3**2), 'I8 nrd = det')
check(sum(e**2 for e in Xq) - 2*(x0**2 + x1**2 + 3*x2**2 + 3*x3**2), 'I8b Frobenius norm')

# (I9) frame computation: for a on the cone {det=0}, w in T_a (i.e. <a,w>=0): det(w + r a) = det(w)
aa = sp.Matrix([[1, x1], [x2, x1*x2]])           # e(u) with u=(x1,x2)
assert sp.expand(aa.det()) == 0
W = sp.Matrix(2, 2, sp.symbols('W11 W12 W21 W22'))
expr = (W + r*aa).det() - W.det() - r*pol(W, aa)
check(expr, 'I9 det(w + r a) = det w + r<w,a>  (=det w on T_a)')
print('ALL IDENTITIES OK')
