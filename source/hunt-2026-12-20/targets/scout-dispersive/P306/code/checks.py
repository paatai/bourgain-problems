# Sanity checks for P306/CONSTRUCTOR.md. Numerical evidence only; nothing in the proofs depends on this file,
# except that part (2) confirms by exact algebra the parity/degree claim of Lemma 3 for q = 2, 3.
import numpy as np, itertools, sys
from math import pi, factorial, lgamma, exp
from scipy.special import eval_gegenbauer, eval_legendre, j0, gammaln
from scipy.integrate import quad
np.seterr(all='ignore')
rng = np.random.default_rng(306)

print("(1) asymptotics M_l^{1/2} p_l(cos th) ~ A_d (sin th)^{-(d-1)/2} cos((l+(d-1)/2) th - (d-1) pi/4)")
def dimH(l, d):
    # dimension of harmonic polynomials of degree l in d+1 variables
    from math import comb
    return comb(l+d, d) - (comb(l+d-2, d) if l >= 2 else 0)
for d in (2, 3, 4, 5):
    A2 = 2/pi*quad(lambda t: np.sin(t)**(d-1), 0, pi)[0]
    for l in (50, 400):
        th = np.linspace(0.3, pi-0.3, 2001)
        a = (d-1)/2
        p = eval_gegenbauer(l, a, np.cos(th))/np.exp(gammaln(l+2*a)-gammaln(l+1)-gammaln(2*a))
        lhs = np.sqrt(dimH(l, d))*p
        rhs = np.sqrt(A2)*np.sin(th)**(-(d-1)/2)*np.cos((l+(d-1)/2)*th-(d-1)*pi/4)
        print("  d=%d l=%d  max error * l = %.3f" % (d, l, l*np.max(np.abs(lhs-rhs))))

print("(2) parity and degree of R = prod_eps |S W_eps|^2 (exact, q = 2, 3, d = 2)")
import sympy as sp
X = sp.symbols('x1:4')
def Rpoly(ys, ks):
    q = len(ys); s = sp.symbols('s1:%d' % (q+1))
    x = sp.Matrix(X); prod = sp.Integer(1)
    # eps and -eps give the same factor: use eps_1 = 1 and square at the end
    for eps in itertools.product((1, -1), repeat=q-1):
        e = (1,)+eps
        v = sp.zeros(3, 1)
        for j in range(q):
            y = sp.Matrix(ys[j]); t = (x.T*y)[0]
            v += e[j]*ks[j]*(y-t*x)*sp.prod([s[i] for i in range(q) if i != j])
        prod = sp.expand(prod*sp.expand((v.T*v)[0]))
    P = sp.Poly(prod, *s)
    even = all(all(m % 2 == 0 for m in mon) for mon in P.monoms())
    sub = 0
    for mon, co in P.terms():
        term = co
        for i, m in enumerate(mon):
            y = sp.Matrix(ys[i]); term = term*(1-(x.T*y)[0]**2)**(m//2)
        sub += term
    deg = sp.Poly(sp.expand(sub), *X).total_degree()
    return even, 2*deg
R = sp.Rational
ys = [(1, 0, 0), (R(3, 5), R(4, 5), 0), (R(2, 3), R(1, 3), R(2, 3))]
for q, ks in ((2, (1, -2)), (3, (1, 1, -1))):
    ev, deg = Rpoly(ys[:q], ks)
    print("  q=%d k=%s even in every s_i: %s, degree of R in x: %d, claimed bound (q+1)2^(q+1) = %d" % (q, ks, ev, deg, (q+1)*2**(q+1)))

print("(3) d = 2: explicit functions, y_j = Archimedes image of (j sqrt2, j sqrt3)")
def poles(N):
    j = np.arange(1, N+1); t = 2*((j*np.sqrt(3)) % 1)-1; ph = 2*pi*((j*np.sqrt(2)) % 1)
    r = np.sqrt(1-t*t)
    return np.stack([r*np.cos(ph), r*np.sin(ph), t], 1)
def psi(x, Y, l):
    N = len(Y); out = np.zeros(len(x))
    for y in Y: out += eval_legendre(l, np.clip(x@y, -1, 1))
    return np.sqrt((2*l+1)/N)*out
def rand_frame(n):
    x = rng.normal(size=(n, 3)); x /= np.linalg.norm(x, axis=1)[:, None]
    u = rng.normal(size=(n, 3)); u -= (u*x).sum(1)[:, None]*x; u /= np.linalg.norm(u, axis=1)[:, None]
    return x, u
n = 60000
for l, N in ((400, 1), (400, 5), (400, 40), (2000, 200)):
    Y = poles(N); x, u = rand_frame(n)
    f0 = psi(x, Y, l); row = []
    for rho in (1.0, 2.4048, 3.8317):
        a = rho/(l+0.5); f1 = psi(np.cos(a)*x+np.sin(a)*u, Y, l)
        row.append("%.3f/%.3f" % (np.mean(f0*f1), j0(rho)))
    med = np.median(np.abs(f0))
    print("  l=%d N=%d: mean square %.3f; correlations/J_0 at 1, 2.4048, 3.8317: %s; P(|psi|<0.5)=%.4f P(|psi|<1)=%.4f P(|psi|<2)=%.4f (Gauss .3829 .6827 .9545)"
          % (l, N, np.mean(f0**2), ' '.join(row), np.mean(abs(f0)<.5), np.mean(abs(f0)<1), np.mean(abs(f0)<2)))

