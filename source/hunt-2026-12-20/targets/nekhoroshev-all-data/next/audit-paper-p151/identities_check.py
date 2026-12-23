#!/usr/bin/env python3
"""Checks for the third reading of version B, Sections 2, 3 and 5.
A. exact polynomial identities of Section 2 (sympy)
B. Step 5 of Proposition 8: the formulas for X', G' and (|y_0|^2)' with all terms, random data (floating point)
C. the constants of Step 6 and of Section 5 in rational arithmetic"""
from fractions import Fraction as F
import numpy as np
import sympy as sp

a, b, m, S0, p1, p2, p3 = sp.symbols('a b m S0 p1 p2 p3')
ex = lambda e: sp.expand(e) == 0
Q = a*a - a*b + b*b
psi = [(a-b)**2, a*a - 2*a*b, b*b - 2*a*b, -a*b]
Mr = m + (a-b)**2
al, be, g = Mr - b*b, Mr - a*a, Mr - Q
ok = {
 '(2.2)': ex((a-b)**2+a*a+b*b-2*Q) and ex((a-b)**4+a**4+b**4-2*Q**2),
 '(2.4)': ex(Mr+2*g-m-al-be) and ex(Mr**2+2*g**2-m**2-al**2-be**2),
 '(2.5)': ex(Mr-m-psi[0]) and ex(al-m-psi[1]) and ex(be-m-psi[2]) and ex(g-m-psi[3]),
 '(2.6)': ex(psi[0]-psi[1]-psi[2]+2*psi[3]) and ex(psi[1]*psi[2]-2*psi[1]*psi[3]-2*psi[2]*psi[3]+3*psi[3]**2),
 'E^2': ex((p1*psi[1]+p2*psi[2]+p3*psi[3])**2-(p1**2*psi[1]**2+p2**2*psi[2]**2+(p3**2-6*p1*p2)*psi[3]**2
          +2*p1*(2*p2+p3)*psi[1]*psi[3]+2*p2*(2*p1+p3)*psi[2]*psi[3])),
}
five = [psi[1]**2, psi[2]**2, psi[3]**2, psi[1]*psi[3], psi[2]*psi[3]]
mon = [a**4, a**3*b, a**2*b**2, a*b**3, b**4]
ok['five forms independent'] = sp.Matrix([[sp.Poly(f, a, b).coeff_monomial(x) for x in mon] for f in five]).rank() == 5
sol = sp.solve([p1*(2*p2+p3), p2*(2*p1+p3)], [p1, p2, p3], dict=True)
print('A.', ok, '\n   solutions of p1(2p2+p3)=p2(2p1+p3)=0:', sol)
assert all(ok.values())
for s in ({p1: 1, p2: 1, p3: -2}, {p1: 1, p2: 0, p3: 0}, {p1: 0, p2: 1, p3: 0}, {p1: 0, p2: 0, p3: 1}):
    E = (p1*psi[1]+p2*psi[2]+p3*psi[3]).subs(s)
    Et = (p1**2*psi[1]+p2**2*psi[2]+(p3**2-6*p1*p2)*psi[3]).subs(s)
    assert ex(E-Et)

rng = np.random.default_rng(1)
worst = 0
for J in (10, 20, 50):
    for _ in range(200):
        y = rng.normal(size=J+1)+1j*rng.normal(size=J+1); y /= np.linalg.norm(y)
        D = rng.normal(size=J+1); L = rng.normal(size=(J+1, J+1)); L = np.triu(L, 1); L += L.T
        n = rng.normal(size=J+1)+1j*rng.normal(size=J+1)
        A = np.diag(np.ones(J), 1)+np.diag(np.ones(J), -1)
        yp = -1j*(D*y+A@y+L@y+n)
        lam = np.array([0.]+[1. if j <= J/2 else 2*(J-j)/J for j in range(1, J+1)])
        chi = np.cumsum(lam)
        G = lambda u: sum(lam[j]*2*(np.conj(u[j])*u[j-1]).imag for j in range(1, J+1))
        dG = sum(lam[j]*2*(np.conj(yp[j])*y[j-1]+np.conj(y[j])*yp[j-1]).imag for j in range(1, J+1))
        dX = sum(chi[j]*2*(np.conj(y[j])*yp[j]).real for j in range(J+1))
        Lx = sum((chi[j]-chi[l])*L[j, l]*(np.conj(y[j])*y[l]).imag for j in range(J+1) for l in range(J+1))
        e1 = abs(dX-(G(y)+Lx+2*sum(chi[j]*(np.conj(y[j])*n[j]).imag for j in range(J+1))))
        B = np.zeros((J+1, J+1), complex)
        for j in range(1, J+1): B[j, j-1] = -1j*lam[j]; B[j-1, j] = 1j*lam[j]
        e2 = abs(np.vdot(y, B@y)-G(y)); assert np.linalg.norm(B, 2) <= 2
        dl = [lam[j]-lam[j+1] for j in range(1, J)]
        y2 = np.append(y, 0)
        main = 2*abs(y[0])**2-2*sum(dl[j-1]*abs(y[j])**2 for j in range(1, J))+2*sum(dl[j-1]*(np.conj(y2[j+1])*y[j-1]).real for j in range(1, J))
        rest = 2*sum(lam[j]*(D[j]-D[j-1])*(np.conj(y[j-1])*y[j]).real for j in range(1, J+1))+2*np.vdot(B@y, L@y+n).imag
        e3 = abs(dG-main-rest)
        mm = sum(abs(y[j])**2 for j in range(J//2-1, J+1))
        assert main >= 2*abs(y[0])**2-8/J*mm-1e-12
        worst = max(worst, e1, e2, e3)
print('B. largest error in the formulas for X\', G and G\':', worst); assert worst < 1e-10

J = sp.symbols('J', positive=True)
assert F(1, 40)*8*F(9, 40) == F(9, 200) and F(3, 40)*3 == F(9, 40)
assert 2*(F(1, 2)-F(3, 2)*F(1, 8)) == F(5, 8) and F(5, 8)-F(9, 200) == F(58, 100)
assert F(1, 2)*F(1, 2)+F(1, 8)*F(1, 2) == F(5, 16) and F(1, 40)*F(1, 8) == F(1, 320)
assert F(1, 80)-F(1, 320)-F(1, 320) == F(1, 160) and F(5, 16) == F(100, 320)
assert F(1, 160)*F(1, 2) == F(1, 320)
print('C. constants of Step 6 and of (5.4): ok')
