# DISC 3.4: F = int A dB with symmetric A, E[F|B_T] is not a gradient field in general.
# A_t = h(B_s) M for s<t<=T, M = diag(1,-1), h(y)=y1*y2 (bounded truncations behave in the same way).
import sympy as sp
x1,x2,y1,y2=sp.symbols('x1 x2 y1 y2',real=True)
s,T=sp.Rational(1),sp.Rational(3)
# B_s | B_T=x : independent normals with mean (s/T) x, variance s(T-s)/T
m=s/T; v=s*(T-s)/T
def E(expr):
    f=lambda a,mu:sp.exp(-(a-mu)**2/(2*v))/sp.sqrt(2*sp.pi*v)
    e=sp.integrate(sp.expand(expr)*f(y1,m*x1),(y1,-sp.oo,sp.oo))
    return sp.simplify(sp.integrate(sp.expand(sp.simplify(e))*f(y2,m*x2),(y2,-sp.oo,sp.oo)))
h=y1*y2
v1=E(h*(x1-y1)); v2=E(-h*(x2-y2))
print("E[F|B_T=x] =",sp.factor(v1),",",sp.factor(v2))
print("curl =",sp.factor(sp.simplify(sp.diff(v2,x1)-sp.diff(v1,x2))))
