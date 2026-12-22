# AUDIT check 7 (novelty): reproduction of display (11) of Eriksson, ARR-2026-5EYKERMBNP98WVZJ v1, with my own code.
# (11):  (1/(pi sqrt2)) sum_J sqrt( P(J) E[Q 1_J] ) <= 0.188559904,  J = boxes in (G, |U|, V):
#        G: left end points i/8, 0 <= i < 32, the last interval is infinite; |U| and |V|: left end points i/32, both signs of V.
# By Cauchy-Schwarz the sum is an upper bound of E sqrt(Q)/(pi sqrt2).  Floating point only (error far below 1e-9), not interval arithmetic.
# Laws: G has density 2 g exp(-g^2); U, V ~ N(0,1/32), independent.  Q from (8) with A = P_U, B = P_V.
import numpy as np, sympy as sp
from scipy.special import gamma, gammainc

g, u, v = sp.symbols('g u v')
P = u*(sp.Rational(6, 5) - 4*v/3 + v**2/3 - 7*u**2/6); A = sp.diff(P, u); B = sp.diff(P, v)
Q = sp.Poly(sp.expand((1 - (g/4 + 3*v)*A + 3*u*B)**2 + (g/4)**2*(A**2 + 2*B**2)), g, u, v)

def mom(alpha, j, a, b):                          # int_a^b x^j exp(-alpha x^2) dx, 0 <= a < b <= infinity
    s = (j + 1)/2; F = lambda x: np.where(np.isinf(x), 1.0, gammainc(s, alpha*np.where(np.isinf(x), 0, x)**2))
    return gamma(s)/(2*alpha**s)*(F(b) - F(a))
a = np.arange(32); eG = np.append(a/8, np.inf); eU = np.append(a/32, np.inf)
dg, du, dv = Q.degree(g), Q.degree(u), Q.degree(v)
MG = np.array([2*mom(1.0, j + 1, eG[:-1], eG[1:]) for j in range(dg + 1)])
c = 4/np.sqrt(np.pi)                              # density of N(0,1/32) is (4/sqrt pi) exp(-16 x^2)
MU = np.array([2*c*mom(16.0, j, eU[:-1], eU[1:]) if j % 2 == 0 else 0*a for j in range(du + 1)])   # both signs of U together
MVp = np.array([c*mom(16.0, j, eU[:-1], eU[1:]) for j in range(dv + 1)])
MV = np.concatenate([MVp, MVp*((-1.0)**np.arange(dv + 1))[:, None]], axis=1)
E = np.zeros((32, 32, 64))
for (i, j, k), q in Q.terms(): E += float(q)*np.einsum('a,b,c->abc', MG[i], MU[j], MV[k])
p = np.einsum('a,b,c->abc', MG[0], MU[0], MV[0])
print("degrees in (g,u,v):", (dg, du, dv), "  boxes:", E.size, "  total probability:", p.sum(), "  min E[Q 1_J]:", E.min())
print("E Q = %.9f    box sum/(pi sqrt2) = %.9f    (paper: <= 0.188559904)" % (E.sum(), np.sqrt(np.maximum(E, 0)*p).sum()/np.pi/np.sqrt(2)))
