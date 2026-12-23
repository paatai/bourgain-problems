#!/usr/bin/env python3
"""Audit of paper p151 version B (tex c68d6aeb), Sections 6.1-6.3: every identity and every numerical constant, exact arithmetic."""
import sympy as sp, itertools
from fractions import Fraction as Fr
ok = []
def chk(name, cond):
    ok.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name)
Z = lambda e: sp.expand(e) == 0
a, b, m, x, y = sp.symbols('a b m x y')
psi = [(a-b)**2, a**2-2*a*b, b**2-2*a*b, -a*b]
chk('(2.6) psi0 = psi1+psi2-2psi3', Z(psi[0]-psi[1]-psi[2]+2*psi[3]))
chk('(2.6) psi1psi2 = 2psi1psi3+2psi2psi3-3psi3^2', Z(psi[1]*psi[2]-2*psi[1]*psi[3]-2*psi[2]*psi[3]+3*psi[3]**2))
chk('(2.4) link: sums', Z((m+psi[0])+2*(m+psi[3])-m-(m+psi[1])-(m+psi[2])))
chk('(2.4) link: squares', Z((m+psi[0])**2+2*(m+psi[3])**2-m**2-(m+psi[1])**2-(m+psi[2])**2))
B5 = [psi[1]**2, psi[2]**2, psi[3]**2, psi[1]*psi[3], psi[2]*psi[3]]
mons = [a**4, a**3*b, a**2*b**2, a*b**3, b**4]
chk('five quartic forms independent', sp.Matrix([[sp.Poly(f, a, b).coeff_monomial(mo) for mo in mons] for f in B5]).rank() == 5)
# Section 6.1
h0, h1, h2, h3, n, n_ = sp.symbols('h0 h1 h2 h3 n n_')
S = h1+h2+h3-h0; Q = h1**2+h2**2+h3**2-h0**2; D = 2*Q-S**2
chk('(6.2) D=(n-n\')^2 if n+n\'=S, n^2+n\'^2=Q', Z(2*(n**2+n_**2)-(n+n_)**2-(n-n_)**2))
chk('(6.1) |F| <= 3(10J)^6 for J=1..100', all((10*J)**2+(10*J)**5+2*(10*J)**6 <= 3*(10*J)**6 for J in range(1, 101)))
# Step 3: parts of degree 4,3,2
q2, q2_, l1, k0, k0_ = sp.symbols('q2 q2_ l1 k0 k0_')  # n2,n2',n1 (n1'=-n1), n0,n0'
t = sp.symbols('t')  # grading: (a,b)->t(a,b)
expr = sp.expand((q2*t**2+l1*t+k0)**2+(q2_*t**2-l1*t+k0_)**2)
P = sp.Poly(expr, t)
chk('(6.4),(6.5) from (6.3)', Z(P.coeff_monomial(t**4)-(q2**2+q2_**2)) and Z(P.coeff_monomial(t**3)-2*l1*(q2-q2_)) and Z(P.coeff_monomial(t**2)-2*m*(q2+q2_)-2*(l1**2+q2*(k0-m)+q2_*(k0_-m))))
# Step 4
vals = [[f.subs({a: p, b: q}) for f in psi[1:]] for p, q in ((1, 0), (0, 1), (1, 1))]
chk('Step 4: values at (1,0),(0,1),(1,1)', vals == [[1, 0, 0], [0, 1, 0], [-1, -1, -1]])
names = {(0,0,0): 0, (1,1,0): psi[0], (1,0,1): psi[1], (0,1,1): psi[2], (0,0,1): psi[3]}; pairs = {}
for X in itertools.product((0, 1), repeat=3):
    f = X[0]*psi[1]+X[1]*psi[2]+(X[2]-X[0]-X[1])*psi[3]
    if X in names: assert Z(f-names[X])
    c = sp.symbols('c0:5'); sol = sp.solve(sp.Poly(sp.expand(f**2-sum(ci*g for ci, g in zip(c, B5))), a, b).coeffs(), c, dict=True)[0]
    pr = (sol.get(c[3], 0)/2, sol.get(c[4], 0)/2); assert pr == (X[0]*(X[1]+X[2]-1), X[1]*(X[0]+X[2]-1)); pairs[X] = pr
zero = [X for X in pairs if pairs[X] == (0, 0)]
chk('Step 4: pair is (0,0) exactly for the five triples of 0,psi0..psi3', set(zero) == set(names))
chk('Step 4: other pairs (-1,0),(0,-1),(1,1)', [pairs[X] for X in ((1,0,0),(0,1,0),(1,1,1))] == [(-1,0),(0,-1),(1,1)])
chk('Step 4: two pairs with sum (0,0) are both (0,0)', all((pairs[X][0]+pairs[Y][0], pairs[X][1]+pairs[Y][1]) != (0,0) or (X in zero and Y in zero) for X in pairs for Y in pairs))
# complete solution of the quartic equation (6.4) over the 64 pairs, with p,p',p'' computed: independent of the argument above
sols = 0
for X, Y in itertools.product(pairs, repeat=2):
    f = X[0]*psi[1]+X[1]*psi[2]+(X[2]-X[0]-X[1])*psi[3]; g = Y[0]*psi[1]+Y[1]*psi[2]+(Y[2]-Y[0]-Y[1])*psi[3]
    p, p1, p2 = X[0]+Y[0], X[1]+Y[1], X[2]-X[0]-X[1]+Y[2]-Y[0]-Y[1]
    if Z(f**2+g**2-p*psi[1]**2-p1*psi[2]**2-p2*psi[3]**2): sols += 1; assert X in zero and Y in zero
chk('(6.4): 25 ordered solutions, all from {0,psi0..psi3}', sols == 25)
# Step 6, 7
chk('Step 6: psi1=a(a-2b), psi2=b(b-2a), psi3=-ab', Z(psi[1]-a*(a-2*b)) and Z(psi[2]-b*(b-2*a)))
Mi, h = sp.symbols('Mi h')
chk('Step 7: D=(h-h0)(h+3h0-4Mi)', Z(2*(2*Mi**2+h**2-h0**2)-(2*Mi+h-h0)**2-(h-h0)*(h+3*h0-4*Mi)))
chk('Step 7: s_i<2, >2, s_r != 0: negative components sum <= -2', all(min(2*(2-s), 0)+min(2*(s-2), 0) <= -2 for s in range(-50, 51) if s != 2) and all(min(-2*s, 0)+min(2*s, 0) <= -2 for s in range(-50, 51) if s))
# (b)
M0, f0, f1, f2, f3 = sp.symbols('M0 phi0 phi1 phi2 phi3')
def Dsig(s0, s1, s2, s3):
    H = [s0*(M0+f0), s1*(M0+f1), s2*(M0+f2), s3*(M0+f3)]
    return sp.Poly(sp.expand(2*(H[1]**2+H[2]**2+H[3]**2-H[0]**2)-(H[1]+H[2]+H[3]-H[0])**2), M0)
allok = True
for sg in itertools.product((1, -1), repeat=4):
    vs = sg[1]+sg[2]+sg[3]-sg[0]; allok &= Z(Dsig(*sg).coeff_monomial(M0**2)-(4-vs**2))
chk('(b): coefficient of M0^2 is 4-varsigma^2', allok)
chk('(b) varsigma=2: coefficient of M0 is 8(phi3-phi0)', Z(Dsig(-1, 1, 1, -1).coeff_monomial(M0)-8*(f3-f0)))
D0 = Dsig(1, 1, 1, -1); nn = 2*M0+f1+f2+f3-f0
chk('(b) varsigma=0: D-(n-n\')^2 = -4(phi0-phi1)(phi0-phi2)', Z(D0.as_expr()-nn**2+4*(f0-f1)*(f0-f2)))
chk('(b) varsigma=0: discriminant 64(phi0-phi1)(phi0-phi2)', Z(sp.discriminant(D0.as_expr(), M0)-64*(f0-f1)*(f0-f2)))
# Lemma 11
s = sp.symbols('s'); F = sp.Function('F')(s); hh = sp.sqrt(F); G = 4*F**2*F.diff(s, 3)-6*F*F.diff(s)*F.diff(s, 2)+3*F.diff(s)**3
chk("Lemma 11: h'''=G/(8F^(5/2))", sp.simplify(hh.diff(s, 3)-G/(8*F**sp.Rational(5, 2))) == 0)
chk('Lemma 11: 6l-6<5l for l=1..4; 4+9+20=33; 33+34+102=169<=170', all(6*l-6 < 5*l for l in range(1, 5)) and 4+9+20 == 33 and 33+34+3*34 == 169)
chk('Lemma 11: 3*4^(1/3)<=5', 27*4 <= 125)
# Lemma 12
c0, c1, c2, c3, c4 = sp.symbols('c0:5')
W = 8*c4**2*s**2+4*c3*c4*s+4*c2*c4-c3**2; G1 = 8*c1*c4**2-4*c2*c3*c4+c3**3; G0 = 64*c0*c4**3-(4*c2*c4-c3**2)**2
FF = c0+c1*s+c2*s**2+c3*s**3+c4*s**4
chk('Lemma 12: 64c4^3F=W^2+8c4G1s+G0', Z(64*c4**3*FF-W**2-8*c4*G1*s-G0))
chk('Lemma 12, l=2', sp.simplify(c2*(s+c1/(2*c2))**2-(c1**2-4*c0*c2)/(4*c2)-(c0+c1*s+c2*s**2)) == 0)
deg = {c0: 4, c1: 3, c2: 2, c3: 1, c4: 0}; dg = lambda e: max(sum(deg[g]*p for g, p in zip((c0, c1, c2, c3, c4), mo)) for mo in sp.Poly(sp.expand(e), c0, c1, c2, c3, c4).monoms())
chk('Lemma 12: degrees of Delta: l=2: %d<=8, G1: %d, G0: %d <=4' % (dg(c2*(c1**2-4*c0*c2)), dg(G1), dg(G0)), dg(c2*(c1**2-4*c0*c2)) <= 8 and dg(G1) <= 4 and dg(G0) <= 4)
# (6.7)
xr, br, Mm = sp.symbols('xr br Mm'); ar = xr+br; Mr = Mm+(ar-br)**2
chk('(6.7)', Z(Mr-Mm-xr**2) and Z(Mr-br**2-(Mm-br**2+xr**2)) and Z(Mr-ar**2-(Mm-br**2-2*xr*br)) and Z(Mr-(ar**2-ar*br+br**2)-(Mm-br**2-xr*br)))
# Step 1: worst-case constants (units x_* b_*), Step 2
lo, hi = Fr(-21, 100), Fr(31, 100); X2, XB = Fr(121, 100), Fr(121, 100)
chk('Step 1: max(|alpha|,|beta|,|g|)<=2.63 x_*b_*', max(hi+X2, -lo, -lo+2*XB, hi, -lo+XB) == Fr(263, 100))
chk('Step 1: 1+0.31/9<=1.04; 1.04<=1.2', 1+Fr(31, 900) <= Fr(104, 100))
chk('Step 1: (1+1/(10J))^2<=1+0.21/J, J=1..1000', all((1+Fr(1, 10*J))**2 <= 1+Fr(21, 100*J) for J in range(1, 1001)))
chk('Step 2: 6*1.2^2<=9', 6*Fr(144, 100) <= 9)
chk('Step 2: (1.02e7)^9<=1.2e63 and 1.2e63*300<=1e66', (102*10**5)**9 <= 12*10**62 and 12*10**62*300 <= 10**66)
bad = 0
for J in list(range(1, 60))+[100, 1000, 10**4, 10**6, 10**9]:
    for R in (3, 4, 5, 10, 100, 1000, 10**5, 10**9):
        L = 10**66*J**38*(R*R+J); H = 300*J*J*(R*R+J)*L*L; Ms = 100*J*J*R*R*L*L
        bad += not (H <= L**3 and (102*10**5*J**4)**9*H <= L**3 and 4*(3*(10*J)**6+(10*J)**4)*8 <= L and 32*10**6*J**6 >= 8*(3*(10*J)**6+(10*J)**4) and 100*L <= Ms and Ms == 10**134*J**78*R**2*(R*R+J)**2 and R*R*H == 3*(R*R+J)*Ms)
        # |B2| <= (10J)^4 L^(2J) 510 H^(1/9)L^(2/3) <= L^(2J+1)/2  <=>  (1020 (10J)^4)^9 H L^6 <= L^9
        bad += not ((1020*(10*J)**4)**9*H <= L**3)
chk('Steps 1, 2: all inequalities between J,R,L,H,M_* for 512 pairs (J,R)', bad == 0)
print('ALL OK' if all(ok) else 'SOME FAILED', len(ok), 'checks')
