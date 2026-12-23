# Identities used in Section 6 (time bound), exact.
from sympy import *
s,c0,c1,c2,c3,c4=symbols('s c0:5')
F=c0+c1*s+c2*s**2+c3*s**3+c4*s**4
W=8*c4**2*s**2+4*c3*c4*s+4*c2*c4-c3**2
G1=8*c1*c4**2-4*c2*c3*c4+c3**3
G0=64*c0*c4**3-(4*c2*c4-c3**2)**2
print('quartic', expand(64*c4**3*F-W**2-8*c4*G1*s-G0)==0)
f=Function('f')(s); h=sqrt(f)
G=4*f**2*diff(f,s,3)-6*f*diff(f,s)*diff(f,s,2)+3*diff(f,s)**3
print('third derivative', simplify(diff(h,s,3)-G/(8*f**Rational(5,2)))==0)
M,x,x0=symbols('M h h0')
print('step 7', expand(2*(2*M**2+x**2-x0**2)-(2*M+x-x0)**2-(x-x0)*(x+3*x0-4*M))==0)
M0,p0,p1,p2,p3=symbols('M0 p0:4')
f0,f1,f2,f3=[M0+p for p in (p0,p1,p2,p3)]
def D(e1,e2,e3,e0):
    S=e1*f1+e2*f2+e3*f3-e0*f0; Q=f1**2+f2**2+f3**2-f0**2
    return expand(2*Q-S**2)
print('sigma=4', Poly(D(1,1,1,-1),M0).coeff_monomial(M0**2))
P=Poly(D(1,1,-1,-1),M0); print('sigma=2', P.degree(), factor(P.coeff_monomial(M0)))
n=f1+f2-f0; m=-f3
print('sigma=0', expand(D(1,1,-1,1)-(n-m)**2+4*(p0-p1)*(p0-p2))==0, factor(discriminant(D(1,1,-1,1),M0)))
a,b=symbols('a b')
psi=[(a-b)**2,a**2-2*a*b,b**2-2*a*b,-a*b]
print('psi', expand(psi[0]-psi[1]-psi[2]+2*psi[3])==0, expand(psi[1]*psi[2]-2*psi[1]*psi[3]-2*psi[2]*psi[3]+3*psi[3]**2)==0)
