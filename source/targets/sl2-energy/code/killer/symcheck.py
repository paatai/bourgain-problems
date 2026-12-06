#!/usr/bin/env python3
"""KILLER symbolic checks for targets/sl2-energy (BK = arXiv:1310.7190v3, Section 6).

1. det(X+Y) = det X + det Y + tr(adj(X) Y).
2. Spacing identity behind (6.21): on {ad-bc=1, tr(A^{-1} M)=0, M = v (r,s)} one has
   r v1 = (a v2 - c v1)(b r - a s); BK print (c v1 + a v2)(br - as) (from 'ad = 1 - bc').
   Search for an integer instance where the printed version fails.
3. Divisor identity (STATUS 8.4): on X_M = {det g = 1, <M,g> = det M},
   (p b - a q)(p c - a s) = -(D a^2 - p D a + p^2), D = det M.
4. Trace formula of lem:slab and the KAK -> (x,y,z,w) formulas.
5. D(D-4) is a square only for D in {0,4}; quaternion order checks for (-1,3)_Q.
"""
import itertools
import sympy as sp

a, b, c, d, p, q, s, u, r, ss, v1, v2 = sp.symbols('a b c d p q s u r ss v1 v2')
X = sp.Matrix(sp.symbols('x0:4')).reshape(2, 2)
Y = sp.Matrix(sp.symbols('y0:4')).reshape(2, 2)

# 1
lhs = (X + Y).det()
rhs = X.det() + Y.det() + (X.adjugate() * Y).trace()
assert sp.expand(lhs - rhs) == 0
print("1. det(X+Y) = det X + det Y + tr(adj X . Y): OK")

# 2
A = sp.Matrix([[a, b], [c, d]])
Mv = sp.Matrix([[r * v1, ss * v1], [r * v2, ss * v2]])
tr_adjA_M = sp.expand((A.adjugate() * Mv).trace())   # = d r v1 - b r v2 - c ss v1 + a ss v2  (6.20)
assert sp.expand(tr_adjA_M - (d*r*v1 - b*r*v2 - c*ss*v1 + a*ss*v2)) == 0
# a*(6.20) with ad = 1 + bc:
expr = sp.expand(a * tr_adjA_M).subs(a * d, 1 + b * c)
expr = sp.expand(expr)
correct = sp.expand(r * v1 - (a * v2 - c * v1) * (b * r - a * ss))
assert sp.expand(expr - correct) == 0
print("2. a*(6.20) with ad=1+bc  <=>  r v1 = (a v2 - c v1)(b r - a s): OK")

found = None
R = range(-4, 5)
for aa, bb, cc in itertools.product(R, R, R):
    if aa == 0:
        continue
    if (1 + bb * cc) % aa:
        continue
    dd = (1 + bb * cc) // aa
    for vv1, vv2, rr, sss in itertools.product(range(-3, 4), repeat=4):
        if (vv1, vv2) == (0, 0) or (rr, sss) == (0, 0) or sp.gcd(vv1, vv2) != 1:
            continue
        if dd * rr * vv1 - bb * rr * vv2 - cc * sss * vv1 + aa * sss * vv2 != 0:
            continue
        ok_correct = (rr * vv1 == (aa * vv2 - cc * vv1) * (bb * rr - aa * sss))
        ok_printed = (rr * vv1 == (cc * vv1 + aa * vv2) * (bb * rr - aa * sss))
        assert ok_correct
        if not ok_printed and found is None:
            found = (aa, bb, cc, dd, vv1, vv2, rr, sss)
print("   integer instance where BK's printed (6.21) identity fails (a,b,c,d,v1,v2,r,s):", found)
print("   (the inequality (6.21) is still true with |a v2 - c v1|, and k=(v2,-v1) is in the k-range of (6.22))")

# 3
g = sp.Matrix([[a, b], [c, d]])
Mm = sp.Matrix([[p, q], [s, u]])
D = Mm.det()
pair = p * d + u * a - q * c - s * b          # <M,g> = tr(g adj M)
assert sp.expand(pair - (g * Mm.adjugate()).trace()) == 0
dsol = sp.solve(sp.Eq(pair, D), d)[0]
lhs3 = sp.expand(((p * b - a * q) * (p * c - a * s)) * p**0)
detg = sp.expand((a * dsol - b * c) - 1)        # = 0 on X_M
target = -(D * a**2 - p * D * a + p**2)
# show lhs3 - target is a multiple of (det g - 1) after clearing p
diff = sp.simplify(sp.expand(lhs3 - target) - sp.expand(p * p * detg) * 0)
chk = sp.simplify(sp.expand((lhs3 - target)) - sp.expand(-p * (a * (D - u * a + q * c + s * b) - p * b * c - p)))
assert chk == 0
print("3. (pb-aq)(pc-as) + (D a^2 - pDa + p^2) = -p*(a*(pd) - p bc - p) with pd = D-ua+qc+sb:  OK")
print("   so on X_M (det g = 1, <M,g> = D) the divisor identity holds")
# roots of D a^2 - p D a + p^2: discriminant p^2 D (D-4)
disc = sp.discriminant(sp.Symbol('Dd') * a**2 - p * sp.Symbol('Dd') * a + p**2, a)
print("   discriminant in a:", sp.factor(disc))
sq = [DD for DD in range(-10**5, 10**5) if DD * (DD - 4) >= 0 and sp.sqrt(DD * (DD - 4)).is_integer]
print("   D in [-1e5,1e5] with D(D-4) a perfect square:", sq)

# 4
th, ph, t1, t2 = sp.symbols('theta phi t1 t2', real=True)
k = lambda x: sp.Matrix([[sp.cos(x), sp.sin(x)], [-sp.sin(x), sp.cos(x)]])
at = lambda t: sp.Matrix([[sp.exp(t), 0], [0, sp.exp(-t)]])
tr = (k(th) * at(t2) * k(ph) * at(-t1)).trace()
form = sp.cos(th) * sp.cos(ph) * (sp.exp(t1 - t2) + sp.exp(t2 - t1)) - sp.sin(th) * sp.sin(ph) * (sp.exp(t1 + t2) + sp.exp(-t1 - t2))
assert sp.simplify(sp.expand(tr - form)) == 0
print("4. lem:slab trace formula: OK")
t = sp.Symbol('t', positive=True)
Ak = k(th) * at(t) * k(ph)
x = (Ak[0, 0] + Ak[1, 1]) / 2; y = (Ak[0, 0] - Ak[1, 1]) / 2
z = (Ak[0, 1] - Ak[1, 0]) / 2; w = (Ak[0, 1] + Ak[1, 0]) / 2
checks = [x - sp.cosh(t) * sp.cos(th + ph), y - sp.sinh(t) * sp.cos(th - ph),
          z - sp.cosh(t) * sp.sin(th + ph), w - sp.sinh(t) * sp.sin(ph - th)]
assert all(sp.simplify(sp.expand(sp.expand_trig(e.rewrite(sp.exp)))) == 0 for e in checks)
print("   KAK: x=cosh t cos(th+ph), y=sinh t cos(th-ph), z=cosh t sin(th+ph), w=sinh t sin(ph-th): OK")

# 5 quaternion order Z<1,i,j,ij> in (-1,3)_Q embedded in M_2(R)
x0, x1, x2, x3 = sp.symbols('x0:4')
r3 = sp.sqrt(3)
I_ = sp.Matrix([[0, -1], [1, 0]]); J_ = sp.Matrix([[r3, 0], [0, -r3]])
assert I_ * I_ == -sp.eye(2) and J_ * J_ == 3 * sp.eye(2) and I_ * J_ == -J_ * I_
Aq = x0 * sp.eye(2) + x1 * I_ + x2 * J_ + x3 * I_ * J_
assert sp.expand(Aq.det() - (x0**2 + x1**2 - 3 * x2**2 - 3 * x3**2)) == 0
fro = sp.expand(sum(e**2 for e in Aq))
assert sp.expand(fro - 2 * (x0**2 + x1**2 + 3 * x2**2 + 3 * x3**2)) == 0
print("5. (-1,3)_Q order: det = x0^2+x1^2-3x2^2-3x3^2, ||A||_F^2 = 2(x0^2+x1^2+3x2^2+3x3^2): OK")
# anisotropy mod 3 descent check numerically on a box
iso = [(e0, e1, e2, e3) for e0, e1, e2, e3 in itertools.product(range(-30, 31), repeat=4)
       if (e0, e1, e2, e3) != (0, 0, 0, 0) and e0 * e0 + e1 * e1 - 3 * e2 * e2 - 3 * e3 * e3 == 0]
print("   isotropic vectors of x0^2+x1^2-3x2^2-3x3^2 in [-30,30]^4:", len(iso), "(division algebra => 0)")
