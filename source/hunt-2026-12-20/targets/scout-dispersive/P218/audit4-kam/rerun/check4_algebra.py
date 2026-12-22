"""Exact symbolic checks (sympy) for CONSTRUCTOR4.md.

(1) {th,y} = 1 for q = y^{1/2} e^{-i th}, qt = y^{1/2} e^{i th} and {G,F} = -i (G_q F_qt - G_qt F_q).
(2) The homological equation (4.7) with the operators L_0,...,L_5, for 1 angle and 2 normal modes and
    general P (coefficients are free symbols), general h(y), general Q(y) (matrix of functions of y).
(3) Taylor's formula of Step 5: the identity W := {N,F}+P_low = Nh+Er, G_t = (1-t)W+P.
(4) The resonant part (2.6) of P for p = 1, 2 (three modes, one site and two sites) and its second derivatives.
"""
import sympy as sp
from itertools import product

I = sp.I

# ---------- (1)
q, qt = sp.symbols('q qt', positive=True)
th = sp.log(qt/q)/(2*I)
y = q*qt
br = -I*(sp.diff(th, q)*sp.diff(y, qt) - sp.diff(th, qt)*sp.diff(y, q))
print('(1) {th,y} =', sp.simplify(br))

# ---------- (2)
# one tangential mode (angle t, action y), two normal modes z1, z2
t, Y = sp.symbols('t y')
z = sp.symbols('z1 z2')
zt = sp.symbols('w1 w2')          # w = z tilde
h = sp.Function('h')(Y)
Q = sp.Matrix(2, 2, lambda i, j: sp.Function('Q%d%d' % (i+1, j+1))(Y))
om = sp.diff(h, Y)

Z = sp.Matrix(z)
ZT = sp.Matrix(zt)
N = h + (ZT.T*Q*Z)[0]


def PB(G, F):
    r = sp.diff(G, t)*sp.diff(F, Y) - sp.diff(G, Y)*sp.diff(F, t)
    for a, b in zip(z, zt):
        r += -I*(sp.diff(G, a)*sp.diff(F, b) - sp.diff(G, b)*sp.diff(F, a))
    return r


k = sp.symbols('k', integer=True, nonzero=True)
e = sp.exp(I*k*t)
# coefficients of F as functions of y
F0 = sp.Function('F0')(Y)
f = sp.Matrix([sp.Function('f%d' % i)(Y) for i in (1, 2)])
ft = sp.Matrix([sp.Function('ft%d' % i)(Y) for i in (1, 2)])
a11, a12, a22 = [sp.Function(n)(Y) for n in ('a11', 'a12', 'a22')]
A = sp.Matrix([[a11, a12], [a12, a22]])
B = sp.Matrix(2, 2, lambda i, j: sp.Function('b%d%d' % (i+1, j+1))(Y))
c11, c12, c22 = [sp.Function(n)(Y) for n in ('c11', 'c12', 'c22')]
Cc = sp.Matrix([[c11, c12], [c12, c22]])
Fd0 = F0*e
Fd1 = ((f.T*Z)[0] + (ft.T*ZT)[0])*e
Fd2 = (sp.Rational(1, 2)*(Z.T*A*Z)[0] + (ZT.T*B*Z)[0] + sp.Rational(1, 2)*(ZT.T*Cc*ZT)[0])*e
F = Fd0 + Fd1 + Fd2

# define P by the equations  L_i(...) = -i P...,  that is P = i L_i(...)
ko = k*om
P0 = I*ko*F0
p1 = I*(ko*f - Q.T*f)
pt1 = I*(ko*ft + Q*ft)
A1 = I*(ko*A - Q.T*A - A*Q)
B1 = I*(ko*B + Q*B - B*Q)
C1 = I*(ko*Cc + Q*Cc + Cc*Q.T)
Pprime2 = (sp.Rational(1, 2)*(Z.T*A1*Z)[0] + (ZT.T*B1*Z)[0] + sp.Rational(1, 2)*(ZT.T*C1*ZT)[0])*e
dQ = sp.diff(Q, Y)
quad = (ZT.T*dQ*Z)[0]
P2 = Pprime2 + quad*sp.diff(Fd0, t)
P = P0*e + ((p1.T*Z)[0] + (pt1.T*ZT)[0])*e + P2
Er = -quad*sp.diff(Fd1 + Fd2, t)
res = sp.expand(sp.simplify(sp.expand(PB(N, F) + P - Er)))
print('(2) {N,F}+P-Er (should be 0, no k = 0 part here):', sp.simplify(res))
print('    A1 symmetric:', sp.simplify(A1 - A1.T) == sp.zeros(2, 2), ' C1 symmetric:', sp.simplify(C1 - C1.T) == sp.zeros(2, 2))

# (2') the k = 0 terms: {N, y-dependent + zt B z} is not removed; gauge invariance: sum k = |al|-|be|
ph = sp.symbols('ph', real=True)
mon = sp.exp(I*k*t)*z[0]**2*zt[1]
mon2 = mon.subs(t, t-ph, simultaneous=True).subs({z[0]: sp.exp(I*ph)*z[0], zt[1]: sp.exp(-I*ph)*zt[1]}, simultaneous=True)
print("(2') gauge factor of e^{ikt} z1^2 zt2 :", sp.simplify(mon2/mon), ' = exp(i ph (|al|-|be|-k)) with |al|-|be| = 1')

# ---------- (3) Taylor formula, checked to third order in a parameter s in front of F and P (formal)
s, tau = sp.symbols('s tau')
# use polynomial data: N, F, P replaced by concrete polynomials in (t,y,z1,w1) to order s^3
yy, tt, z1, w1 = sp.symbols('yy tt z1 w1')


def PB1(G, F):
    return (sp.diff(G, tt)*sp.diff(F, yy) - sp.diff(G, yy)*sp.diff(F, tt)
            - I*(sp.diff(G, z1)*sp.diff(F, w1) - sp.diff(G, w1)*sp.diff(F, z1)))


Nn = yy**2 + 3*yy + (2+yy)*z1*w1
Ff = s*(tt**2*yy + tt*z1*w1 + z1**2 + w1**2 + z1*tt)
Pp = s*(tt*yy**2 + z1*w1*tt**2 + z1 + w1)


def flow(G, order=3, par=1):
    """G o Phi^par up to s^order"""
    term = G
    out = G
    for j in range(1, order+1):
        term = PB1(term, Ff)
        out += term*par**j/sp.factorial(j)
    return out


W = PB1(Nn, Ff)
lhs = flow(Nn + Pp)
Gt = (1-tau)*W + Pp
integrand = flow(PB1(Gt, Ff), par=tau)
rhs = Nn + Pp + W + sp.integrate(sp.expand(integrand), (tau, 0, 1))
diff = sp.expand(lhs - rhs)
low = [sp.simplify(diff.coeff(s, j)) for j in range(0, 4)]
print('(3) coefficients of s^0..s^3 of lhs-rhs:', low)

# ---------- (4) resonant part
lam = sp.symbols('lam')


def resonant(p, nm, nx):
    """Z_1 = resonant part of P = lam/(p+1) sum_x |u|^{2p+2}, u = sum q_n psi_n(x)."""
    qs = sp.symbols('q1:%d' % (nm+1))
    qts = sp.symbols('qt1:%d' % (nm+1))
    ps = [[sp.symbols('g%d_%d' % (n+1, x+1)) for x in range(nx)] for n in range(nm)]
    Ptot = 0
    for x in range(nx):
        u = sum(qs[n]*ps[n][x] for n in range(nm))
        ub = sum(qts[n]*ps[n][x] for n in range(nm))
        Ptot += sp.expand(u**(p+1)*ub**(p+1))
    Ptot = sp.Poly(sp.expand(Ptot), *(qs+qts))
    Is = sp.symbols('I1:%d' % (nm+1))
    Z1 = 0
    for mono, c in Ptot.terms():
        if mono[:nm] == mono[nm:]:
            Z1 += c*sp.prod([Is[n]**mono[n] for n in range(nm)])
    return sp.expand(lam/(p+1)*Z1), Is, ps


def formula(p, Is, ps):
    nm, nx = len(ps), len(ps[0])
    Z1 = 0
    for x in range(nx):
        for al in product(range(p+2), repeat=nm):
            if sum(al) == p+1:
                b = sp.multinomial_coefficients(nm, p+1)[al]
                Z1 += b**2*sp.prod([(Is[n]*ps[n][x]**2)**al[n] for n in range(nm)])
    return sp.expand(lam/(p+1)*Z1)


for p, nm, nx in ((1, 3, 2), (2, 3, 1), (2, 2, 2)):
    Z1, Is, ps = resonant(p, nm, nx)
    print('(4) p=%d, %d modes, %d sites: (2.6) correct:' % (p, nm, nx), sp.expand(Z1 - formula(p, Is, ps)) == 0)
    if p == 1:
        T = lambda n, m: sum(ps[n][x]**2*ps[m][x]**2 for x in range(nx))
        ok = all(sp.expand(sp.diff(Z1, Is[n], Is[m]) - (lam*T(n, n) if n == m else 2*lam*T(n, m))) == 0
                 for n in range(nm) for m in range(nm))
        print('    second derivatives = 2 lam T_nm (n != m), lam T_nn:', ok)
    # the bound d_n d_j Z_1 <= lam p (p+1)! sum_x psi_n^2 psi_j^2 g^{p-1}, coefficientwise
    ok = True
    for n in range(nm):
        for j in range(nm):
            if n == j:
                continue
            up = sum(sp.expand(p*sp.factorial(p+1)*ps[n][x]**2*ps[j][x]**2*sum(Is[m]*ps[m][x]**2 for m in range(nm))**(p-1)) for x in range(nx))
            dd = sp.Poly(sp.expand(up - sp.diff(Z1, Is[n], Is[j])/lam), *(list(Is)+[ps[a][x] for a in range(nm) for x in range(nx)]))
            ok = ok and all(c >= 0 for c in dd.coeffs())
    print('    d_n d_j Z_1 <= lam p (p+1)! sum_x psi_n^2 psi_j^2 g^(p-1) coefficientwise:', ok)
