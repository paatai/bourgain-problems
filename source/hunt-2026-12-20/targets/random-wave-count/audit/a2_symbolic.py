# AUDIT check 2: exact symbolic derivation of Section 6 of the claim, written from scratch (sympy, rational arithmetic).
#  (i)   derivatives along the level line, from an explicit parametrisation of the level line of a general function (no moving-frame rule is used)
#  (ii)  the law of the jet: covariances from moments of the uniform measure on the circle, conditioning by Schur complements
#  (iii) mean and variance of k + phi' for general phi(x,y)
#  (iv)  the radial integration, the substitution to the disc, the closed form of J
#  (v)   m^ and t^ for the function (2.3); the case phi = 0
import sympy as sp
from itertools import product

ok = lambda name, expr: print("%-78s %s" % (name, "OK" if sp.simplify(expr) == 0 else "FAILED: " + str(sp.simplify(expr))))

# ---------------------------------------------------------------- (i)
# Coordinates at a point of Z: x along tau, y along nu.  Taylor polynomial of f - l with f_x = 0, f_y = g > 0.
s = sp.symbols('s')
g = sp.symbols('g', positive=True)
F = {(i, j): sp.Symbol('f%d%d' % (i, j)) for i in range(5) for j in range(5) if 2 <= i + j <= 4}
X, Y = sp.symbols('X Y')
f = g*Y + sum(F[i, j]*X**i*Y**j/sp.factorial(i)/sp.factorial(j) for (i, j) in F)
# the line as a graph Y = h(X) up to order 4
c2, c3, c4 = sp.symbols('c2 c3 c4')
h = c2*X**2 + c3*X**3 + c4*X**4
ser = sp.expand(f.subs(Y, h))
sol = {}
for n, c in ((2, c2), (3, c3), (4, c4)):
    e = ser.coeff(X, n).subs(sol)
    sol[c] = sp.simplify(sp.solve(e, c)[0])
h = h.subs(sol)
# arc length s = X + O(X^3): for first derivatives at 0 one may use d/ds = d/dX at X = 0
fx, fy = sp.diff(f, X), sp.diff(f, Y)
G = sp.sqrt(fx**2 + fy**2)
n1, n2 = fx/G, fy/G; t1, t2 = n2, -n1                     # tau = (nu_2, -nu_1)
def D(*slots):                                             # derivative of f evaluated on a list of vectors
    r = 0
    for idx in product((0, 1), repeat=len(slots)):
        d = f
        for q in idx: d = sp.diff(d, (X, Y)[q])
        c = 1
        for v, q in zip(slots, idx): c *= v[q]
        r += d*c
    return r
T, N = (t1, t2), (n1, n2)
along = lambda e: sp.simplify(sp.diff(e.subs(Y, h), X).subs(X, 0))
a, b, c, d, e = F[2, 0], F[1, 1], F[3, 0], F[2, 1], F[4, 0]
k = -a/g
ok("(i) g' = b", along(G) - b)
ok("(i) a' = c + 2 k b", along(D(T, T)) - (c + 2*k*b))
ok("(i) c' = e + 3 k d", along(D(T, T, T)) - (e + 3*k*d))
ang = sp.atan2(t2, t1)
ok("(i) tau' = k nu with k = -a/g", along(t2/t1) - k)      # t1 = 1, t2 = 0 at the point, so (t2/t1)' = angle'
al, be, ga, de, ep = a/g, b/g, c/g, d/g, e/g
ok("(i) alpha' = gamma - 3 alpha beta", along(D(T, T)/G) - (ga - 3*al*be))
ok("(i) gamma' = eps - 3 alpha delta - beta gamma", along(D(T, T, T)/G) - (ep - 3*al*de - be*ga))

# ---------------------------------------------------------------- (ii)
th = sp.symbols('theta')
mom = lambda i, j: sp.integrate(sp.cos(th)**i*sp.sin(th)**j, (th, 0, 2*sp.pi))/(2*sp.pi)
def cov(I, J):                                             # I, J = (number of indices 1, number of indices 2)
    p = sum(I) - sum(J)
    return 0 if p % 2 else sp.Integer(-1)**(p//2)*mom(I[0] + J[0], I[1] + J[1])
v = dict(f=(0, 0), f1=(1, 0), f2=(0, 1), a=(2, 0), b=(1, 1), c=(3, 0), d=(2, 1), e=(4, 0))
C = lambda A, B: sp.Matrix([[cov(v[p], v[q]) for q in B] for p in A])
given, rest = ['f', 'f1', 'f2'], ['a', 'b', 'c', 'd', 'e']
K = C(rest, given)*C(given, given).inv()
mean = K*sp.Matrix([0, 0, g])
S = sp.simplify(C(rest, rest) - K*C(given, rest))
print("(ii) Cov(f,f1,f2) =", C(given, given).tolist())
print("(ii) conditional mean of (a,b,c,d,e) given f=0, f1=0, f2=g:", list(mean))
print("(ii) conditional covariance:", S.tolist())
# claimed law: a, b ~ N(0,1/8), c ~ N(0,1/32), d = -g/4 + N(0,1/32), e = -a + N(0,1/128), independent
R = sp.Rational
Sc = sp.diag(R(1, 8), R(1, 8), R(1, 32), R(1, 32), R(1, 128) + R(1, 8)); Sc[0, 4] = Sc[4, 0] = -R(1, 8)
ok("(ii) claimed covariance (6.3)", sum(abs(z) for z in (S - Sc)))
ok("(ii) claimed mean (6.3)", sum(abs(z) for z in (mean - sp.Matrix([0, 0, 0, -g/4, 0]))))
Lam = 1/sp.sqrt(2*sp.pi)*sp.integrate(2*g**2*sp.exp(-g**2), (g, 0, sp.oo))
ok("(ii) Lambda = p(0) E|grad f| = 1/(2 sqrt 2)", Lam - 1/(2*sp.sqrt(2)))
ok("(ii) weighted density of g: 4 g^2 exp(-g^2)/sqrt(pi) integrates to 1", sp.integrate(4*g**2*sp.exp(-g**2)/sp.sqrt(sp.pi), (g, 0, sp.oo)) - 1)

# ---------------------------------------------------------------- (iii)
x, y = sp.symbols('x y', real=True); px, py = sp.symbols('p_x p_y', real=True)
A_, B_, C_, Dn, En = sp.symbols('a b c dn en')            # dn, en: centred noises of d and e
aa, cc = x*g/2, y*g/4                                       # x = 2a/g, y = 4c/g
dd, ee = -g/4 + Dn, -aa + En
al, be, ga, de, ep = aa/g, B_/g, cc/g, dd/g, ee/g
Z = sp.expand(-al + px*2*(ga - 3*al*be) + py*4*(ep - 3*al*de - be*ga))
m = x + x*py - y*px
ok("(iii) conditional mean of k+phi' is -m/2", Z.subs({B_: 0, Dn: 0, En: 0}) + m/2)
var = Z.coeff(B_, 1)**2/8 + Z.coeff(Dn, 1)**2/32 + Z.coeff(En, 1)**2/128
s2 = R(1, 2)*((3*x*px + y*py)**2 + (9*x**2 + 1)*py**2)
ok("(iii) conditional variance is s^2/(4 g^2)", sp.simplify(var - s2/(4*g**2)))
ok("(iii) no product of noises", sp.expand(Z - Z.subs({B_: 0, Dn: 0, En: 0}) - B_*Z.coeff(B_, 1) - Dn*Z.coeff(Dn, 1) - En*Z.coeff(En, 1)))

# ---------------------------------------------------------------- (iv)
q = sp.symbols('q', positive=True); r = sp.symbols('r', positive=True)
# joint density of (g,x,y): 2a and 4c are N(0,1/2)
dens = 4/sp.sqrt(sp.pi)*g**2*sp.exp(-g**2)*(g*sp.exp(-(g*x)**2)/sp.sqrt(sp.pi))*(g*sp.exp(-(g*y)**2)/sp.sqrt(sp.pi))
ok("(iv) density (4/pi^{3/2}) g^4 exp(-q g^2)", sp.simplify(dens - 4/sp.pi**R(3, 2)*g**4*sp.exp(-(1 + x**2 + y**2)*g**2)))
# constant: (2/pi^{3/2}) * (2q)^{-5/2} * (2 pi)^{-1/2} * int r^5 exp(-r^2/2) dr = (2/pi^2) q^{-5/2}
const = 2/sp.pi**R(3, 2)*(2*q)**R(-5, 2)/sp.sqrt(2*sp.pi)*sp.integrate(r**5*sp.exp(-r**2/2), (r, 0, sp.oo))
ok("(iv) constant 2/pi^2", sp.simplify(const*q**R(5, 2) - 2/sp.pi**2))
XX, YY = sp.symbols('XX YY', real=True); GG = sp.sqrt(1 - XX**2 - YY**2)
jac = sp.Matrix([[sp.diff(u, w) for w in (XX, YY)] for u in (XX/GG, YY/GG)]).det()
ok("(iv) Jacobian of (x,y) = (X,Y)/G is G^-4", sp.simplify(jac - GG**-4))
ok("(iv) q = G^-2", sp.simplify(1 + (XX**2 + YY**2)/GG**2 - GG**-2))
# closed form of 4 J for m, t > 0, split at w = -arctan(m/t)
w = sp.symbols('w', real=True); chi = sp.symbols('chi', positive=True); rho = sp.symbols('rho', positive=True)
mm, tt = rho*sp.sin(chi), rho*sp.cos(chi)
I = sp.integrate(sp.expand(mm*sp.cos(w)**4 + tt*sp.sin(w)*sp.cos(w)**3), w)
val = lambda u: I.subs(w, u)
J = (val(sp.pi/2) - val(-chi)) - (val(-chi) - val(-sp.pi/2))
Psi = tt*(2*tt**2 + 3*mm**2)/(tt**2 + mm**2) + 3*mm*chi
num = max(abs(sp.N((4*J - Psi).subs({rho: 1, chi: sp.Rational(i, 10)}), 40)) for i in range(1, 16))
print("(iv) max |4J - Psi| at chi = 0.1,...,1.5 (40 digits): %s" % sp.N(num, 3))

# ---------------------------------------------------------------- (v)
Dd = 1 + 6*x**2 + y**2; phi = -R(2, 5)*y/sp.sqrt(Dd)
fx_, fy_ = sp.diff(phi, x), sp.diff(phi, y)
gs, as_, cs = sp.symbols('g a c', real=True); gp = sp.symbols('g', positive=True)
ok("(v) phi is formula (2.3)", sp.simplify((phi.subs({x: 2*as_/gp, y: 4*cs/gp}) + R(8, 5)*cs/sp.sqrt(gp**2 + 24*as_**2 + 16*cs**2)).subs({as_: R(3, 7), cs: R(5, 11), gp: R(2, 3)})))
sub = {x: XX/GG, y: YY/GG}
mhat = (GG*(x + x*fy_ - y*fx_)).subs(sub)
that2 = ((3*x*fx_ + y*fy_)**2 + (9*x**2 + 1)*fy_**2).subs(sub)
PP = 1 + 5*XX**2; G2 = 1 - XX**2 - YY**2
mc = XX*(1 - R(2, 5)*GG*(6 - 5*G2)/PP**R(3, 2))
tc2 = R(4, 25)/PP**3*(YY**2*(12*XX**2 - G2)**2 + (9*XX**2 + G2)*(G2 + 6*XX**2)**2)
pts = [(R(1, 5), R(3, 7)), (R(2, 3), R(1, 9)), (R(1, 50), R(9, 10)), (R(7, 10), R(7, 10)), (R(3, 10), R(-4, 5))]
print("(v) m^ : max difference at 5 rational points (40 digits): %s" % sp.N(max(abs(sp.N((mhat - mc).subs({XX: p, YY: q_}), 40)) for p, q_ in pts), 3))
print("(v) t^2: max difference at 5 rational points (40 digits): %s" % sp.N(max(abs(sp.N((that2 - tc2).subs({XX: p, YY: q_}), 40)) for p, q_ in pts), 3))
# phi = 0: A = (2/pi^2) int_disc J(X,0), J(m,0) = |m| int cos^4 = 3 pi|m|/8
A0 = 2/sp.pi**2*sp.integrate(sp.cos(w)**4, (w, -sp.pi/2, sp.pi/2))*R(4, 3)
ok("(v) phi = 0 gives A = 1/pi", A0 - 1/sp.pi)
