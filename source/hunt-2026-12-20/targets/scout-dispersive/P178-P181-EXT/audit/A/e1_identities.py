# Auditor A, extension, test 1 (sympy, exact).
# (i)  Lemma 10 (a): d_k phi_y = j_k - (b_y)_k with (b_y)_k = - int_0^1 t om_kl(y+t(x-y)) (x-y)_l dt, for random polynomial fields j in R^2, R^3, R^4.
# (ii) (6.2), (6.3), (3.2): the algebra in terms of rho = |u|, a = |grad rho|, b = rho |grad phi|.
# (iii) Lemma 10 (d): the powers of i.  (iv) A1 in R^N: the powers of t_j.  (v) Lemma 11, Theorem D: powers of eps.
import sympy as sp, random
random.seed(5)
t = sp.symbols('t')

def poly(xs, deg=2):
    mons = [sp.Integer(1)] + list(xs) + [a*b for a in xs for b in xs]
    return sum(sp.Integer(random.randint(-3, 3))*m for m in mons)

for N in (2, 3, 4):
    x = sp.symbols(f'x1:{N+1}'); y = sp.symbols(f'y1:{N+1}')
    j = [poly(x) for _ in range(N)]
    om = [[sp.diff(j[l], x[k])-sp.diff(j[k], x[l]) for l in range(N)] for k in range(N)]
    z = {x[i]: y[i]+t*(x[i]-y[i]) for i in range(N)}
    at = lambda f: sp.expand(f.subs(z, simultaneous=True))
    phi = sp.integrate(sp.expand(sum(at(j[l])*(x[l]-y[l]) for l in range(N))), (t, 0, 1))
    ok = all(sp.expand(sp.diff(phi, x[k])-j[k]-sp.integrate(sp.expand(sum(t*at(om[k][l])*(x[l]-y[l]) for l in range(N))), (t, 0, 1))) == 0 for k in range(N))
    print("Poincare identity, N =", N, ":", ok)

a, b, zeta = sp.symbols('a b zeta', positive=True)
rhs = sp.Rational(1, 2)*sp.sqrt(zeta)*(a**2+b**2)+sp.Rational(1, 8)*4*(1-zeta)*a**2/sp.sqrt(zeta)
print("(6.2): rhs - a b = square/2 :", sp.simplify(rhs-a*b-sp.Rational(1, 2)*(zeta**sp.Rational(1, 4)*b-zeta**sp.Rational(-1, 4)*a)**2))
print("(3.2): |grad zeta|^2/4 + zeta a^2 - a^2 =", sp.simplify((1-zeta)*a**2+zeta*a**2-a**2))

N, q, i = sp.symbols('N q i', positive=True)
C7 = 4*(N/q+sp.Rational(1, 2))+1
print("Lemma 10 (d), power of i in the second term:", sp.simplify(sp.Rational(3, 2)+N/q-1-C7/4))
print("scaling of (2.1): t^{1-N/q} t^{N/q} = t^", sp.simplify(1-N/q+N/q))
print("A1 (i): t^{-1} t^{(q-N)/q} = t^", sp.simplify(-1+(q-N)/q), " should be -N/q :", sp.simplify(-1+(q-N)/q+N/q) == 0)
print("A1 (ii): int A_j^2: t^", sp.simplify(2-2*N+N), "; int A_i A_j summed over j: t^", sp.simplify(1-N+1))
print("Lemma 11: |grad f|_1^2/|B| : eps^", sp.simplify(2*(N-1)-N), "; count M eps^{N-2}; {D<2^j0 eps}: eps^{-2} M eps^N = M eps^", sp.simplify(N-2))
al, p = sp.symbols('alpha p', positive=True)
print("(D2): eps^{2-p} 2^{-(p-2)i}: exponent of 2^i eps in sup|grad u|^{p-2}:", sp.simplify(-(p-2)))
for n in range(2, 9):
    qq = 1+sp.Rational(1, 2*(n-1))
    print(f"N={n}: q={qq}, q(N-1)={qq*(n-1)} < N: {qq*(n-1) < n}, 1<q<2: {1 < qq < 2}, C_7={sp.nsimplify(C7.subs({N: n, q: qq}))}")
